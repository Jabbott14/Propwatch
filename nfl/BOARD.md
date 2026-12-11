# NFL board

Generated 2026-12-11 17:09 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Atlanta Falcons @ Cleveland Browns | moneyline | away | Pinnacle | 179 -> 145 | — | 160 | 10% | 2.1 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | Pinnacle | 131 -> 125 | **+0.8** | 122 | 12% | 1.5 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Chicago Bears @ Miami Dolphins | total | under | Pinnacle | 42 -> 41 | — | 40.5 | 19% | 1.58 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Chicago Bears @ Miami Dolphins | moneyline | home | Pinnacle | 1040 -> 983 | — | 980 | 3% | 4.0 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Denver Broncos @ New York Jets | moneyline | home | Pinnacle | 167 -> 136 | **+2.3** | 128 | 6% | 1.5 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Los Angeles Chargers @ Las Vegas Raiders | spread | away | Pinnacle | 3.5 -> 3 | **+0.5** | 2.5 | 22% | 2.0 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | Pinnacle | 167 -> 146 | **+3.9** | 130 | 8% | 2.25 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | New York Giants @ Seattle Seahawks | total | under | Pinnacle | 40.5 -> 39.5 | — | 40.5 | 22% | 1.23 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | Pinnacle | 40.5 -> 38 | — | 39.5 | 23% | 1.43 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Tennessee Titans @ Detroit Lions | moneyline | away | Pinnacle | 396 -> 375 | **+3.1** | 420 | 2% | 2.5 | 5-10 fit · 7-16 fwd |
| FanDuel moved vs public | Atlanta Falcons @ Cleveland Browns | moneyline | away | FanDuel | 190 -> 160 | — | 160 | 10% | 2.1 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Chicago Bears @ Miami Dolphins | total | under | FanDuel | 43.5 -> 40.5 | — | 40.5 | 19% | 1.58 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Chicago Bears @ Miami Dolphins | moneyline | home | FanDuel | 1200 -> 980 | — | 980 | 3% | 4.0 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Denver Broncos @ New York Jets | moneyline | home | FanDuel | 138 -> 128 | **+2.3** | 128 | 6% | 1.5 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Philadelphia Eagles | spread | away | FanDuel | 4 -> 2.5 | **+1** | 2.5 | 32% | 1.47 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home | FanDuel | 124 -> 122 | **+1.5** | 122 | 17% | 1.65 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Las Vegas Raiders | spread | away | FanDuel | 4 -> 2.5 | **+0.5** | 2.5 | 22% | 2.0 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | FanDuel | 148 -> 130 | **+3.9** | 130 | 8% | 2.25 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | FanDuel | 40.5 -> 39.5 | — | 39.5 | 23% | 1.43 | 6-14 fit · 6-12 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Cleveland Browns | spread | away | FanDuel | 4 -> 3.5 | — | 3.5 | 27% | 0.74 | 9-32 fit · 25-30-1 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Cleveland Browns | total | under | FanDuel | 36.5 -> 35.5 | — | 35.5 | 23% | 1.13 | 9-32 fit · 25-30-1 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New York Jets | spread | home | FanDuel | 3.5 -> 2.5 | — | 2.5 | 18% | 0.83 | 9-32 fit · 25-30-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Philadelphia Eagles | moneyline | away | FanDuel | 142 -> 116 | **+3.3** | 116 | 11% | 0.64 | 9-32 fit · 25-30-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Carolina Panthers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 32% | 0.81 | 9-32 fit · 25-30-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Carolina Panthers | total | under | FanDuel | 46.5 -> 45.5 | — | 45.5 | 37% | 0.97 | 9-32 fit · 25-30-1 fwd |
| line moved off the public (no ratio test) | Tampa Bay Buccaneers @ Baltimore Ravens | spread | home | FanDuel | -1.5 -> -2.5 | — | -2.5 | 39% | 0.95 | 9-32 fit · 25-30-1 fwd |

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
| Sun 13:00 | Chicago Bears @ Miami Dolphins | total | under **SPLIT** | +35.1 | 7-3 | 40.5 (-105) | 43.5 | 3 | 41 ($3,000) | +0.5 | over 81% | 19% / 30% | 8486 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*); pin_rlm->under (3-1 fit · 4-1 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | total | over **SPLIT** | +31.9 | 3-2 | 47.5 (-105) | 47.5 |  | 48.5 ($2,000) | -1 |  | 67% / 67% | 16064 | money_delta->under (4-7 fit · 9-12 fwd); money_level->over (23-19 fit · 23-20 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | total | under **SPLIT** | +28.3 | 6-2 | 35.5 (-105) | 36.5 | 1 | 36.5 ($5,000) | +1 | over 77% | 23% / 26% | 12121 | money_delta->under (4-7 fit · 9-12 fwd); follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | total | under **SPLIT** | +28.3 | 4-2 | 43.5 (-110) | 44.5 | 1 | 44 ($5,000) | +0.5 |  | 41% / 48% | 8981 | money_delta->under (4-7 fit · 9-12 fwd); follow_move->under (10-9 fit · 25-7 fwd*); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | spread | home **SPLIT** | +28.3 | 6-2 | -7.5 (-100) | -7 | 0.5 | -8 ($20,000) | +0.5 |  | 51% / 55% | 8820 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->home (16-21 fit · 17-21-1 fwd*); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*); consensus_gap->home (5-3 fit · 4-6-1 fwd); pin_value->home (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 14-21 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | total | under **SPLIT** | +24.3 | 5-2 | 45.5 (-108) | 46.5 | 1 | 45.5 ($5,000) |  | over 63% | 37% / 36% | 8224 | money_delta->under (4-7 fit · 9-12 fwd); follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->over (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | total | under | +61.5 | 6-0 | 54.5 (-115) | 55.5 | 1 | 53 ($3,000) | -1.5 |  | 54% / 70% | 13293 | follow_move->under (10-9 fit · 25-7 fwd*); money_level->under (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | total | under | +35.1 | 7-1 | 40.5 (-112) | 40.5 |  | 39.5 ($5,000) | -1 |  | 22% / 27% | 8820 | money_delta->under (4-7 fit · 9-12 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*); pin_rlm->under (3-1 fit · 4-1 fwd) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | +35.1 | 9-1 | 39.5 (-120) | 40.5 | 1 | 38 ($3,000) | -1.5 | over 77% | 23% / 33% | 8815 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*); pin_rlm->under (3-1 fit · 4-1 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | total | over | +29.9 | 4-1 | 49.5 (-110) | 49.5 |  | 50.5 ($3,000) | -1 |  | 66% / 65% | 11834 | money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | spread | away | +24.9 | 3-1 | -15.5 (-110) | -15.5 |  | -16.5 ($20,000) **retraced +1** | +1 |  | 89% / 87% | 8486 | money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | moneyline | away **SPLIT** | +8.4 | 5-2 | 114 (+114) | 110 | 0.7 | 124 ($10,000) |  |  | 41% / 61% | 8062 | money_delta->away (4-5 fit · 4-7 fwd); follow_move->home (17-18 fit · 18-22 fwd*); money_level->away (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | moneyline | away **SPLIT** | +3 | 5-3 | 230 (+230) | 220 | 0.7 | 206 ($10,000) **retraced +2.5** |  |  | 5% / 10% | 12874 | money_delta->away (4-5 fit · 4-7 fwd); follow_move->home (17-18 fit · 18-22 fwd*); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | moneyline | away **SPLIT** | +1.2 | 5-2 | 420 (+420) | 385 | 1.5 | 375 ($10,000) **retraced +3.1** |  |  | 2% / 5% | 13293 | follow_move->home (17-18 fit · 18-22 fwd*); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_rlm->away (2-7 fit · 1-10 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | moneyline | away **SPLIT** | +1.2 | 5-4 | 116 (+116) | 142 | 5.1 | 137 ($10,000) **retraced +3.3** |  | home 89% | 11% / 7% | 12859 | follow_move->away (17-18 fit · 18-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_value->home (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home **SPLIT** | +1.2 | 6-2 | 122 (+122) | 124 | 0.4 | 127 ($10,000) **retraced +1.5** |  | away 83% | 17% / 28% | 16064 | follow_move->home (17-18 fit · 18-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->home (13-30 fit · 15-28 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | moneyline | home **SPLIT** | +1.2 | 4-3 | 122 (+122) | 120 | 0.4 | 125 ($10,000) |  |  | 12% / 18% | 11834 | follow_move->away (17-18 fit · 18-22 fwd*); money_level->away (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->home (13-30 fit · 15-28 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-10 fwd) |
| Sun 13:00 | Houston Texans @ Washington Commanders | total | under **SPLIT** | +0.7 | 3-2 | 45.5 (-116) | 45.5 |  | 45 ($2,000) | -0.5 |  | 33% / 40% | 7785 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | total | over **SPLIT** | +0.3 | 4-2 | 42.5 (-105) | 41.5 | 1 | 42 ($5,000) **retraced +1** | +0.5 |  | 76% / 82% | 12859 | follow_move->over (10-9 fit · 25-7 fwd*); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->over (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | moneyline | home | +3 | 10-1 | 128 (+128) | 138 | 1.8 | 136 ($10,000) **retraced +2.3** |  | away 94% | 6% / 9% | 14444 | money_delta->home (4-5 fit · 4-7 fwd); follow_move->home (17-18 fit · 18-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->home (13-30 fit · 15-28 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-10 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | moneyline | home | +3 | 9-1 | 980 (+980) | 1200 | 1.6 | 983 ($10,000) |  | away 97% | 3% / 12% | 8486 | money_delta->home (4-5 fit · 4-7 fwd); follow_move->home (17-18 fit · 18-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->home (13-30 fit · 15-28 fwd*); pin_rlm->home (2-7 fit · 1-10 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | +3 | 10-1 | 130 (+130) | 148 | 3.1 | 146 ($10,000) **retraced +3.9** |  | home 92% | 8% / 18% | 8981 | money_delta->away (4-5 fit · 4-7 fwd); follow_move->away (17-18 fit · 18-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-10 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_away | over | +2.3 | 1-0 | 20.5 (-100) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 12859 | follow_move->over (9-7 fit · 17-9 fwd) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_away | under | +2 | 1-1 | 22.5 (-104) | 23.5 | 1 | 23.5 ($1,000) | +1 |  | 0% / 0% | 14444 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | tt_away | under | +2 | 1-1 | 21.5 (-113) | 22.5 | 1 | 22.5 ($1,000) | +1 |  | 0% / 0% | 13293 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | tt_away | under | +2 | 1-1 | 19.5 (+102) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 8224 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | tt_away | under | +2 | 1-1 | 27.5 (-106) | 30.5 | 3 | 28.5 ($2,000) | +1 |  | 0% / 0% | 8486 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | tt_away | over | +2 | 1-1 | 16.5 (-108) | 15.5 | 1 | 15.5 ($2,000) | +1 |  | 0% / 0% | 12121 | follow_move->over (9-7 fit · 17-9 fwd); pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | total | over | +1.3 | 1-1 | 43.5 (-108) | 43.5 |  | 43.5 ($3,000) |  |  | 68% / 68% | 8062 | money_level->over (23-19 fit · 23-20 fwd*); money_moving->under (15-18 fit · 21-20 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | moneyline | away | +1.2 | 10-1 | 160 (+160) | 190 | 4.2 | 145 ($10,000) |  | home 90% | 10% / 21% | 12121 | follow_move->away (17-18 fit · 18-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-10 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | tt_away | under | +0.3 | 1-0 | 24.5 (-122) | 24.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 16064 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | tt_away | under | +0.3 | 1-0 | 20.5 (-115) | 20.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 8981 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | tt_away | over | +0.3 | 1-0 | 20.5 (+102) | 20.5 |  | 21.5 ($1,000) | -1 |  | 0% / 0% | 12874 | pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_away | over | +0.3 | 1-0 | 25.5 (-120) | 25.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 11834 | pin_value->over (14-12 fit · 8-19 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Denver Broncos @ New York Jets | spread | home **SPLIT** | +0 | 5-2 | 2.5 (-100) | 3.5 | 1 | 2.5 ($20,000) |  | away 82% | 18% / 15% | 14444 | follow_move->home (16-21 fit · 17-21-1 fwd*); rlm->home (1-11 fit · 6-12-1 fwd); rlm_quiet->home (1-9 fit · 6-11-1 fwd); money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*); pin_move->home (8-10 fit · 14-21 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | spread | away **SPLIT** | +0 | 3-3 | 5.5 (-110) | 6.5 | 1 | 5.5 ($20,000) |  | home 68% | 32% / 26% | 8224 | follow_move->away (16-21 fit · 17-21-1 fwd*); rlm->away (1-11 fit · 6-12-1 fwd); rlm_quiet->away (1-9 fit · 6-11-1 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | spread | away **SPLIT** | +0 | 5-2 | 3.5 (-120) | 4 | 0.5 | 3.5 ($20,000) |  | home 73% | 27% / 20% | 12121 | follow_move->away (16-21 fit · 17-21-1 fwd*); rlm->away (1-11 fit · 6-12-1 fwd); rlm_quiet->away (1-9 fit · 6-11-1 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*); pin_move->away (8-10 fit · 14-21 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | spread | home **SPLIT** | +0 | 2-2 | 2.5 (-106) | 2.5 |  | 2.5 ($20,000) |  |  | 37% / 31% | 11834 | money_delta->home (3-14 fit · 6-7 fwd); money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | +0 | 4-2 | 6.5 (-108) | 7 | 0.5 | 6.5 ($20,000) |  |  | 43% / 28% | 8815 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->away (16-21 fit · 17-21-1 fwd*); rlm_quiet->away (1-9 fit · 6-11-1 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | moneyline | away **SPLIT** | -1.2 | 3-3 | -164 (-164) | -142 | 3.4 | -164 ($10,000) |  |  | 82% / 73% | 7785 | follow_move->away (17-18 fit · 18-22 fwd*); money_level->away (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->home (13-30 fit · 15-28 fwd*); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | moneyline | home **SPLIT** | -1.2 | 4-2 | -355 (-355) | -330 | 1.3 | -418 ($10,000) |  |  | 93% / 87% | 8820 | follow_move->home (17-18 fit · 18-22 fwd*); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | home **SPLIT** | -1.2 | 3-2 | -310 (-310) | -290 | 1.3 | -289 ($10,000) |  |  | 89% / 84% | 8815 | follow_move->home (17-18 fit · 18-22 fwd*); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | spread | home **SPLIT** | -3.4 | 4-2 | 3 (-110) | 3.5 | 0.5 | 3 ($20,000) **retraced +1** |  |  | 42% / 43% | 7785 | follow_move->home (16-21 fit · 17-21-1 fwd*); rlm_quiet->home (1-9 fit · 6-11-1 fwd); money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*); consensus_gap->away (5-3 fit · 4-6-1 fwd) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | spread | home **SPLIT** | -24.9 | 4-4 | -2.5 (-105) | -1.5 | 1 | -1 ($20,000) | -1.5 | away 61% | 39% / 37% | 8062 | follow_move->home (16-21 fit · 17-21-1 fwd*); rlm->home (1-11 fit · 6-12-1 fwd); rlm_quiet->home (1-9 fit · 6-11-1 fwd); money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd); pin_move->away (8-10 fit · 14-21 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | spread | away **SPLIT** | -24.9 | 4-3 | 9.5 (-110) | 9.5 |  | 10.5 ($20,000) | -1 |  | 26% / 35% | 13293 | money_delta->away (3-14 fit · 6-7 fwd); pre_move->away (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*); pin_value->home (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 14-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | spread | away **SPLIT** | -24.9 | 4-3 | 2.5 (-110) | 4 | 1.5 | 3 ($20,000) **retraced +1** | -0.5 | home 68% | 32% / 47% | 12859 | follow_move->away (16-21 fit · 17-21-1 fwd*); rlm->away (1-11 fit · 6-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*); pin_value->home (16-3 fit · 10-10 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | spread | away **SPLIT** | -28.3 | 9-3 | 2.5 (-100) | 4 | 1.5 | 3 ($20,000) | -0.5 | home 78% | 22% / 44% | 8981 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->away (16-21 fit · 17-21-1 fwd*); rlm->away (1-11 fit · 6-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); rlm_quiet->away (1-9 fit · 6-11-1 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*); consensus_gap->home (5-3 fit · 4-6-1 fwd); pin_value->home (16-3 fit · 10-10 fwd); pin_move->away (8-10 fit · 14-21 fwd*); pin_rlm->away (0-2 fit · 2-5 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | spread | home **SPLIT** | -28.3 | 4-2 | -6.5 (-100) | -4 | 2.5 | -6 ($20,000) | -0.5 |  | 64% / 64% | 12874 | follow_move->home (16-21 fit · 17-21-1 fwd*); money_level->home (25-17 fit · 20-21-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*); consensus_gap->away (5-3 fit · 4-6-1 fwd); pin_value->away (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 14-21 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | total | under **SPLIT** | -29.9 | 4-3 | 42.5 (-100) | 42.5 |  | 43 ($3,000) | +0.5 |  | 34% / 41% | 14444 | money_delta->under (4-7 fit · 9-12 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_home | over | +0 | 1-1 | 20.5 (-100) | 19.5 | 1 | 18.5 ($1,000) | +2 |  | 0% / 0% | 14444 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | tt_home | under | +0 | 1-0 | 20.5 (-106) | 21.5 | 1 | 20.5 ($1,000) |  |  | 0% / 0% | 7785 | follow_move->under (9-10 fit · 15-16 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | tt_home | under | +0 | 1-1 | 25.5 (-104) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 8224 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_home | under | +0 | 1-1 | 21.5 (-111) | 22.5 | 1 | 23.5 ($2,000) | +2 |  | 0% / 0% | 12859 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | tt_home | under | +0 | 1-1 | 19.5 (-111) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 12121 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | spread | away | +0 | 4-1 | -2.5 (-115) | -1.5 | 1 | -2.5 ($20,000) |  |  | 65% / 71% | 16064 | follow_move->away (16-21 fit · 17-21-1 fwd*); money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*); pin_move->away (8-10 fit · 14-21 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | tt_home | under | +0 | 1-1 | 22.5 (-102) | 23.5 | 1 | 23.5 ($1,000) | +1 |  | 0% / 0% | 16064 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | tt_home | over | +0 | 1-1 | 24.5 (-104) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 8820 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 22.5 (+102) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 8815 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | moneyline | home | -1.2 | 3-1 | -250 (-250) | -250 |  | -250 ($10,000) |  |  | 95% / 96% | 8224 | money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | total | over | -27.3 | 3-1 | 46.5 (-112) | 46.5 |  | 46.5 ($5,000) |  |  | 70% / 77% | 12874 | money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->over (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*) |

