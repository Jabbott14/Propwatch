# NFL board

Generated 2026-12-31 10:31 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | spread | home | Pinnacle | 3.5 -> 2.5 | — | 3 | 26% | 1.23 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | moneyline | home | Pinnacle | 157 -> 125 | — | 126 | 12% | 1.92 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Detroit Lions @ Chicago Bears | spread | home | Pinnacle | -4.5 -> -5.5 | — | -5.5 | 19% | 1.26 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Houston Texans @ Green Bay Packers | spread | away | Pinnacle | 4.5 -> 3.5 | — | 3.5 | 29% | 1.38 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Houston Texans @ Green Bay Packers | moneyline | away | Pinnacle | 191 -> 164 | **+0.6** | 164 | 6% | 1.33 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Kansas City Chiefs @ Los Angeles Chargers | spread | home | Pinnacle | 8.5 -> 7.5 | **+1** | 7.5 | 18% | 1.39 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | Pinnacle | 1027 -> 987 | — | 1100 | 2% | 8.0 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | Pinnacle | 266 -> 256 | **+1.3** | 250 | 7% | 1.71 | 5-10 fit · 21-29 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | spread | home | FanDuel | 4.5 -> 3 | — | 3 | 26% | 1.23 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | moneyline | home | FanDuel | 140 -> 126 | — | 126 | 12% | 1.92 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Detroit Lions @ Chicago Bears | spread | home | FanDuel | -3.5 -> -5.5 | — | -5.5 | 19% | 1.26 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Houston Texans @ Green Bay Packers | moneyline | away | FanDuel | 166 -> 164 | **+0.6** | 164 | 6% | 1.33 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Los Angeles Chargers | spread | home | FanDuel | 8.5 -> 7.5 | **+1** | 7.5 | 18% | 1.39 | 6-14 fit · 18-26 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ Miami Dolphins | spread | home | FanDuel | 17.5 -> 16.5 | — | 16.5 | 27% | 0.81 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Minnesota Vikings @ New York Jets | moneyline | home | FanDuel | 180 -> 168 | **+1.2** | 168 | 14% | 0.93 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | spread | home | FanDuel | 3 -> 2.5 | — | 2.5 | 35% | 1.14 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | moneyline | home | FanDuel | 138 -> 116 | — | 116 | 19% | 0.84 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New York Giants @ Dallas Cowboys | moneyline | away | FanDuel | 138 -> 130 | — | 130 | 34% | 1.0 | 9-32 fit · 44-53-2 fwd |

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
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | total | under **SPLIT** | +32.4 | 3-3 | 43.5 (-108) | 45.5 | 2 | 44 ($5,000) | +0.5 |  | 49% / 41% | 7901 | follow_move->under (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | total | under **SPLIT** | +28 | 3-2 | 50.5 (-115) | 50.5 |  | 49.5 ($3,000) | -1 |  | 41% / 48% | 8618 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | total | under | +50.4 | 5-0 | 41.5 (-110) | 42.5 | 1 | 41.5 ($3,000) |  |  | 47% / 51% | 4124 | follow_move->under (10-9 fit · 42-22 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | total | over | +46 | 5-1 | 40.5 (-120) | 39.5 | 1 | 41 ($3,000) | -0.5 |  | 55% / 68% | 6871 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->over (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | total | over | +24.8 | 3-1 | 53.5 (-110) | 52.5 | 1 | 53.5 ($3,000) |  |  | 50% / 63% | 6295 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | total | over | +13.2 | 5-0 | 46.5 (-112) | 46.5 |  | 46.5 ($3,000) |  |  | 43% / 59% | 4760 | money_delta->over (4-7 fit · 19-16 fwd*); pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | total | under | +11.2 | 3-1 | 38.5 (-115) | 38.5 |  | 38.5 ($3,000) |  |  | 27% / 38% | 5432 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Detroit Lions @ Chicago Bears | moneyline | away **SPLIT** | +4.3 | 4-2 | 210 (+210) | 184 | 3.1 | 211 ($20,000) |  |  | 24% / 51% | 8618 | money_delta->away (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | moneyline | away **SPLIT** | +3.7 | 3-2 | 250 (+250) | 245 | 0.6 | 256 ($20,000) **retraced +1.3** |  |  | 7% / 12% | 7901 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | moneyline | away **SPLIT** | +3.7 | 6-2 | 1100 (+1100) | 1100 |  | 987 ($10,000) |  |  | 2% / 16% | 4412 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); book_lag->away (1-1 fit · 0-0 fwd); pin_value->away (2-7 fit · 7-19 fwd); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | total | over **SPLIT** | +3.6 | 3-3 | 38.5 (-105) | 37.5 | 1 | 37.5 ($3,000) | +1 |  | 59% / 63% | 6073 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | spread | home **SPLIT** | +3.4 | 9-2 | 3 (-120) | 4.5 | 1.5 | 2.5 ($20,000) | +0.5 | away 74% | 26% / 32% | 9577 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); consensus_gap->home (5-3 fit · 8-10-1 fwd); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | spread | away **SPLIT** | +2.6 | 3-2 | 6.5 (-110) | 7.5 | 1 | 7 ($30,000) | -0.5 |  | 46% / 54% | 7901 | follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | spread | away **SPLIT** | +2.6 | 3-2 | -4.5 (+100) | -4.5 |  | -4.5 ($20,000) |  |  | 51% / 59% | 6073 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | spread | away **SPLIT** | +2.6 | 3-2 | 2.5 (+104) | 3 | 0.5 | 3 ($10,000) | -0.5 |  | 60% / 62% | 6295 | follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | spread | home **SPLIT** | +2.6 | 4-4 | 2.5 (-110) | 3 | 0.5 | 3 ($20,000) | -0.5 | away 65% | 35% / 40% | 3009 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | moneyline | home **SPLIT** | +2.5 | 3-3 | -750 (-750) | -460 | 6.1 | -550 ($30,000) |  |  | 95% / 91% | 23345 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | moneyline | away **SPLIT** | +2.5 | 3-2 | -2000 (-2000) | -1800 | 0.5 | -1723 ($5,000) |  |  | 97% / 89% | 5225 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | total | under | +9.2 | 3-1 | 38.5 (-105) | 38.5 |  | 38.5 ($3,000) |  |  | 60% / 66% | 9577 | money_delta->over (4-7 fit · 19-16 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | total | over | +8.8 | 4-1 | 44.5 (-115) | 44.5 |  | 45 ($3,000) | -0.5 |  | 49% / 62% | 3009 | money_delta->over (4-7 fit · 19-16 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | total | over | +6.8 | 2-1 | 40.5 (-110) | 40.5 |  | 40.5 ($3,000) |  |  | 51% / 71% | 3655 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | moneyline | home | +5.5 | 10-1 | 126 (+126) | 140 | 2.6 | 125 ($10,000) |  | away 88% | 12% / 23% | 9577 | money_delta->home (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_ratio->home (3-7 fit · 5-14 fwd); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*); pin_rlm->home (2-7 fit · 8-18 fwd) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | spread | home | +2.6 | 5-1 | -10.5 (-115) | -8.5 | 2 | -11.5 ($50,000) | +1 |  | 65% / 71% | 23345 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | spread | home | +2.6 | 5-0 | -5.5 (-120) | -4.5 | 1 | -6 ($20,000) **retraced +1.5** | +0.5 |  | 74% / 81% | 6871 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | spread | away | +2.6 | 3-1 | -3.5 (-115) | -3.5 |  | -3.5 ($20,000) |  |  | 61% / 69% | 3655 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | spread | away | +2.6 | 2-1 | -3.5 (-105) | -3.5 |  | -3.5 ($20,000) |  |  | 44% / 52% | 6401 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | spread | away | +2.6 | 2-1 | -5.5 (-112) | -5.5 |  | -5.5 ($20,000) |  |  | 78% / 82% | 4760 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | moneyline | home | +2.5 | 3-1 | -295 (-295) | -250 | 3.3 | -259 ($10,000) **retraced +3.2** |  |  | 96% / 96% | 6871 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | away | +2.5 | 3-0 | -205 (-205) | -205 |  | -197 ($10,000) |  |  | 90% / 92% | 3655 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | moneyline | away | +2.5 | 5-0 | -190 (-190) | -174 | 2.2 | -195 ($10,000) |  |  | 85% / 88% | 6401 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | moneyline | away | +2.5 | 3-0 | -275 (-275) | -275 |  | -263 ($10,000) |  |  | 94% / 97% | 4760 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_away | under | +2.2 | 1-1 | 18.5 (-115) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 7901 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_away | over | +2.2 | 1-1 | 17.5 (+102) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 6871 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_away | under | +2.2 | 1-1 | 20.5 (-108) | 21.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 6073 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | tt_away | over | +2.2 | 1-0 | 24.5 (-106) | 23.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 6401 | follow_move->over (9-7 fit · 29-24 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | tt_away | under | +2.2 | 1-0 | 22.5 (-115) | 23.5 | 1 | 22.5 ($2,000) |  |  | 0% / 0% | 8618 | follow_move->under (9-7 fit · 29-24 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_away | over | +2.2 | 2-0 | 12.5 (-106) | 10.5 | 2 | 13.5 ($2,000) | -1 |  | 0% / 0% | 4412 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | moneyline | away | +0.7 | 4-1 | -138 (-138) | -126 | 2.2 | -134 ($10,000) |  |  | 74% / 84% | 5432 | money_delta->home (4-5 fit · 11-18 fwd); follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Minnesota Vikings @ New York Jets | moneyline | home **SPLIT** | -0.7 | 5-3 | 168 (+168) | 180 | 1.6 | 180 ($10,000) **retraced +1.2** |  | away 86% | 14% / 13% | 6073 | money_delta->home (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | moneyline | away **SPLIT** | -2.5 | 4-2 | 130 (+130) | 138 | 1.5 | 130 ($5,000) |  | home 66% | 34% / 34% | 6295 | follow_move->away (17-18 fit · 44-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | moneyline | home **SPLIT** | -2.5 | 5-2 | 116 (+116) | 138 | 4.3 | 121 ($10,000) |  | away 81% | 19% / 16% | 3009 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | spread | home **SPLIT** | -2.6 | 4-4 | 16.5 (-105) | 17.5 | 1 | 17 ($10,000) | -0.5 | away 73% | 27% / 22% | 5225 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | spread | home **SPLIT** | -2.6 | 4-3 | 2.5 (-110) | 1.5 | 1 | 1 ($20,000) | +1.5 |  | 49% / 42% | 5432 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | moneyline | away **SPLIT** | -3.7 | 3-2 | -420 (-420) | -375 | 1.7 | -378 ($10,000) **retraced +2.3** |  |  | 97% / 98% | 9945 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | spread | home **SPLIT** | -6 | 2-2 | -17.5 (+100) | -3 | 14.5 | -17.5 ($20,000) |  |  | 64% / 58% | 4412 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); consensus_gap->away (5-3 fit · 8-10-1 fwd) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | total | over **SPLIT** | -14.4 | 3-2 | 43.5 (-115) | 43.5 |  | 44 ($5,000) | -0.5 |  | 51% / 66% | 9945 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | total | over **SPLIT** | -14.4 | 3-3 | 40.5 (-120) | 39.5 | 1 | 41 ($3,000) | -0.5 |  | 65% / 62% | 4412 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | total | under **SPLIT** | -28 | 2-2 | 51.5 (-105) | 51.5 |  | 51.5 ($10,000) |  |  | 61% / 58% | 23345 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->over (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | total | over **SPLIT** | -28 | 3-2 | 43.5 (-120) | 43.5 |  | 44 ($3,000) | -0.5 |  | 65% / 59% | 5225 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | tt_home | over | +0 | 1-1 | 32.5 (-111) | 30.5 | 2 | 28.5 ($2,000) | +4 |  | 0% / 0% | 23345 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 25.5 (-111) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 7901 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | spread | home | +0 | 9-1 | 7.5 (-115) | 8.5 | 1 | 7.5 ($20,000) **retraced +1** |  | away 82% | 18% / 25% | 9945 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_home | over | +0 | 1-0 | 17.5 (-104) | 17.5 |  | 18.5 ($2,000) | -1 |  | 0% / 0% | 9945 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_away | over | +0 | 1-0 | 26.5 (-115) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 9945 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_home | over | +0 | 1-0 | 23.5 (-118) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 6871 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_home | over | +0 | 1-0 | 16.5 (-120) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 6073 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_home | over | +0 | 1-0 | 27.5 (-122) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 6295 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_away | under | +0 | 1-0 | 25.5 (-111) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 6295 | pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | tt_home | over | +0 | 1-0 | 13.5 (-104) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 5225 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_home | under | +0 | 1-1 | 17.5 (-113) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 5432 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_away | over | +0 | 1-0 | 19.5 (-128) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 5432 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-0 | 18.5 (-115) | 18.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 3655 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | spread | home | +0 | 9-1 | -5.5 (-114) | -3.5 | 2 | -5.5 ($30,000) |  | away 81% | 19% / 24% | 8618 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_home | over | +0 | 2-0 | 29.5 (-111) | 28.5 | 1 | 31.5 ($2,000) | -2 |  | 0% / 0% | 4412 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_home | over | +0 | 1-1 | 18.5 (-113) | 17.5 | 1 | 16.5 ($2,000) | +2 |  | 0% / 0% | 9577 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_away | over | +0 | 1-0 | 20.5 (-104) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 9577 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | spread | away | +0 | 5-1 | 3.5 (-110) | 3.5 |  | 3.5 ($20,000) |  |  | 29% / 40% | 4124 | pre_move->away (1-3 fit · 3-0 fwd); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*); pin_rlm->away (0-2 fit · 4-8 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_home | over | +0 | 2-0 | 23.5 (-100) | 22.5 | 1 | 24.5 ($2,000) | -1 |  | 0% / 0% | 4124 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_away | over | +0 | 1-0 | 19.5 (-111) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 4124 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | moneyline | away | -2.5 | 8-1 | 164 (+164) | 166 | 0.2 | 164 ($10,000) |  | home 94% | 6% / 8% | 4124 | follow_move->away (17-18 fit · 44-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_ratio->away (3-7 fit · 5-14 fwd); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | total | over | -6.8 | 2-1 | 45.5 (-108) | 45.5 |  | 45.5 ($3,000) |  |  | 72% / 68% | 6401 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |

