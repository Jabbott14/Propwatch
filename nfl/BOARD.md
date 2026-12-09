# NFL board

Generated 2026-12-09 19:38 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Atlanta Falcons @ Cleveland Browns | moneyline | away | Pinnacle | 179 -> 150 | — | 156 | 12% | 1.58 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | Pinnacle | 131 -> 124 | **+0.6** | 114 | 11% | 2.0 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Chicago Bears @ Miami Dolphins | total | under | Pinnacle | 42 -> 41.5 | — | 41.5 | 21% | 2.1 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Chicago Bears @ Miami Dolphins | moneyline | home | Pinnacle | 1040 -> 1021 | — | 1040 | 3% | 3.33 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Denver Broncos @ New York Jets | moneyline | home | Pinnacle | 167 -> 127 | **+0.6** | 122 | 6% | 3.17 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Houston Texans @ Washington Commanders | moneyline | home | Pinnacle | 138 -> 129 | — | 130 | 19% | 1.21 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Philadelphia Eagles | spread | away | Pinnacle | 3 -> 2 | — | 2.5 | 33% | 1.61 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Philadelphia Eagles | moneyline | away | Pinnacle | 149 -> 124 | — | 108 | 11% | 1.55 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | Pinnacle | 40.5 -> 38 | — | 39.5 | 20% | 1.9 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Tennessee Titans @ Detroit Lions | moneyline | away | Pinnacle | 396 -> 360 | **+2.4** | 420 | 3% | 1.67 | 5-10 fit · 7-15 fwd |
| FanDuel moved vs public | Atlanta Falcons @ Cleveland Browns | moneyline | away | FanDuel | 190 -> 156 | — | 156 | 12% | 1.58 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | FanDuel | 120 -> 114 | **+0.6** | 114 | 11% | 2.0 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Chicago Bears @ Miami Dolphins | total | under | FanDuel | 43.5 -> 41.5 | — | 41.5 | 21% | 2.1 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Chicago Bears @ Miami Dolphins | moneyline | home | FanDuel | 1200 -> 1040 | — | 1040 | 3% | 3.33 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Denver Broncos @ New York Jets | moneyline | home | FanDuel | 138 -> 122 | **+0.6** | 122 | 6% | 3.17 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Philadelphia Eagles | spread | away | FanDuel | 4 -> 2.5 | — | 2.5 | 33% | 1.61 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Philadelphia Eagles | moneyline | away | FanDuel | 142 -> 108 | — | 108 | 11% | 1.55 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home | FanDuel | 124 -> 122 | **+0.6** | 122 | 18% | 2.39 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | FanDuel | 40.5 -> 39.5 | — | 39.5 | 20% | 1.9 | 6-14 fit · 6-12 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Cleveland Browns | spread | away | FanDuel | 4 -> 3.5 | — | 3.5 | 33% | 0.67 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Cleveland Browns | total | under | FanDuel | 36.5 -> 35.5 | — | 35.5 | 20% | 0.85 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New York Jets | spread | home | FanDuel | 3.5 -> 2.5 | — | 2.5 | 18% | 0.67 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Washington Commanders | spread | home | FanDuel | 3.5 -> 2.5 | — | 2.5 | 38% | 0.79 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | spread | away | FanDuel | 4 -> 3 | — | 3 | 27% | 0.93 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | FanDuel | 148 -> 138 | — | 138 | 8% | 0.75 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Carolina Panthers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 35% | 0.83 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Carolina Panthers | moneyline | away | FanDuel | 205 -> 200 | — | 200 | 6% | 0.83 | 9-32 fit · 24-30-1 fwd |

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
| Sun 13:00 | Denver Broncos @ New York Jets | total | over **SPLIT** | +32.9 | 4-2 | 42.5 (-120) | 42.5 |  | 43 ($3,000) | -0.5 |  | 79% / 74% | 7214 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | spread | away **SPLIT** | +28.3 | 4-2 | -15.5 (-110) | -15.5 |  | -16.5 ($20,000) **retraced +1** | +1 |  | 87% / 82% | 3887 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_value->away (16-3 fit · 10-10 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | total | under **SPLIT** | +27.3 | 3-2 | 47.5 (-115) | 47.5 |  | 46.5 ($2,000) | -1 |  | 34% / 25% | 7709 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | spread | home **SPLIT** | +24.9 | 5-3 | 2.5 (-100) | 3.5 | 1 | 2 ($20,000) | +0.5 | away 62% | 38% / 30% | 3357 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm->home (1-11 fit · 5-12-1 fwd); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_value->home (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | spread | away **SPLIT** | +24.9 | 4-3 | 2.5 (-115) | 1.5 | 1 | 1 ($20,000) | +1.5 |  | 57% / 63% | 3165 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | total | under | +33.6 | 8-1 | 41.5 (-110) | 43.5 | 2 | 41.5 ($3,000) |  | over 79% | 21% / 44% | 3887 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*); pin_rlm->under (3-1 fit · 4-1 fwd) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | +33.6 | 10-1 | 39.5 (-120) | 40.5 | 1 | 38 ($3,000) | -1.5 | over 80% | 20% / 38% | 4478 | money_delta->under (4-7 fit · 8-12 fwd); follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*); pin_rlm->under (3-1 fit · 4-1 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | spread | away | +24.9 | 8-1 | 2.5 (-115) | 4 | 1.5 | 2 ($10,000) | +0.5 | home 67% | 33% / 53% | 5699 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd); pin_move->away (8-10 fit · 13-21 fwd*); pin_rlm->away (0-2 fit · 2-5 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | New York Giants @ Seattle Seahawks | spread | home **SPLIT** | +10.1 | 5-2 | -7 (-110) | -7 |  | -7.5 ($20,000) | +0.5 |  | 50% / 69% | 3165 | money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); book_lag->away (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | moneyline | away **SPLIT** | +5.2 | 5-3 | 230 (+230) | 220 | 0.7 | 209 ($10,000) **retraced +2.1** |  |  | 5% / 15% | 6391 | money_delta->away (4-5 fit · 4-6 fwd); follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | moneyline | home **SPLIT** | +3.4 | 4-3 | 130 (+130) | 120 | 2 | 129 ($10,000) |  |  | 19% / 23% | 3357 | follow_move->away (17-18 fit · 17-22 fwd*); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | moneyline | away **SPLIT** | +3.4 | 6-2 | 420 (+420) | 385 | 1.5 | 360 ($5,000) **retraced +2.4** |  |  | 3% / 5% | 6139 | follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | moneyline | away **SPLIT** | +3.4 | 4-3 | 200 (+200) | 205 | 0.4 | 209 ($10,000) |  | home 94% | 6% / 5% | 3296 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | moneyline | away **SPLIT** | +3.4 | 8-3 | 108 (+108) | 142 | 6.9 | 124 ($5,000) |  | home 89% | 11% / 17% | 5699 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->home (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | moneyline | away **SPLIT** | +3.4 | 8-2 | 156 (+156) | 190 | 4.7 | 150 ($10,000) |  | home 88% | 12% / 19% | 5316 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | spread | away **SPLIT** | +3.4 | 5-3 | 3 (-110) | 4 | 1 | 3 ($20,000) |  | home 73% | 27% / 25% | 3246 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away **SPLIT** | +3.4 | 5-3 | 138 (+138) | 148 | 1.6 | 141 ($10,000) |  | home 92% | 8% / 6% | 3246 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | moneyline | away **SPLIT** | +3.4 | 3-2 | 265 (+265) | 265 |  | 281 ($10,000) |  |  | 8% / 12% | 3165 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | total | over **SPLIT** | +3.3 | 2-2 | 46.5 (-104) | 46.5 |  | 45.5 ($5,000) | +1 |  | 70% / 72% | 3296 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | total | over **SPLIT** | +2.3 | 2-2 | 44.5 (-105) | 44.5 |  | 44 ($5,000) | +0.5 |  | 70% / 67% | 3246 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | total | over **SPLIT** | +0.3 | 4-2 | 42.5 (-105) | 41.5 | 1 | 41 ($3,000) | +1.5 |  | 78% / 82% | 5699 | follow_move->over (10-9 fit · 25-7 fwd*); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | moneyline | home | +5.2 | 10-1 | 122 (+122) | 138 | 3 | 127 ($10,000) |  | away 94% | 6% / 19% | 7214 | money_delta->home (4-5 fit · 4-6 fwd); follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | moneyline | home | +5.2 | 9-1 | 1040 (+1040) | 1200 | 1.1 | 1021 ($10,000) |  | away 97% | 3% / 10% | 3887 | money_delta->home (4-5 fit · 4-6 fwd); follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | moneyline | home | +5.2 | 10-1 | 114 (+114) | 120 | 1.3 | 124 ($10,000) |  | away 89% | 11% / 22% | 4942 | money_delta->home (4-5 fit · 4-6 fwd); follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | total | over | +3.3 | 3-0 | 39.5 (-105) | 39.5 |  | 39.5 ($5,000) |  |  | 78% / 79% | 10319 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | total | over | +3.3 | 3-0 | 40.5 (-108) | 40.5 |  | 40.5 ($5,000) |  |  | 83% / 91% | 3165 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_away | over | +2.3 | 1-0 | 20.5 (-102) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 5699 | follow_move->over (9-7 fit · 17-9 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | tt_away | under | +2.3 | 1-0 | 28.5 (-115) | 30.5 | 2 | 28.5 ($2,000) |  |  | 0% / 0% | 3887 | follow_move->under (9-7 fit · 17-9 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | total | over | +2.3 | 2-1 | 49.5 (-110) | 49.5 |  | 49.5 ($3,000) |  |  | 69% / 67% | 4942 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_away | under | +2 | 1-1 | 22.5 (-106) | 23.5 | 1 | 23.5 ($1,000) | +1 |  | 0% / 0% | 7214 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | tt_away | under | +2 | 1-1 | 21.5 (-113) | 22.5 | 1 | 22.5 ($1,000) | +1 |  | 0% / 0% | 6139 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | tt_away | under | +2 | 1-1 | 19.5 (+102) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 3296 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | tt_away | over | +2 | 1-1 | 16.5 (-104) | 15.5 | 1 | 15.5 ($2,000) | +1 |  | 0% / 0% | 5316 | follow_move->over (9-7 fit · 17-9 fwd); pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | tt_away | under | +0.3 | 1-0 | 24.5 (-120) | 24.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 7709 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | tt_away | under | +0.3 | 1-0 | 20.5 (-115) | 20.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 3246 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | tt_away | over | +0.3 | 1-0 | 20.5 (+102) | 20.5 |  | 21.5 ($1,000) | -1 |  | 0% / 0% | 6391 | pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_away | over | +0.3 | 1-0 | 25.5 (-115) | 25.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 4942 | pin_value->over (14-12 fit · 8-19 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:15 | Minnesota Vikings @ New England Patriots | spread | home **SPLIT** | +0 | 4-2 | 4.5 (-105) | 6 | 1.5 | 4.5 ($30,000) |  |  | 42% / 34% | 10319 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | spread | home **SPLIT** | +0 | 4-3 | 2.5 (-105) | 3.5 | 1 | 2.5 ($20,000) |  | away 82% | 18% / 12% | 7214 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm->home (1-11 fit · 5-12-1 fwd); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | spread | away **SPLIT** | +0 | 3-3 | 5.5 (-110) | 6.5 | 1 | 5.5 ($20,000) |  | home 65% | 35% / 29% | 3296 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | spread | away **SPLIT** | +0 | 5-2 | 3.5 (-115) | 4 | 0.5 | 3.5 ($20,000) |  | home 67% | 33% / 22% | 5316 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->away (8-10 fit · 13-21 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | +0 | 3-3 | 6.5 (-108) | 7 | 0.5 | 6.5 ($20,000) |  |  | 41% / 16% | 4478 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->away (16-21 fit · 16-21-1 fwd*); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | moneyline | home **SPLIT** | -3.4 | 4-2 | -134 (-134) | -130 | 0.7 | -135 ($10,000) |  |  | 63% / 54% | 3165 | follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | home **SPLIT** | -3.4 | 3-2 | -310 (-310) | -290 | 1.3 | -294 ($10,000) |  |  | 89% / 86% | 4478 | follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home **SPLIT** | -7.6 | 5-4 | 122 (+122) | 124 | 0.4 | 132 ($10,000) |  | away 82% | 18% / 43% | 7709 | follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | total | over **SPLIT** | -24.3 | 4-3 | 35.5 (-115) | 36.5 | 1 | 36.5 ($5,000) | -1 | over 80% | 80% / 83% | 5316 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | spread | away **SPLIT** | -24.9 | 4-2 | 9.5 (-110) | 9.5 |  | 10 ($10,000) **retraced +1.5** | -0.5 |  | 23% / 42% | 6139 | money_delta->away (3-14 fit · 6-7 fwd); pre_move->away (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_value->home (16-3 fit · 10-10 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | spread | home **SPLIT** | -28.3 | 5-2 | -6.5 (-100) | -4 | 2.5 | -6 ($20,000) | -0.5 |  | 59% / 61% | 6391 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_value->away (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_home | over | +0 | 1-1 | 20.5 (-104) | 19.5 | 1 | 18.5 ($1,000) | +2 |  | 0% / 0% | 7214 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | tt_home | under | +0 | 1-0 | 21.5 (-120) | 21.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 3357 | pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_home | under | +0 | 1-1 | 21.5 (-118) | 22.5 | 1 | 23.5 ($2,000) | +2 |  | 0% / 0% | 5699 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | tt_home | under | +0 | 1-1 | 19.5 (-111) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 5316 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | spread | away | +0 | 5-0 | -2.5 (-115) | -1.5 | 1 | -2.5 ($20,000) |  |  | 64% / 78% | 7709 | follow_move->away (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | tt_home | under | +0 | 1-1 | 22.5 (-104) | 23.5 | 1 | 23.5 ($1,000) | +1 |  | 0% / 0% | 7709 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | spread | away | +0 | 3-0 | -2.5 (-105) | -2.5 |  | -2.5 ($20,000) |  |  | 70% / 81% | 4942 | money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_home | over | +0 | 1-1 | 24.5 (+102) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 4942 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 22.5 (+102) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 4478 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | total | under | -2.3 | 3-1 | 45.5 (-116) | 45.5 |  | 45 ($2,000) | -0.5 |  | 27% / 36% | 3357 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | total | under | -2.3 | 3-1 | 43.5 (-112) | 43.5 |  | 43.5 ($3,000) |  |  | 30% / 34% | 3165 | money_delta->under (4-7 fit · 8-12 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | moneyline | away | -3.4 | 4-1 | -245 (-245) | -240 | 0.2 | -248 ($10,000) |  |  | 86% / 88% | 10319 | follow_move->away (17-18 fit · 17-22 fwd*); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | total | over | -24.3 | 3-1 | 54.5 (-105) | 55.5 | 1 | 54.5 ($3,000) |  |  | 55% / 59% | 6139 | follow_move->under (10-9 fit · 25-7 fwd*); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | total | over | -27.3 | 3-1 | 46.5 (-112) | 46.5 |  | 46.5 ($5,000) |  |  | 73% / 78% | 6391 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*) |

