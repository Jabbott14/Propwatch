# NFL board

Generated 2026-12-30 19:29 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Cincinnati Bengals | total | over | Pinnacle | 50.5 -> 51.5 | — | 51.5 | 26% | 2.15 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | spread | home | Pinnacle | 3.5 -> 2.5 | — | 3 | 35% | 1.37 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | moneyline | home | Pinnacle | 157 -> 125 | — | 128 | 12% | 2.42 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Houston Texans @ Green Bay Packers | spread | away | Pinnacle | 4.5 -> 3.5 | — | 3.5 | 33% | 1.61 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Cleveland Browns | total | over | Pinnacle | 40 -> 41 | — | 40.5 | 39% | 1.44 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | Pinnacle | 1027 -> 991 | — | 1100 | 2% | 8.5 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | Pinnacle | 266 -> 253 | **+1** | 245 | 6% | 2.0 | 5-10 fit · 21-29 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | spread | home | FanDuel | 4.5 -> 3 | — | 3 | 35% | 1.37 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | moneyline | home | FanDuel | 140 -> 128 | — | 128 | 12% | 2.42 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Cleveland Browns | total | over | FanDuel | 39.5 -> 40.5 | — | 40.5 | 39% | 1.44 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Minnesota Vikings @ New York Jets | total | over | FanDuel | 37.5 -> 38.5 | — | 38.5 | 40% | 1.23 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | New York Giants @ Dallas Cowboys | total | over | FanDuel | 52.5 -> 53.5 | — | 53.5 | 24% | 1.46 | 6-14 fit · 18-26 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ Miami Dolphins | spread | home | FanDuel | 17.5 -> 16.5 | — | 16.5 | 30% | 0.83 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Chicago Bears | spread | home | FanDuel | -3.5 -> -5.5 | — | -5.5 | 22% | 0.82 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Kansas City Chiefs @ Los Angeles Chargers | spread | home | FanDuel | 8.5 -> 7.5 | **+1** | 7.5 | 19% | 0.95 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home | FanDuel | 172 -> 168 | — | 168 | 11% | 0.82 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Minnesota Vikings @ New York Jets | moneyline | home | FanDuel | 180 -> 166 | **+1.2** | 166 | 13% | 0.77 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | spread | home | FanDuel | 3 -> 2.5 | — | 2.5 | 34% | 1.12 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | moneyline | home | FanDuel | 138 -> 126 | — | 126 | 20% | 0.8 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New York Giants @ Dallas Cowboys | moneyline | away | FanDuel | 138 -> 128 | — | 128 | 35% | 1.0 | 9-32 fit · 44-53-2 fwd |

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
| Sun 13:00 | New York Giants @ Dallas Cowboys | total | over **SPLIT** | +60.5 | 5-2 | 53.5 (-110) | 52.5 | 1 | 53.5 ($3,000) |  | under 76% | 24% / 35% | 4806 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); rlm_quiet->over (3-4 fit · 20-10 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | total | under **SPLIT** | +30.4 | 4-2 | 43.5 (+100) | 43.5 |  | 44 ($3,000) | +0.5 |  | 53% / 63% | 4038 | money_delta->over (4-7 fit · 19-16 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | total | over **SPLIT** | +24.6 | 4-4 | 38.5 (-105) | 37.5 | 1 | 37.5 ($3,000) | +1 | under 60% | 40% / 49% | 4574 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | total | under | +46 | 4-1 | 49.5 (-110) | 50.5 | 1 | 49.5 ($3,000) |  |  | 48% / 55% | 5346 | follow_move->under (10-9 fit · 42-22 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | total | under | +32.4 | 5-0 | 42.5 (-115) | 42.5 |  | 41.5 ($3,000) | -1 |  | 61% / 69% | 3135 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | total | over | +29 | 7-0 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 26% / 56% | 13838 | money_delta->over (4-7 fit · 19-16 fwd*); pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_move->over (14-13 fit · 48-23 fwd*); pin_rlm->over (3-1 fit · 9-3 fwd) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | total | over | +27 | 8-1 | 40.5 (-120) | 39.5 | 1 | 41 ($3,000) | -0.5 | under 61% | 39% / 56% | 5392 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->over (14-13 fit · 48-23 fwd*); pin_rlm->over (3-1 fit · 9-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | total | under | +11.2 | 4-0 | 38.5 (-115) | 38.5 |  | 38.5 ($3,000) |  |  | 38% / 51% | 3720 | pre_move->under (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | total | over | +11.2 | 3-1 | 46.5 (-112) | 46.5 |  | 46.5 ($3,000) |  |  | 23% / 30% | 2675 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | total | under | +11.2 | 3-0 | 38.5 (-105) | 38.5 |  | 38.5 ($3,000) |  |  | 65% / 71% | 7568 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | total | over **SPLIT** | +6.8 | 3-2 | 44.5 (-115) | 44.5 |  | 45 ($3,000) | -0.5 |  | 31% / 46% | 2155 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | spread | away **SPLIT** | +6 | 3-2 | 17.5 (-120) | 3 | 14.5 | 17.5 ($20,000) |  |  | 34% / 41% | 3342 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); consensus_gap->away (5-3 fit · 8-10-1 fwd) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | moneyline | away **SPLIT** | +4.3 | 5-2 | 215 (+215) | 184 | 3.5 | 202 ($10,000) |  |  | 24% / 51% | 5346 | money_delta->away (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | moneyline | away **SPLIT** | +3.7 | 5-2 | 1100 (+1100) | 1100 |  | 991 ($10,000) |  |  | 2% / 17% | 3342 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 20:20 | Denver Broncos @ New England Patriots | spread | home **SPLIT** | +3.4 | 8-2 | 3 (-120) | 4.5 | 1.5 | 2.5 ($20,000) | +0.5 | away 65% | 35% / 48% | 7568 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); consensus_gap->home (5-3 fit · 8-10-1 fwd); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | spread | away **SPLIT** | +2.6 | 3-2 | -4.5 (+100) | -4.5 |  | -4.5 ($20,000) |  |  | 56% / 71% | 4574 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | spread | away **SPLIT** | +2.6 | 3-2 | 2.5 (+100) | 3 | 0.5 | 3 ($10,000) | -0.5 |  | 63% / 65% | 4806 | follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | spread | home **SPLIT** | +2.6 | 4-4 | 2.5 (+100) | 3 | 0.5 | 3 ($20,000) | -0.5 | away 66% | 34% / 38% | 2155 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | moneyline | home **SPLIT** | +2.5 | 3-3 | -670 (-670) | -460 | 4.9 | -513 ($20,000) |  |  | 95% / 93% | 13838 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | moneyline | home **SPLIT** | +2.5 | 3-2 | -255 (-255) | -250 | 0.4 | -222 ($10,000) |  |  | 96% / 96% | 5392 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | moneyline | away **SPLIT** | +2.5 | 3-3 | -2000 (-2000) | -1800 | 0.9 | -1723 ($5,000) |  |  | 97% / 90% | 4038 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | total | over **SPLIT** | +2.3 | 4-4 | 40.5 (-115) | 39.5 | 1 | 41 ($3,000) | -0.5 |  | 44% / 40% | 3342 | money_delta->over (4-7 fit · 19-16 fwd*); follow_move->over (10-9 fit · 42-22 fwd*); rlm_quiet->over (3-4 fit · 20-10 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | total | over | +6.8 | 3-1 | 40.5 (-110) | 40.5 |  | 40.5 ($3,000) |  |  | 34% / 63% | 2741 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | total | under | +6.8 | 2-1 | 45.5 (-112) | 45.5 |  | 45.5 ($3,000) |  |  | 39% / 50% | 4796 | pre_move->under (1-2 fit · 1-0 fwd); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | moneyline | away | +3.7 | 6-1 | 245 (+245) | 245 |  | 253 ($20,000) **retraced +1** |  |  | 6% / 12% | 5992 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | spread | home | +2.6 | 5-1 | -10.5 (-112) | -8.5 | 2 | -11 ($30,000) | +0.5 |  | 65% / 70% | 13838 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | spread | home | +2.6 | 3-1 | -4.5 (-115) | -4.5 |  | -4.5 ($20,000) |  |  | 72% / 75% | 5392 | money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | spread | away | +2.6 | 3-0 | -3.5 (-115) | -3.5 |  | -3.5 ($20,000) |  |  | 72% / 78% | 2741 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | spread | away | +2.6 | 2-1 | -3.5 (-105) | -3.5 |  | -3.5 ($20,000) |  |  | 49% / 58% | 4796 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | spread | away | +2.6 | 3-0 | -5.5 (-112) | -5.5 |  | -5.5 ($20,000) |  |  | 76% / 83% | 2675 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | moneyline | away | +2.5 | 5-0 | -136 (-136) | -126 | 1.8 | -133 ($10,000) |  |  | 75% / 88% | 3720 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | moneyline | away | +2.5 | 5-0 | -188 (-188) | -174 | 1.9 | -192 ($10,000) |  |  | 85% / 89% | 4796 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | moneyline | away | +2.5 | 3-0 | -275 (-275) | -275 |  | -263 ($10,000) |  |  | 94% / 96% | 2675 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | moneyline | home | +2.5 | 2-1 | -198 (-198) | -198 |  | -188 ($10,000) |  |  | 93% / 94% | 3135 | money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_away | under | +2.2 | 1-1 | 17.5 (-111) | 19.5 | 2 | 19.5 ($2,000) | +2 |  | 0% / 0% | 5992 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_away | over | +2.2 | 1-1 | 17.5 (-111) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 5392 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_away | under | +2.2 | 1-1 | 20.5 (-108) | 21.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 4574 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | tt_away | over | +2.2 | 1-0 | 24.5 (-106) | 23.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 4796 | follow_move->over (9-7 fit · 29-24 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | tt_away | under | +2.2 | 1-1 | 21.5 (-108) | 23.5 | 2 | 22.5 ($2,000) | +1 |  | 0% / 0% | 5346 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_away | over | +2.2 | 2-0 | 11.5 (-118) | 10.5 | 1 | 13.5 ($2,000) | -2 |  | 0% / 0% | 3342 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Minnesota Vikings @ New York Jets | moneyline | home **SPLIT** | -2.5 | 3-3 | 166 (+166) | 180 | 1.9 | 180 ($10,000) **retraced +1.2** |  | away 87% | 13% / 10% | 4574 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | moneyline | away **SPLIT** | -2.5 | 4-2 | 128 (+128) | 138 | 1.8 | 134 ($5,000) |  | home 65% | 35% / 35% | 4806 | follow_move->away (17-18 fit · 44-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | moneyline | home **SPLIT** | -2.5 | 5-2 | 126 (+126) | 138 | 2.2 | 124 ($10,000) |  | away 80% | 20% / 16% | 2155 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -2.5 | 3-3 | 168 (+168) | 172 | 0.5 | 171 ($10,000) |  | away 89% | 11% / 9% | 2741 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | spread | home **SPLIT** | -2.6 | 3-3 | -6.5 (-110) | -7.5 | 1 | -7 ($30,000) | +0.5 |  | 48% / 43% | 5992 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | spread | home **SPLIT** | -2.6 | 5-2 | 7.5 (-115) | 8.5 | 1 | 7.5 ($20,000) **retraced +1** |  | away 81% | 19% / 18% | 7860 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | spread | home **SPLIT** | -2.6 | 5-4 | 16.5 (-105) | 17.5 | 1 | 17 ($10,000) | -0.5 | away 70% | 30% / 25% | 4038 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | spread | home **SPLIT** | -2.6 | 4-3 | 2.5 (-110) | 1.5 | 1 | 1 ($20,000) | +1.5 |  | 45% / 35% | 3720 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | spread | home **SPLIT** | -2.6 | 5-2 | -5.5 (-115) | -3.5 | 2 | -5.5 ($20,000) |  | away 78% | 22% / 18% | 5346 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | moneyline | away **SPLIT** | -3.7 | 3-2 | -430 (-430) | -375 | 2.3 | -384 ($10,000) **retraced +2.6** |  |  | 97% / 98% | 7860 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd) |
| Sun 20:20 | Denver Broncos @ New England Patriots | moneyline | home **SPLIT** | -6.9 | 9-2 | 128 (+128) | 140 | 2.2 | 125 ($10,000) |  | away 88% | 12% / 29% | 7568 | money_delta->home (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_ratio->home (3-7 fit · 5-14 fwd); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*); pin_rlm->home (2-7 fit · 8-18 fwd) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | total | over **SPLIT** | -26 | 5-2 | 43.5 (-112) | 45.5 | 2 | 44 ($5,000) | -0.5 |  | 36% / 52% | 5992 | money_delta->over (4-7 fit · 19-16 fwd*); follow_move->under (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | tt_home | over | +0 | 1-1 | 31.5 (-113) | 30.5 | 1 | 28.5 ($2,000) | +3 |  | 0% / 0% | 13838 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 25.5 (-113) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 5992 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_home | over | +0 | 1-0 | 17.5 (-100) | 17.5 |  | 18.5 ($2,000) | -1 |  | 0% / 0% | 7860 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_away | over | +0 | 1-0 | 26.5 (-118) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 7860 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_home | over | +0 | 1-0 | 23.5 (-108) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 5392 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_home | over | +0 | 1-0 | 16.5 (-118) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 4574 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_home | over | +0 | 1-0 | 27.5 (-120) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 4806 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_away | under | +0 | 1-0 | 25.5 (-106) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 4806 | pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | tt_home | over | +0 | 1-0 | 13.5 (-108) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 4038 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_away | over | +0 | 1-0 | 19.5 (-128) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 3720 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-0 | 18.5 (-115) | 18.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 2741 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_home | over | +0 | 2-0 | 29.5 (-111) | 28.5 | 1 | 31.5 ($2,000) | -2 |  | 0% / 0% | 3342 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_home | over | +0 | 1-1 | 18.5 (-113) | 17.5 | 1 | 16.5 ($2,000) | +2 |  | 0% / 0% | 7568 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_away | over | +0 | 1-0 | 20.5 (-104) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 7568 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | spread | away | +0 | 7-0 | 3.5 (-110) | 3.5 |  | 3.5 ($20,000) |  |  | 33% / 53% | 3135 | money_delta->away (3-14 fit · 17-18-2 fwd*); pre_move->away (1-3 fit · 3-0 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*); pin_rlm->away (0-2 fit · 4-8 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_home | over | +0 | 2-0 | 23.5 (-100) | 22.5 | 1 | 24.5 ($2,000) | -1 |  | 0% / 0% | 3135 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_away | over | +0 | 1-0 | 19.5 (-106) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 3135 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | total | over | -8 | 6-1 | 43.5 (-115) | 43.5 |  | 44 ($5,000) | -0.5 |  | 35% / 59% | 7860 | money_delta->over (4-7 fit · 19-16 fwd*); pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |

