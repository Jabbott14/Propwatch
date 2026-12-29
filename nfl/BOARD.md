# NFL board

Generated 2026-12-29 18:24 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Cincinnati Bengals | total | over | Pinnacle | 50.5 -> 51.5 | — | 51.5 | 27% | 1.41 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | spread | home | Pinnacle | 3.5 -> 3 | — | 3 | 40% | 1.45 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Cleveland Browns | moneyline | away | Pinnacle | 227 -> 191 | — | 205 | 4% | 1.25 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | Pinnacle | 1027 -> 1002 | — | 1100 | 2% | 12.0 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | Pinnacle | 266 -> 242 | — | 245 | 6% | 1.83 | 5-10 fit · 21-29 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | spread | home | FanDuel | 4.5 -> 3 | — | 3 | 40% | 1.45 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | New York Giants @ Dallas Cowboys | total | over | FanDuel | 52.5 -> 53.5 | — | 53.5 | 19% | 1.89 | 6-14 fit · 18-26 fwd |
| line moved off the public (no ratio test) | Kansas City Chiefs @ Los Angeles Chargers | spread | home | FanDuel | 8.5 -> 7 | **+0.5** | 7 | 22% | 0.82 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home | FanDuel | 172 -> 168 | — | 168 | 11% | 0.91 | 9-32 fit · 44-53-2 fwd |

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
| Sun 13:00 | New York Giants @ Dallas Cowboys | total | over | +62.7 | 5-1 | 53.5 (-110) | 52.5 | 1 | 53.5 ($3,000) |  | under 81% | 19% / 36% | 2589 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); rlm_quiet->over (3-4 fit · 20-10 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | total | under | +30.2 | 3-1 | 43.5 (-105) | 43.5 |  | 44 ($3,000) | +0.5 |  | 63% / 71% | 2342 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | total | under | +30.2 | 3-1 | 39.5 (-105) | 39.5 |  | 41 ($3,000) | +1.5 |  | 67% / 69% | 1640 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | total | under | +30.2 | 4-0 | 42.5 (-115) | 42.5 |  | 41.5 ($3,000) | -1 |  | 67% / 70% | 1625 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | total | over | +27 | 4-1 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 27% / 38% | 6522 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); pin_move->over (14-13 fit · 48-23 fwd*); pin_rlm->over (3-1 fit · 9-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | total | over | +11.2 | 3-1 | 46.5 (-108) | 46.5 |  | 46.5 ($3,000) |  |  | 21% / 26% | 1403 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Denver Broncos @ New England Patriots | moneyline | home **SPLIT** | +3.7 | 3-2 | 142 (+142) | 140 | 0.3 | 137 ($10,000) |  |  | 13% / 15% | 4836 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | spread | away **SPLIT** | +2.6 | 3-2 | 6.5 (-110) | 7.5 | 1 | 7 ($20,000) | -0.5 |  | 49% / 63% | 2933 | follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | spread | away **SPLIT** | +2.6 | 2-2 | -1.5 (-110) | -1.5 |  | -1 ($20,000) | -0.5 |  | 60% / 75% | 2064 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | spread | away **SPLIT** | +2.6 | 2-2 | 3.5 (-104) | 3.5 |  | 4.5 ($20,000) | -1 |  | 76% / 85% | 2423 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | spread | home **SPLIT** | +0.8 | 5-2 | 7 (+100) | 8.5 | 1.5 | 7 ($20,000) |  | away 78% | 22% / 18% | 4513 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); consensus_gap->home (5-3 fit · 8-10-1 fwd); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | total | over | +9 | 2-1 | 45.5 (-105) | 45.5 |  | 45.5 ($5,000) |  |  | 31% / 40% | 2933 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | total | over | +9 | 3-1 | 44.5 (-115) | 44.5 |  | 45 ($3,000) | -0.5 |  | 27% / 44% | 1226 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); pin_value->over (12-11 fit · 21-19 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | total | under | +9 | 2-1 | 38.5 (-115) | 38.5 |  | 38.5 ($3,000) |  |  | 37% / 47% | 2064 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | total | under | +9 | 2-0 | 50.5 (-105) | 50.5 |  | 50.5 ($3,000) |  |  | 56% / 68% | 2423 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | total | under | +9 | 2-0 | 38.5 (-105) | 38.5 |  | 38.5 ($3,000) |  |  | 72% / 75% | 4836 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | total | over | +6.8 | 4-1 | 39.5 (-116) | 39.5 |  | 40 ($3,000) | -0.5 |  | 33% / 51% | 2645 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | total | over | +6.8 | 3-1 | 40.5 (-110) | 40.5 |  | 40.5 ($3,000) |  |  | 31% / 66% | 1443 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | total | under | +6.8 | 3-1 | 45.5 (-116) | 45.5 |  | 45.5 ($3,000) |  |  | 40% / 60% | 2332 | pre_move->under (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | moneyline | away | +3.7 | 5-1 | 245 (+245) | 245 |  | 242 ($10,000) |  |  | 6% / 11% | 2933 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | +3.7 | 5-1 | 1100 (+1100) | 1100 |  | 1002 ($10,000) |  |  | 2% / 24% | 1640 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 20:20 | Denver Broncos @ New England Patriots | spread | home | +3.4 | 8-0 | 3 (-105) | 4.5 | 1.5 | 3 ($20,000) |  | away 60% | 40% / 58% | 4836 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); consensus_gap->home (5-3 fit · 8-10-1 fwd); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | spread | home | +2.6 | 4-0 | -8.5 (-105) | -8.5 |  | -10 ($20,000) | +1.5 |  | 64% / 72% | 6522 | money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | spread | home | +2.6 | 3-1 | -4.5 (-116) | -4.5 |  | -4.5 ($20,000) |  |  | 68% / 70% | 2645 | money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | spread | away | +2.6 | 4-0 | -4.5 (-110) | -4.5 |  | -4.5 ($20,000) |  |  | 58% / 79% | 2802 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | spread | away | +2.6 | 2-0 | 3 (-110) | 3 |  | 3 ($10,000) |  |  | 61% / 66% | 2589 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | spread | home | +2.6 | 3-1 | 3 (-114) | 3 |  | 2.5 ($20,000) | +0.5 |  | 34% / 45% | 1226 | pre_move->home (1-3 fit · 3-0 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | spread | away | +2.6 | 3-1 | -17.5 (+100) | -17.5 |  | -17 ($10,000) | -0.5 |  | 71% / 81% | 2342 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | spread | away | +2.6 | 2-0 | -3.5 (-115) | -3.5 |  | -3.5 ($20,000) |  |  | 70% / 74% | 1443 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | spread | away | +2.6 | 2-1 | -3.5 (+100) | -3.5 |  | -3.5 ($20,000) |  |  | 52% / 68% | 2332 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | spread | away | +2.6 | 2-0 | -5.5 (-110) | -5.5 |  | -5.5 ($10,000) |  |  | 74% / 80% | 1403 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | moneyline | away | +2.5 | 3-0 | -215 (-215) | -215 |  | -220 ($10,000) |  |  | 90% / 93% | 2802 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | moneyline | home | +2.5 | 1-1 | -164 (-164) | -164 |  | -166 ($5,000) |  |  | 66% / 60% | 2589 | money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | moneyline | away | +2.5 | 2-0 | -164 (-164) | -164 |  | -157 ($10,000) **retraced +1** |  |  | 76% / 86% | 1226 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | moneyline | away | +2.5 | 3-0 | -126 (-126) | -126 |  | -121 ($10,000) |  |  | 80% / 90% | 2064 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | moneyline | away | +2.5 | 3-0 | -174 (-174) | -174 |  | -174 ($10,000) **retraced +1.3** |  |  | 86% / 89% | 2332 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | moneyline | away | +2.5 | 2-1 | -275 (-275) | -275 |  | -249 ($5,000) |  |  | 94% / 95% | 1403 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | moneyline | home | +2.5 | 1-1 | -220 (-220) | -220 |  | -213 ($10,000) |  |  | 82% / 79% | 2423 | money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | moneyline | home | +2.5 | 2-1 | -198 (-198) | -198 |  | -186 ($10,000) |  |  | 94% / 95% | 1625 | money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | moneyline | away **SPLIT** | -2.5 | 3-2 | 360 (+360) | 360 |  | 324 ($10,000) |  |  | 4% / 5% | 6522 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | moneyline | home **SPLIT** | -2.5 | 2-2 | 980 (+980) | 980 |  | 1092 ($5,000) |  |  | 3% / 9% | 2342 | pre_move->home (1-3 fit · 1-3 fwd); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -2.5 | 3-3 | 168 (+168) | 172 | 0.5 | 171 ($10,000) |  | away 89% | 11% / 10% | 1443 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | spread | home **SPLIT** | -2.6 | 2-2 | -3.5 (-110) | -3.5 |  | -3.5 ($20,000) |  |  | 67% / 63% | 1625 | money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | moneyline | away **SPLIT** | -3.7 | 3-3 | -405 (-405) | -375 | 1.2 | -336 ($10,000) |  |  | 97% / 98% | 4513 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | spread | home **SPLIT** | -6 | 2-2 | -17.5 (+100) | -3 | 14.5 | -17.5 ($20,000) |  |  | 66% / 60% | 1640 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); consensus_gap->away (5-3 fit · 8-10-1 fwd) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | tt_home | under | +0 | 1-0 | 30.5 (-100) | 30.5 |  | 28.5 ($2,000) | -2 |  | 0% / 0% | 6522 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_home | over | +0 | 1-0 | 17.5 (-106) | 17.5 |  | 18.5 ($2,000) | -1 |  | 0% / 0% | 4513 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_away | over | +0 | 1-0 | 26.5 (-104) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 4513 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_home | over | +0 | 1-0 | 22.5 (-128) | 22.5 |  | 23.5 ($2,000) | -1 |  | 0% / 0% | 2645 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_home | over | +0 | 1-0 | 16.5 (-111) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 2802 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_away | over | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 2802 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_home | over | +0 | 1-0 | 27.5 (-122) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 2589 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_away | under | +0 | 1-0 | 25.5 (-115) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 2589 | pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | tt_home | over | +0 | 1-0 | 13.5 (-102) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 2342 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_away | over | +0 | 1-0 | 19.5 (-115) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 2064 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-0 | 18.5 (-115) | 18.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 1443 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | tt_away | over | +0 | 1-0 | 23.5 (-130) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 2332 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | tt_away | under | +0 | 1-0 | 23.5 (-120) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 2423 | pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_home | over | +0 | 1-0 | 28.5 (-108) | 28.5 |  | 31.5 ($2,000) | -3 |  | 0% / 0% | 1640 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_away | over | +0 | 1-0 | 10.5 (-108) | 10.5 |  | 13.5 ($2,000) | -3 |  | 0% / 0% | 1640 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_home | under | +0 | 1-0 | 17.5 (-115) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 4836 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_away | over | +0 | 1-0 | 20.5 (-115) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 4836 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_home | over | +0 | 1-0 | 22.5 (-128) | 22.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 1625 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_away | over | +0 | 1-0 | 19.5 (-111) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 1625 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | moneyline | away | -2.5 | 5-1 | 205 (+205) | 205 |  | 191 ($10,000) |  |  | 4% / 5% | 2645 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->away (15-11 fit · 32-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | total | over | -12.2 | 4-1 | 43.5 (-110) | 43.5 |  | 44 ($5,000) | -0.5 |  | 33% / 54% | 4513 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | total | over | -12.2 | 3-1 | 37.5 (-112) | 37.5 |  | 37.5 ($3,000) |  |  | 34% / 58% | 2802 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |

