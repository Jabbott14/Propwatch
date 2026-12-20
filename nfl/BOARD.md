# NFL board

Generated 2026-12-20 13:42 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Pittsburgh Steelers | total | under | Pinnacle | 39 -> 38.5 | — | 39.5 | 29% | 1.28 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Detroit Lions @ Minnesota Vikings | spread | home | Pinnacle | -3 -> -4.5 | — | -4.5 | 21% | 1.24 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | spread | home | Pinnacle | 2.5 -> -4 | — | -3.5 | 38% | 1.26 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | Pinnacle | 46.5 -> 40 | — | 40.5 | 20% | 1.75 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Green Bay Packers | moneyline | away | Pinnacle | 620 -> 654 | — | 810 | 2% | 4.5 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | total | under | Pinnacle | 39 -> 37.5 | — | 37.5 | 18% | 1.28 | 5-10 fit · 12-22 fwd |
| FanDuel moved vs public | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -4.5 | — | -4.5 | 21% | 1.24 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | spread | home | FanDuel | 1.5 -> -3.5 | — | -3.5 | 38% | 1.26 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | FanDuel | 44.5 -> 40.5 | — | 40.5 | 20% | 1.75 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | New England Patriots @ Kansas City Chiefs | total | under | FanDuel | 38.5 -> 37.5 | — | 37.5 | 18% | 1.28 | 6-14 fit · 11-20 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | total | under | FanDuel | 56.5 -> 55.5 | — | 55.5 | 24% | 0.75 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | moneyline | home | FanDuel | 168 -> 150 | **+2.3** | 150 | 10% | 0.4 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ New York Giants | spread | home | FanDuel | -2.5 -> -3 | **+0.5** | -3 | 30% | 1.13 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 172 | **+1.7** | 172 | 17% | 0.59 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | total | under | FanDuel | 45.5 -> 44.5 | — | 44.5 | 27% | 1.07 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Tennessee Titans | total | under | FanDuel | 48.5 -> 46.5 | — | 46.5 | 27% | 1.04 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | Miami Dolphins @ Green Bay Packers | spread | away | FanDuel | 14 -> 13.5 | **+0.5** | 13.5 | 16% | 1.06 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Tampa Bay Buccaneers | total | under | FanDuel | 43.5 -> 42.5 | **+1** | 42.5 | 21% | 0.86 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Arizona Cardinals | total | under | FanDuel | 44.5 -> 43.5 | — | 43.5 | 26% | 0.81 | 9-32 fit · 34-43-1 fwd |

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
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | under **SPLIT** | +56.8 | 5-2 | 44.5 (-105) | 45.5 | 1 | 44.5 ($6,000) |  | over 73% | 27% / 29% | 30696 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->under (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_move->under (14-13 fit · 38-10 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | total | under **SPLIT** | +41.2 | 4-4 | 42.5 (-105) | 43.5 | 1 | 43.5 ($6,000) **retraced +1** | +1 | over 79% | 21% / 18% | 23708 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_value->over (12-11 fit · 14-13 fwd); pin_move->under (14-13 fit · 38-10 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | under **SPLIT** | +41.2 | 4-3 | 43.5 (-112) | 44.5 | 1 | 43.5 ($6,000) |  | over 74% | 26% / 21% | 16438 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_move->under (14-13 fit · 38-10 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | spread | home **SPLIT** | +39 | 5-2 | -6.5 (-110) | -6.5 |  | -7 ($50,000) | +0.5 |  | 62% / 64% | 23708 | money_delta->away (3-14 fit · 9-11 fwd); money_level->home (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 20-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | spread | home **SPLIT** | +31 | 5-2 | 1.5 (-120) | -1.5 | 3 | -1 ($50,000) **retraced +2** | +2.5 |  | 50% / 51% | 27434 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->home (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*); consensus_gap->home (5-3 fit · 6-9-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 20-28 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | under **SPLIT** | +29.1 | 7-2 | 37.5 (-115) | 38.5 | 1 | 37.5 ($5,000) |  | over 82% | 18% / 23% | 14151 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->under (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_move->under (14-13 fit · 38-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | spread | home **SPLIT** | +21.5 | 9-2 | -3.5 (-115) | 1.5 | 5 | -4 ($50,000) | +0.5 | away 62% | 38% / 48% | 24031 | money_delta->home (3-14 fit · 9-11 fwd); follow_move->home (16-21 fit · 24-28-1 fwd*); rlm->home (1-11 fit · 10-15-1 fwd); rlm_ratio->home (0-6 fit · 3-5 fwd); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*); consensus_gap->away (5-3 fit · 6-9-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 20-28 fwd*); pin_rlm->home (0-2 fit · 4-6 fwd) |
| Sun 13:00 | Cleveland Browns @ New York Giants | total | over | +77.6 | 5-0 | 41.5 (-108) | 39.5 | 2 | 41.5 ($6,000) |  |  | 78% / 81% | 32846 | follow_move->over (10-9 fit · 33-12 fwd*); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_move->over (14-13 fit · 38-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | total | over | +77.6 | 5-0 | 43.5 (+100) | 41.5 | 2 | 43.5 ($6,000) |  |  | 77% / 89% | 20038 | follow_move->over (10-9 fit · 33-12 fwd*); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_move->over (14-13 fit · 38-10 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | total | under | +57 | 7-1 | 46.5 (-110) | 48.5 | 2 | 46 ($6,000) | -0.5 | over 73% | 27% / 28% | 27434 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->under (21-22 fit · 32-23 fwd*); money_moving->under (15-18 fit · 30-27 fwd*); pin_value->under (12-11 fit · 14-13 fwd); pin_move->under (14-13 fit · 38-10 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over | +51.6 | 4-1 | 44.5 (-116) | 44.5 |  | 45.5 ($6,000) | -1 |  | 74% / 76% | 27369 | money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->under (15-18 fit · 30-27 fwd*); pin_value->over (12-11 fit · 14-13 fwd); pin_move->over (14-13 fit · 38-10 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | total | over | +44 | 4-0 | 43.5 (-110) | 42.5 | 1 | 43.5 ($6,000) **retraced +1** |  |  | 77% / 88% | 23319 | follow_move->over (10-9 fit · 33-12 fwd*); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | total | under | +29.1 | 7-1 | 39.5 (-115) | 39.5 |  | 38.5 ($6,000) | -1 |  | 29% / 37% | 26273 | money_delta->under (4-7 fit · 10-15 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->under (21-22 fit · 32-23 fwd*); money_moving->under (15-18 fit · 30-27 fwd*); pin_value->under (12-11 fit · 14-13 fwd); pin_move->under (14-13 fit · 38-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | total | under | +29.1 | 9-1 | 40.5 (-115) | 44.5 | 4 | 40 ($6,000) | -0.5 | over 80% | 20% / 35% | 24031 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->under (21-22 fit · 32-23 fwd*); money_moving->under (15-18 fit · 30-27 fwd*); pin_value->under (12-11 fit · 14-13 fwd); pin_move->under (14-13 fit · 38-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away | +27.6 | 6-0 | -6.5 (-120) | -4.5 | 2 | -7 ($50,000) | +0.5 |  | 74% / 78% | 27369 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->away (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 20-28 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away | +24.2 | 6-1 | -4.5 (-110) | -3 | 1.5 | -5 ($40,000) | +0.5 |  | 53% / 61% | 16438 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->away (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); consensus_gap->home (5-3 fit · 6-9-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 20-28 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over | +18.2 | 3-1 | 51.5 (-114) | 51.5 |  | 51 ($6,000) | +0.5 |  | 79% / 87% | 21754 | money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_value->under (12-11 fit · 14-13 fwd) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home | +14.1 | 4-0 | -10.5 (-110) | -10.5 |  | -10.5 ($20,000) |  |  | 47% / 54% | 14151 | money_level->home (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Cleveland Browns @ New York Giants | moneyline | away **SPLIT** | +1.9 | 3-2 | 130 (+130) | 124 | 1.3 | 133 ($30,000) **retraced +2.4** |  |  | 47% / 54% | 32846 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | moneyline | home **SPLIT** | +1.9 | 4-3 | -280 (-280) | -270 | 0.7 | -245 ($20,000) |  |  | 95% / 96% | 20038 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->home (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_value->away (2-7 fit · 4-16 fwd); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | moneyline | home **SPLIT** | +1.9 | 4-2 | -200 (-200) | -120 | 12.1 | -198 ($30,000) |  |  | 56% / 55% | 24031 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_move->home (15-11 fit · 21-27 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | home **SPLIT** | +1.9 | 2-2 | -670 (-670) | -590 | 1.5 | -635 ($10,000) |  |  | 96% / 91% | 14151 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_away | under | +5.1 | 2-0 | 17.5 (-113) | 22.5 | 5 | 17.5 ($2,000) |  |  | 0% / 0% | 24031 | follow_move->under (9-7 fit · 19-16 fwd*); pin_move->under (1-0 fit · 0-0 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_home | over | +3.4 | 2-0 | 22.5 (-113) | 22.5 |  | 23.5 ($2,000) | -1 |  | 0% / 0% | 24031 | pin_value->over (17-12 fit · 21-19 fwd*); pin_move->over (1-0 fit · 0-1 fwd) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | spread | home | +2.7 | 3-1 | -2.5 (-115) | -3 | 0.5 | -2.5 ($50,000) |  |  | 54% / 59% | 26273 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->home (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | spread | away | +2.7 | 4-1 | 5.5 (-110) | 5.5 |  | 5.5 ($50,000) |  |  | 29% / 30% | 20038 | money_delta->away (3-14 fit · 9-11 fwd); money_level->home (25-17 fit · 28-30-1 fwd*); sharp_gap->away (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); pin_move->away (8-10 fit · 20-28 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | spread | away | +2.7 | 5-1 | 13.5 (-110) | 14 | 0.5 | 13.5 ($50,000) |  | home 84% | 16% / 17% | 23319 | follow_move->away (16-21 fit · 24-28-1 fwd*); rlm->away (1-11 fit · 10-15-1 fwd); rlm_quiet->away (1-9 fit · 10-15-1 fwd); money_level->home (25-17 fit · 28-30-1 fwd*); sharp_gap->away (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away | +2.7 | 5-0 | 3.5 (-105) | 6 | 2.5 | 3.5 ($50,000) |  |  | 54% / 55% | 21754 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->away (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); pin_move->away (8-10 fit · 20-28 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | moneyline | home | +1.9 | 4-1 | -144 (-144) | -142 | 0.3 | -141 ($30,000) |  |  | 79% / 80% | 26273 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->home (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | away | +1.9 | 5-1 | -300 (-300) | -295 | 0.4 | -288 ($30,000) |  |  | 97% / 98% | 27369 | follow_move->away (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->home (13-30 fit · 20-40 fwd*); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_away | over | +1.8 | 1-1 | 19.5 (-122) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 32846 | follow_move->over (9-7 fit · 19-16 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_away | over | +1.8 | 1-1 | 18.5 (-113) | 17.5 | 1 | 16.5 ($2,000) | +2 |  | 0% / 0% | 20038 | follow_move->over (9-7 fit · 19-16 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | over | +1.8 | 1-1 | 26.5 (-113) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 27369 | follow_move->over (9-7 fit · 19-16 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_away | under | +1.8 | 1-1 | 12.5 (+102) | 13.5 | 1 | 13.5 ($2,000) | +1 |  | 0% / 0% | 14151 | follow_move->under (9-7 fit · 19-16 fwd*); pin_value->over (14-12 fit · 16-22 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | moneyline | home **SPLIT** | -0.1 | 4-4 | -104 (-104) | -118 | 3.1 | -112 ($30,000) **retraced +3.8** |  |  | 43% / 44% | 27434 | money_delta->home (4-5 fit · 5-12 fwd); follow_move->away (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->home (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_value->home (2-7 fit · 4-16 fwd); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | home **SPLIT** | -0.1 | 5-3 | 198 (+198) | 150 | 6.4 | 186 ($20,000) **retraced +2.5** |  |  | 18% / 31% | 16438 | money_delta->home (4-5 fit · 5-12 fwd); follow_move->away (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->home (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->home (13-30 fit · 20-40 fwd*); pin_value->home (2-7 fit · 4-16 fwd); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | moneyline | home **SPLIT** | -1.9 | 4-4 | 150 (+150) | 168 | 2.7 | 154 ($30,000) **retraced +2.3** |  | away 90% | 10% / 4% | 40404 | follow_move->home (17-18 fit · 28-29 fwd*); rlm->home (4-16 fit · 9-19 fwd); rlm_quiet->home (2-15 fit · 9-17 fwd); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->home (13-30 fit · 20-40 fwd*); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away **SPLIT** | -1.9 | 3-2 | 265 (+265) | 260 | 0.6 | 257 ($30,000) |  |  | 5% / 10% | 23708 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | moneyline | away **SPLIT** | -1.9 | 5-2 | 810 (+810) | 640 | 2.6 | 654 ($20,000) |  |  | 2% / 9% | 23319 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_value->away (2-7 fit · 4-16 fwd); pin_rlm->away (2-7 fit · 3-14 fwd) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away **SPLIT** | -1.9 | 5-3 | 172 (+172) | 180 | 1 | 173 ($30,000) **retraced +1.7** |  | home 83% | 17% / 10% | 21754 | follow_move->away (17-18 fit · 28-29 fwd*); rlm->away (4-16 fit · 9-19 fwd); rlm_quiet->away (2-15 fit · 9-17 fwd); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->home (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | home **SPLIT** | -1.9 | 3-3 | -200 (-200) | -196 | 0.5 | -201 ($30,000) **retraced +2.2** |  |  | 62% / 49% | 30696 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_move->home (15-11 fit · 21-27 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | home **SPLIT** | -3.4 | 8-2 | -4.5 (+100) | -2.5 | 2 | -4.5 ($50,000) |  | away 79% | 21% / 26% | 30696 | follow_move->home (16-21 fit · 24-28-1 fwd*); rlm->home (1-11 fit · 10-15-1 fwd); rlm_ratio->home (0-6 fit · 3-5 fwd); rlm_quiet->home (1-9 fit · 10-15-1 fwd); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*); consensus_gap->away (5-3 fit · 6-9-1 fwd); pin_move->home (8-10 fit · 20-28 fwd*); pin_rlm->home (0-2 fit · 4-6 fwd) |
| Sun 13:00 | Cleveland Browns @ New York Giants | spread | home **SPLIT** | -25.6 | 5-3 | -3 (-105) | -2.5 | 0.5 | -2.5 ($50,000) | -0.5 | away 70% | 30% / 34% | 32846 | follow_move->home (16-21 fit · 24-28-1 fwd*); rlm->home (1-11 fit · 10-15-1 fwd); rlm_quiet->home (1-9 fit · 10-15-1 fwd); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*); consensus_gap->away (5-3 fit · 6-9-1 fwd); pin_value->away (16-3 fit · 12-14 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | total | under **SPLIT** | -25.8 | 4-4 | 55.5 (-106) | 56.5 | 1 | 56 ($6,000) | +0.5 | over 76% | 24% / 18% | 40404 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->under (15-18 fit · 30-27 fwd*); pin_value->over (12-11 fit · 14-13 fwd); pin_move->over (14-13 fit · 38-10 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_home | over | +0 | 1-1 | 22.5 (-111) | 20.5 | 2 | 20.5 ($2,000) | +2 |  | 0% / 0% | 32846 | follow_move->over (9-10 fit · 19-21 fwd*); pin_value->under (17-12 fit · 21-19 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_home | under | +0 | 1-0 | 26.5 (-108) | 26.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 40404 | pin_value->under (17-12 fit · 21-19 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_away | under | +0 | 1-0 | 30.5 (-125) | 30.5 |  | 27.5 ($2,000) | -3 |  | 0% / 0% | 40404 | pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_home | over | +0 | 1-1 | 24.5 (-100) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 20038 | follow_move->over (9-10 fit · 19-21 fwd*); pin_value->under (17-12 fit · 21-19 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-1 | 24.5 (-115) | 25.5 | 1 | 26.5 ($2,000) | +2 |  | 0% / 0% | 23708 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-19 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_away | over | +0 | 1-0 | 17.5 (-111) | 17.5 |  | 19.5 ($2,000) | -2 |  | 0% / 0% | 23708 | pin_value->over (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_home | over | +0 | 1-0 | 28.5 (-113) | 27.5 | 1 | 28.5 ($2,000) |  |  | 0% / 0% | 23319 | follow_move->over (9-10 fit · 19-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_home | under | +0 | 1-0 | 23.5 (-120) | 24.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 27434 | follow_move->under (9-10 fit · 19-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_away | under | +0 | 1-0 | 23.5 (-115) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 27434 | pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 19.5 (-113) | 20.5 | 1 | 21.5 ($2,000) | +2 |  | 0% / 0% | 16438 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-19 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-130) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 16438 | pin_value->over (14-12 fit · 16-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 28.5 (-108) | 27.5 | 1 | 28.5 ($2,000) |  |  | 0% / 0% | 21754 | follow_move->over (9-10 fit · 19-21 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-100) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 21754 | pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-104) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 30696 | pin_value->over (14-12 fit · 16-22 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | spread | away | -2.7 | 3-1 | -3.5 (+100) | -3.5 |  | -3.5 ($50,000) |  |  | 66% / 60% | 40404 | money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); pin_move->away (8-10 fit · 20-28 fwd*) |

