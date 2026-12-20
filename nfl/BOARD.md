# NFL board

Generated 2026-12-20 03:40 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | spread | home | Pinnacle | 2.5 -> -4 | — | -3.5 | 31% | 1.23 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | Pinnacle | 46.5 -> 40 | — | 40.5 | 22% | 1.82 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | total | under | Pinnacle | 39 -> 37.5 | — | 37.5 | 19% | 1.26 | 5-10 fit · 12-22 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | spread | home | FanDuel | 1.5 -> -3.5 | — | -3.5 | 31% | 1.23 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | FanDuel | 44.5 -> 40.5 | — | 40.5 | 22% | 1.82 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | New England Patriots @ Kansas City Chiefs | total | under | FanDuel | 38.5 -> 37.5 | — | 37.5 | 19% | 1.26 | 6-14 fit · 11-20 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Washington Commanders | moneyline | away | FanDuel | 220 -> 215 | — | 215 | 5% | 1.0 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | total | under | FanDuel | 56.5 -> 55.5 | — | 55.5 | 27% | 0.78 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | moneyline | home | FanDuel | 168 -> 150 | **+2.6** | 150 | 10% | 0.6 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ New York Giants | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 25% | 1.08 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 176 | **+1.9** | 176 | 17% | 0.82 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -4.5 | — | -4.5 | 21% | 1.19 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | total | under | FanDuel | 45.5 -> 44.5 | — | 44.5 | 27% | 1.0 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Tennessee Titans | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 29% | 0.79 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Miami Dolphins @ Green Bay Packers | spread | away | FanDuel | 14 -> 13.5 | **+0.5** | 13.5 | 15% | 0.87 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Tampa Bay Buccaneers | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 22% | 0.73 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Arizona Cardinals | total | under | FanDuel | 44.5 -> 42.5 | — | 42.5 | 27% | 0.81 | 9-32 fit · 33-43-1 fwd |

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
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | under **SPLIT** | +47.9 | 4-2 | 44.5 (-105) | 45.5 | 1 | 44.5 ($5,000) |  | over 73% | 27% / 27% | 22704 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 35-24 fwd*); money_moving->over (15-18 fit · 30-26 fwd*); pin_move->under (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | total | under **SPLIT** | +41.1 | 4-3 | 42.5 (-105) | 43.5 | 1 | 42.5 ($5,000) |  | over 78% | 22% / 16% | 15252 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-26 fwd*); pin_move->under (14-13 fit · 37-10 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | under **SPLIT** | +41.1 | 4-4 | 42.5 (-105) | 44.5 | 2 | 43.5 ($5,000) | +1 | over 73% | 27% / 22% | 10763 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-26 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | spread | home **SPLIT** | +37.7 | 5-2 | -6.5 (-110) | -6.5 |  | -7 ($30,000) | +0.5 |  | 60% / 64% | 15252 | money_delta->away (3-14 fit · 9-11 fwd); money_level->home (25-17 fit · 28-29-1 fwd*); sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->away (10-21 fit · 21-32-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-28 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | under **SPLIT** | +29.3 | 7-2 | 37.5 (-115) | 38.5 | 1 | 37.5 ($5,000) |  | over 81% | 19% / 24% | 12278 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->under (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-26 fwd*); pin_move->under (14-13 fit · 37-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | total | over **SPLIT** | +23.1 | 4-3 | 47.5 (-115) | 48.5 | 1 | 48 ($5,000) | -0.5 | over 71% | 71% / 77% | 17675 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | spread | home **SPLIT** | +21.5 | 10-2 | -3.5 (-115) | 1.5 | 5 | -4 ($30,000) | +0.5 | away 69% | 31% / 38% | 16332 | money_delta->home (3-14 fit · 9-11 fwd); follow_move->home (16-21 fit · 23-28-1 fwd*); rlm->home (1-11 fit · 9-15-1 fwd); rlm_ratio->home (0-6 fit · 3-5 fwd); rlm_quiet->home (1-9 fit · 9-15-1 fwd); money_level->away (25-17 fit · 28-29-1 fwd*); sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->home (10-21 fit · 21-32-1 fwd*); consensus_gap->away (5-3 fit · 6-8-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-28 fwd*); pin_rlm->home (0-2 fit · 4-6 fwd) |
| Sun 13:00 | Cleveland Browns @ New York Giants | total | over | +76.1 | 5-0 | 41.5 (-108) | 39.5 | 2 | 41.5 ($5,000) |  |  | 78% / 79% | 21436 | follow_move->over (10-9 fit · 33-12 fwd*); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-26 fwd*); pin_move->over (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | total | over | +50.3 | 4-0 | 41.5 (-110) | 41.5 |  | 41.5 ($5,000) |  |  | 75% / 80% | 12414 | money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-26 fwd*); pin_move->over (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | total | over | +43.3 | 4-0 | 43.5 (-110) | 42.5 | 1 | 43.5 ($5,000) **retraced +1** |  |  | 77% / 81% | 15701 | follow_move->over (10-9 fit · 33-12 fwd*); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over | +40.7 | 3-1 | 44.5 (-116) | 44.5 |  | 45.5 ($5,000) | -1 |  | 74% / 74% | 19356 | money_level->over (23-19 fit · 35-24 fwd*); money_moving->under (15-18 fit · 30-26 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | total | under | +29.3 | 9-1 | 40.5 (-115) | 44.5 | 4 | 40 ($5,000) | -0.5 | over 78% | 22% / 40% | 16332 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->under (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-26 fwd*); pin_value->under (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 37-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away | +26.3 | 6-0 | -6.5 (-120) | -4.5 | 2 | -7 ($30,000) | +0.5 |  | 73% / 78% | 19356 | follow_move->away (16-21 fit · 23-28-1 fwd*); money_level->away (25-17 fit · 28-29-1 fwd*); sharp_gap->away (17-25 fit · 27-24-1 fwd*); money_moving->away (10-21 fit · 21-32-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-28 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away | +22.9 | 6-1 | -4.5 (-115) | -3 | 1.5 | -5.5 ($30,000) | +1 |  | 52% / 62% | 10763 | follow_move->away (16-21 fit · 23-28-1 fwd*); money_level->away (25-17 fit · 28-29-1 fwd*); sharp_gap->away (17-25 fit · 27-24-1 fwd*); money_moving->away (10-21 fit · 21-32-1 fwd*); consensus_gap->home (5-3 fit · 6-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-28 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over **SPLIT** | +14.7 | 2-2 | 51.5 (-108) | 51.5 |  | 51 ($5,000) | +0.5 |  | 77% / 83% | 14742 | money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-26 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home | +12.8 | 3-0 | -10.5 (-110) | -10.5 |  | -10.5 ($20,000) |  |  | 44% / 50% | 12278 | sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->home (10-21 fit · 21-32-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Cleveland Browns @ New York Giants | moneyline | away **SPLIT** | +3.1 | 3-2 | 132 (+132) | 124 | 1.6 | 130 ($20,000) **retraced +2.6** |  |  | 48% / 61% | 21436 | follow_move->home (17-18 fit · 27-29 fwd*); money_level->away (35-7 fit · 42-17 fwd*); sharp_gap->away (21-19 fit · 18-36 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | +3.1 | 3-3 | -330 (-330) | -320 | 0.6 | -306 ($20,000) |  |  | 95% / 91% | 15252 | follow_move->home (17-18 fit · 27-29 fwd*); money_level->home (35-7 fit · 42-17 fwd*); sharp_gap->away (21-19 fit · 18-36 fwd*); money_moving->away (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*); pin_move->home (15-11 fit · 20-27 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | moneyline | away **SPLIT** | +3.1 | 4-2 | 168 (+168) | 102 | 12.1 | 178 ($20,000) |  |  | 50% / 58% | 16332 | follow_move->home (17-18 fit · 27-29 fwd*); money_level->away (35-7 fit · 42-17 fwd*); sharp_gap->away (21-19 fit · 18-36 fwd*); money_moving->away (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*); pin_move->home (15-11 fit · 20-27 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | home **SPLIT** | +3.1 | 4-2 | -198 (-198) | -196 | 0.2 | -204 ($20,000) **retraced +1.8** |  |  | 62% / 53% | 22704 | follow_move->home (17-18 fit · 27-29 fwd*); money_level->home (35-7 fit · 42-17 fwd*); sharp_gap->away (21-19 fit · 18-36 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*); pin_move->home (15-11 fit · 20-27 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | home **SPLIT** | +3.1 | 3-2 | -650 (-650) | -590 | 1.2 | -635 ($10,000) |  |  | 96% / 92% | 12278 | follow_move->home (17-18 fit · 27-29 fwd*); money_level->home (35-7 fit · 42-17 fwd*); sharp_gap->away (21-19 fit · 18-36 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | moneyline | away **SPLIT** | +1.3 | 4-2 | -108 (-108) | 100 | 2.2 | -107 ($20,000) **retraced +2.2** |  |  | 57% / 57% | 17675 | money_delta->home (4-5 fit · 5-11 fwd); follow_move->away (17-18 fit · 27-29 fwd*); money_level->away (35-7 fit · 42-17 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*); pin_move->away (15-11 fit · 20-27 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_away | under | +6.8 | 2-0 | 17.5 (-113) | 22.5 | 5 | 17.5 ($2,000) |  |  | 0% / 0% | 16332 | follow_move->under (9-7 fit · 19-15 fwd*); pin_move->under (1-0 fit · 0-0 fwd) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | tt_away | over | +3.5 | 1-1 | 19.5 (-111) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 17614 | follow_move->over (9-7 fit · 19-15 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_away | over | +3.5 | 1-1 | 19.5 (-118) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 21436 | follow_move->over (9-7 fit · 19-15 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_away | under | +3.5 | 2-0 | 29.5 (-100) | 30.5 | 1 | 27.5 ($2,000) | -2 |  | 0% / 0% | 25102 | follow_move->under (9-7 fit · 19-15 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | over | +3.5 | 1-1 | 26.5 (-113) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 19356 | follow_move->over (9-7 fit · 19-15 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_away | under | +3.5 | 1-1 | 12.5 (+104) | 13.5 | 1 | 13.5 ($2,000) | +1 |  | 0% / 0% | 12278 | follow_move->under (9-7 fit · 19-15 fwd*); pin_value->over (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_home | over | +3.4 | 2-0 | 22.5 (-113) | 22.5 |  | 23.5 ($2,000) | -1 |  | 0% / 0% | 16332 | pin_value->over (17-12 fit · 21-18 fwd*); pin_move->over (1-0 fit · 0-1 fwd) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | moneyline | home | +3.1 | 4-1 | -146 (-146) | -142 | 0.7 | -142 ($20,000) |  |  | 78% / 80% | 17614 | follow_move->home (17-18 fit · 27-29 fwd*); money_level->home (35-7 fit · 42-17 fwd*); sharp_gap->home (21-19 fit · 18-36 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | away | +3.1 | 4-1 | -300 (-300) | -295 | 0.4 | -293 ($20,000) **retraced +1.1** |  |  | 97% / 97% | 19356 | follow_move->away (17-18 fit · 27-29 fwd*); money_level->away (35-7 fit · 42-17 fwd*); money_moving->away (14-19 fit · 23-32 fwd*); consensus_gap->home (13-30 fit · 20-39 fwd*); pin_move->away (15-11 fit · 20-27 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | spread | home | +1.4 | 3-1 | -2.5 (-115) | -3 | 0.5 | -2.5 ($30,000) |  |  | 53% / 62% | 17614 | follow_move->away (16-21 fit · 23-28-1 fwd*); money_level->home (25-17 fit · 28-29-1 fwd*); sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->home (10-21 fit · 21-32-1 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | spread | away | +1.4 | 4-0 | -3.5 (+100) | -3.5 |  | -3.5 ($30,000) |  |  | 64% / 68% | 25102 | money_level->away (25-17 fit · 28-29-1 fwd*); sharp_gap->away (17-25 fit · 27-24-1 fwd*); money_moving->away (10-21 fit · 21-32-1 fwd*); pin_move->away (8-10 fit · 19-28 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | home **SPLIT** | -1.3 | 5-3 | 210 (+210) | 150 | 7.7 | 185 ($20,000) **retraced +2.6** |  |  | 21% / 38% | 10763 | money_delta->home (4-5 fit · 5-11 fwd); follow_move->away (17-18 fit · 27-29 fwd*); money_level->away (35-7 fit · 42-17 fwd*); sharp_gap->home (21-19 fit · 18-36 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->home (13-30 fit · 20-39 fwd*); pin_value->home (2-7 fit · 4-16 fwd); pin_move->away (15-11 fit · 20-27 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | spread | away **SPLIT** | -1.4 | 3-2 | 5.5 (-110) | 5.5 |  | 5.5 ($30,000) |  |  | 27% / 23% | 12414 | money_delta->away (3-14 fit · 9-11 fwd); money_level->home (25-17 fit · 28-29-1 fwd*); sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->away (10-21 fit · 21-32-1 fwd*); pin_move->away (8-10 fit · 19-28 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | spread | away **SPLIT** | -1.4 | 3-3 | 13.5 (-110) | 14 | 0.5 | 13.5 ($30,000) |  | home 85% | 15% / 13% | 15701 | follow_move->away (16-21 fit · 23-28-1 fwd*); rlm->away (1-11 fit · 9-15-1 fwd); rlm_quiet->away (1-9 fit · 9-15-1 fwd); money_level->home (25-17 fit · 28-29-1 fwd*); sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->home (10-21 fit · 21-32-1 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | spread | home **SPLIT** | -2 | 6-2 | -3 (-105) | -2.5 | 0.5 | -3 ($30,000) |  | away 75% | 25% / 27% | 21436 | follow_move->home (16-21 fit · 23-28-1 fwd*); rlm->home (1-11 fit · 9-15-1 fwd); rlm_quiet->home (1-9 fit · 9-15-1 fwd); money_level->away (25-17 fit · 28-29-1 fwd*); sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->home (10-21 fit · 21-32-1 fwd*); consensus_gap->away (5-3 fit · 6-8-1 fwd); pin_move->home (8-10 fit · 19-28 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | home **SPLIT** | -2 | 6-2 | -4.5 (+100) | -2.5 | 2 | -4.5 ($30,000) |  | away 79% | 21% / 25% | 22704 | follow_move->home (16-21 fit · 23-28-1 fwd*); rlm->home (1-11 fit · 9-15-1 fwd); rlm_quiet->home (1-9 fit · 9-15-1 fwd); money_level->away (25-17 fit · 28-29-1 fwd*); sharp_gap->home (17-25 fit · 27-24-1 fwd*); money_moving->home (10-21 fit · 21-32-1 fwd*); consensus_gap->away (5-3 fit · 6-8-1 fwd); pin_move->home (8-10 fit · 19-28 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | moneyline | home **SPLIT** | -3.1 | 4-4 | 150 (+150) | 168 | 2.7 | 152 ($20,000) **retraced +2.6** |  | away 90% | 10% / 6% | 25102 | follow_move->home (17-18 fit · 27-29 fwd*); rlm->home (4-16 fit · 9-19 fwd); rlm_quiet->home (2-15 fit · 9-17 fwd); money_level->away (35-7 fit · 42-17 fwd*); sharp_gap->away (21-19 fit · 18-36 fwd*); money_moving->away (14-19 fit · 23-32 fwd*); consensus_gap->home (13-30 fit · 20-39 fwd*); pin_move->away (15-11 fit · 20-27 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | moneyline | away **SPLIT** | -3.1 | 5-2 | 215 (+215) | 220 | 0.8 | 213 ($20,000) |  | home 95% | 5% / 5% | 12414 | follow_move->away (17-18 fit · 27-29 fwd*); rlm->away (4-16 fit · 9-19 fwd); rlm_quiet->away (2-15 fit · 9-17 fwd); money_level->home (35-7 fit · 42-17 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*); pin_move->away (15-11 fit · 20-27 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | moneyline | away **SPLIT** | -3.1 | 4-2 | 810 (+810) | 640 | 2.6 | 633 ($20,000) |  |  | 2% / 11% | 15701 | follow_move->home (17-18 fit · 27-29 fwd*); money_level->home (35-7 fit · 42-17 fwd*); sharp_gap->away (21-19 fit · 18-36 fwd*); money_moving->away (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*); pin_value->away (2-7 fit · 4-16 fwd) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away **SPLIT** | -3.1 | 5-3 | 176 (+176) | 180 | 0.5 | 172 ($20,000) **retraced +1.9** |  | home 83% | 17% / 14% | 14742 | follow_move->away (17-18 fit · 27-29 fwd*); rlm->away (4-16 fit · 9-19 fwd); rlm_quiet->away (2-15 fit · 9-17 fwd); money_level->home (35-7 fit · 42-17 fwd*); sharp_gap->home (21-19 fit · 18-36 fwd*); money_moving->home (14-19 fit · 23-32 fwd*); consensus_gap->away (13-30 fit · 20-39 fwd*); pin_move->away (15-11 fit · 20-27 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | total | under **SPLIT** | -21.7 | 4-4 | 55.5 (-106) | 56.5 | 1 | 56 ($5,000) | +0.5 | over 73% | 27% / 21% | 25102 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-26 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | spread | away **SPLIT** | -26.9 | 4-3 | -1.5 (+100) | 1.5 | 3 | -1 ($30,000) | -0.5 |  | 48% / 53% | 17675 | follow_move->away (16-21 fit · 23-28-1 fwd*); money_level->away (25-17 fit · 28-29-1 fwd*); sharp_gap->away (17-25 fit · 27-24-1 fwd*); money_moving->home (10-21 fit · 21-32-1 fwd*); consensus_gap->home (5-3 fit · 6-8-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-28 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | total | under **SPLIT** | -59.7 | 4-3 | 40.5 (-115) | 39.5 | 1 | 40 ($5,000) | -0.5 |  | 29% / 34% | 17614 | money_delta->under (4-7 fit · 10-15 fwd); follow_move->over (10-9 fit · 33-12 fwd*); money_level->over (23-19 fit · 35-24 fwd*); sharp_gap->under (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-26 fwd*); pin_value->under (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 37-10 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_home | over | +0 | 1-1 | 22.5 (-111) | 20.5 | 2 | 20.5 ($2,000) | +2 |  | 0% / 0% | 21436 | follow_move->over (9-10 fit · 19-21 fwd*); pin_value->under (17-12 fit · 21-18 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_home | under | +0 | 1-0 | 26.5 (-111) | 26.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 25102 | pin_value->under (17-12 fit · 21-18 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_away | under | +0 | 1-0 | 17.5 (-113) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 12414 | pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-1 | 24.5 (-120) | 25.5 | 1 | 26.5 ($2,000) | +2 |  | 0% / 0% | 15252 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-18 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_away | over | +0 | 1-0 | 17.5 (-106) | 17.5 |  | 19.5 ($2,000) | -2 |  | 0% / 0% | 15252 | pin_value->over (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_home | over | +0 | 1-0 | 28.5 (-113) | 27.5 | 1 | 28.5 ($2,000) |  |  | 0% / 0% | 15701 | follow_move->over (9-10 fit · 19-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_home | under | +0 | 1-0 | 23.5 (-102) | 24.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 17675 | follow_move->under (9-10 fit · 19-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_away | under | +0 | 1-0 | 23.5 (+102) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 17675 | pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 18.5 (-104) | 20.5 | 2 | 21.5 ($2,000) | +3 |  | 0% / 0% | 10763 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-18 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-125) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 10763 | pin_value->over (14-12 fit · 16-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away | +0 | 4-0 | 3.5 (-105) | 6 | 2.5 | 3.5 ($30,000) |  |  | 53% / 53% | 14742 | follow_move->away (16-21 fit · 23-28-1 fwd*); money_level->away (25-17 fit · 28-29-1 fwd*); money_moving->away (10-21 fit · 21-32-1 fwd*); pin_move->away (8-10 fit · 19-28 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 27.5 (-120) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 14742 | pin_value->over (17-12 fit · 21-18 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-108) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 14742 | pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_home | under | +0 | 1-1 | 18.5 (-106) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 19356 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-18 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-111) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 22704 | pin_value->over (14-12 fit · 16-22 fwd*) |

