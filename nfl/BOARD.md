# NFL board

Generated 2026-12-31 20:32 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | spread | home | Pinnacle | 3.5 -> 2.5 | — | 2.5 | 25% | 1.44 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | moneyline | home | Pinnacle | 157 -> 123 | — | 124 | 12% | 1.67 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Detroit Lions @ Chicago Bears | spread | home | Pinnacle | -4.5 -> -5.5 | — | -5.5 | 17% | 1.35 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Houston Texans @ Green Bay Packers | spread | away | Pinnacle | 4.5 -> 3.5 | — | 3.5 | 29% | 1.24 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Kansas City Chiefs @ Los Angeles Chargers | spread | home | Pinnacle | 8.5 -> 7.5 | **+1** | 7.5 | 19% | 1.37 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | Pinnacle | 1027 -> 988 | — | 1100 | 2% | 7.5 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | Pinnacle | 266 -> 252 | **+1** | 245 | 7% | 1.71 | 5-10 fit · 21-29 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | spread | home | FanDuel | 4.5 -> 2.5 | — | 2.5 | 25% | 1.44 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | moneyline | home | FanDuel | 140 -> 124 | — | 124 | 12% | 1.67 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Detroit Lions @ Chicago Bears | spread | home | FanDuel | -3.5 -> -5.5 | — | -5.5 | 17% | 1.35 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Los Angeles Chargers | spread | home | FanDuel | 8.5 -> 7.5 | **+1** | 7.5 | 19% | 1.37 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Washington Commanders @ Jacksonville Jaguars | spread | away | FanDuel | 7.5 -> 6.5 | — | 6.5 | 42% | 1.21 | 6-14 fit · 18-26 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ Miami Dolphins | spread | home | FanDuel | 17.5 -> 16.5 | — | 16.5 | 27% | 0.85 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Green Bay Packers | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 40% | 1.1 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home | FanDuel | 172 -> 166 | — | 166 | 10% | 0.7 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Minnesota Vikings @ New York Jets | moneyline | home | FanDuel | 180 -> 166 | **+1.2** | 166 | 15% | 1.0 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | spread | home | FanDuel | 3 -> 2.5 | **+0.5** | 2.5 | 36% | 1.11 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | moneyline | home | FanDuel | 138 -> 114 | — | 114 | 20% | 0.8 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New York Giants @ Dallas Cowboys | moneyline | away | FanDuel | 138 -> 130 | **+1.4** | 130 | 32% | 1.09 | 9-32 fit · 44-53-2 fwd |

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
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | total | under **SPLIT** | +47.1 | 5-2 | 43.5 (-105) | 45.5 | 2 | 43 ($5,000) | -0.5 |  | 43% / 36% | 9698 | follow_move->under (10-9 fit · 42-22 fwd*); rlm_quiet->under (3-4 fit · 20-10 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | total | under **SPLIT** | +28 | 3-2 | 50.5 (-115) | 50.5 |  | 49.5 ($3,000) | -1 |  | 39% / 44% | 10703 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | total | under | +80.3 | 6-1 | 41.5 (-110) | 42.5 | 1 | 41.5 ($3,000) |  | over 60% | 40% / 44% | 5296 | follow_move->under (10-9 fit · 42-22 fwd*); rlm->under (4-5 fit · 22-11 fwd*); rlm_quiet->under (3-4 fit · 20-10 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | total | over | +46 | 5-1 | 40.5 (-120) | 39.5 | 1 | 41 ($3,000) | -0.5 |  | 61% / 72% | 8199 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->over (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | total | over | +30 | 4-1 | 51.5 (-110) | 51.5 |  | 51.5 ($10,000) |  |  | 44% / 51% | 55571 | money_delta->over (4-7 fit · 19-16 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->over (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | total | over | +24.8 | 3-1 | 53.5 (-110) | 52.5 | 1 | 53.5 ($3,000) |  |  | 59% / 68% | 7754 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | total | over | +11.2 | 3-0 | 46.5 (-112) | 46.5 |  | 46.5 ($3,000) |  |  | 50% / 61% | 6199 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | spread | away **SPLIT** | +6 | 3-2 | 17.5 (-120) | 3 | 14.5 | 17.5 ($20,000) |  |  | 34% / 41% | 5250 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); consensus_gap->away (5-3 fit · 8-10-1 fwd) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | moneyline | away **SPLIT** | +4.3 | 4-2 | 210 (+210) | 184 | 3.1 | 211 ($20,000) |  |  | 24% / 52% | 10703 | money_delta->away (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | moneyline | away **SPLIT** | +3.7 | 5-2 | 1100 (+1100) | 1100 |  | 988 ($10,000) |  |  | 2% / 15% | 5250 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | total | over **SPLIT** | +3.6 | 3-3 | 38.5 (-105) | 37.5 | 1 | 37.5 ($3,000) | +1 |  | 65% / 68% | 7411 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | spread | away **SPLIT** | +2.6 | 4-2 | 6.5 (-110) | 7.5 | 1 | 7 ($30,000) | -0.5 |  | 42% / 51% | 9698 | follow_move->away (16-21 fit · 31-36-3 fwd*); rlm_ratio->away (0-6 fit · 3-8 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | spread | away **SPLIT** | +2.6 | 4-2 | 2.5 (+104) | 3 | 0.5 | 2.5 ($10,000) |  |  | 58% / 60% | 7754 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | spread | home **SPLIT** | +2.6 | 4-2 | 2.5 (-110) | 3 | 0.5 | 2.5 ($20,000) |  | away 64% | 36% / 40% | 3862 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | moneyline | home **SPLIT** | +2.5 | 3-3 | -700 (-700) | -460 | 5.4 | -512 ($30,000) **retraced +1.1** |  |  | 96% / 92% | 55571 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | moneyline | away **SPLIT** | +2.5 | 3-2 | -2000 (-2000) | -1800 | 0.5 | -1732 ($5,000) |  |  | 98% / 88% | 6427 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | total | under | +9.2 | 3-1 | 38.5 (-105) | 38.5 |  | 38.5 ($3,000) |  |  | 58% / 63% | 11218 | money_delta->over (4-7 fit · 19-16 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | total | under | +9 | 2-1 | 38.5 (-112) | 38.5 |  | 38.5 ($3,000) |  |  | 23% / 33% | 6835 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | total | over | +6.8 | 3-1 | 44.5 (-115) | 44.5 |  | 45 ($3,000) | -0.5 |  | 57% / 68% | 3862 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | total | over | +6.8 | 2-1 | 40.5 (-110) | 40.5 |  | 40.5 ($3,000) |  |  | 57% / 74% | 4806 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | moneyline | home | +5.5 | 10-1 | 124 (+124) | 140 | 3 | 123 ($10,000) |  | away 88% | 12% / 20% | 11218 | money_delta->home (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_ratio->home (3-7 fit · 5-14 fwd); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*); pin_rlm->home (2-7 fit · 8-18 fwd) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | moneyline | away | +3.7 | 5-1 | 245 (+245) | 245 |  | 252 ($20,000) **retraced +1** |  |  | 7% / 12% | 9698 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | spread | home | +2.6 | 5-1 | -10.5 (-115) | -8.5 | 2 | -11.5 ($60,000) | +1 |  | 65% / 71% | 55571 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | spread | home | +2.6 | 5-0 | -5.5 (-120) | -4.5 | 1 | -6 ($20,000) **retraced +1.5** | +0.5 |  | 74% / 81% | 8199 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | spread | away | +2.6 | 4-1 | -2.5 (-110) | -1.5 | 1 | -2.5 ($20,000) |  |  | 50% / 56% | 6835 | follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | spread | away | +2.6 | 3-1 | -3.5 (-115) | -3.5 |  | -3.5 ($20,000) |  |  | 55% / 63% | 4806 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | spread | away | +2.6 | 2-1 | -3.5 (-110) | -3.5 |  | -3.5 ($20,000) |  |  | 41% / 50% | 8279 | pre_move->away (1-3 fit · 3-0 fwd); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | spread | away | +2.6 | 2-1 | -5.5 (-112) | -5.5 |  | -5.5 ($20,000) |  |  | 77% / 80% | 6199 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | moneyline | home | +2.5 | 3-0 | -295 (-295) | -250 | 3.3 | -277 ($10,000) |  |  | 96% / 96% | 8199 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | moneyline | away | +2.5 | 5-0 | -210 (-210) | -174 | 3.9 | -201 ($10,000) |  |  | 84% / 87% | 8279 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | moneyline | away | +2.5 | 3-1 | -275 (-275) | -275 |  | -249 ($10,000) |  |  | 94% / 97% | 6199 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | tt_away | under | +2.2 | 1-1 | 19.5 (+102) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 55571 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_away | under | +2.2 | 1-1 | 18.5 (-111) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 9698 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_away | over | +2.2 | 1-1 | 17.5 (+102) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 8199 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_away | under | +2.2 | 1-1 | 20.5 (-111) | 21.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 7411 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | tt_away | over | +2.2 | 1-0 | 24.5 (-111) | 23.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 8279 | follow_move->over (9-7 fit · 29-24 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | tt_away | under | +2.2 | 1-0 | 22.5 (-118) | 23.5 | 1 | 22.5 ($2,000) |  |  | 0% / 0% | 10703 | follow_move->under (9-7 fit · 29-24 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_away | over | +2.2 | 2-0 | 12.5 (-111) | 10.5 | 2 | 13.5 ($2,000) | -1 |  | 0% / 0% | 5250 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | moneyline | away | +0.7 | 5-1 | -138 (-138) | -126 | 2.2 | -142 ($10,000) |  |  | 72% / 83% | 6835 | money_delta->home (4-5 fit · 11-18 fwd); follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Denver Broncos @ New England Patriots | spread | home **SPLIT** | +0 | 7-2 | 2.5 (-105) | 4.5 | 2 | 2.5 ($20,000) |  | away 75% | 25% / 36% | 11218 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | moneyline | home **SPLIT** | -0.7 | 5-2 | 166 (+166) | 180 | 1.9 | 180 ($10,000) **retraced +1.2** |  | away 85% | 15% / 15% | 7411 | money_delta->home (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | moneyline | away **SPLIT** | -2.5 | 4-2 | 130 (+130) | 138 | 1.5 | 138 ($5,000) **retraced +1.4** |  | home 68% | 32% / 35% | 7754 | follow_move->away (17-18 fit · 44-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | moneyline | home **SPLIT** | -2.5 | 5-2 | 114 (+114) | 138 | 4.7 | 113 ($10,000) |  | away 80% | 20% / 16% | 3862 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -2.5 | 3-3 | 166 (+166) | 172 | 0.8 | 171 ($10,000) |  | away 90% | 10% / 7% | 4806 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | spread | home **SPLIT** | -2.6 | 2-2 | 4.5 (-120) | 4.5 |  | 4.5 ($20,000) |  |  | 53% / 51% | 7411 | money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | spread | home **SPLIT** | -2.6 | 5-4 | 16.5 (-105) | 17.5 | 1 | 17 ($10,000) | -0.5 | away 73% | 27% / 23% | 6427 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | moneyline | away **SPLIT** | -3.7 | 3-2 | -420 (-420) | -375 | 1.7 | -364 ($20,000) **retraced +1.7** |  |  | 97% / 98% | 12263 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | total | over **SPLIT** | -14.4 | 3-2 | 43.5 (-115) | 43.5 |  | 44 ($5,000) | -0.5 |  | 58% / 71% | 12263 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | total | over **SPLIT** | -14.4 | 3-3 | 40.5 (-120) | 39.5 | 1 | 41 ($3,000) | -0.5 |  | 72% / 69% | 5250 | follow_move->over (10-9 fit · 42-22 fwd*); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | total | over **SPLIT** | -28 | 3-2 | 43.5 (-120) | 43.5 |  | 44 ($3,000) | -0.5 |  | 71% / 66% | 6427 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | tt_home | over | +0 | 1-1 | 31.5 (-111) | 30.5 | 1 | 28.5 ($2,000) | +3 |  | 0% / 0% | 55571 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 25.5 (-106) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 9698 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | spread | home | +0 | 9-1 | 7.5 (-115) | 8.5 | 1 | 7.5 ($30,000) **retraced +1** |  | away 81% | 19% / 26% | 12263 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_home | over | +0 | 1-0 | 17.5 (-104) | 17.5 |  | 18.5 ($2,000) | -1 |  | 0% / 0% | 12263 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_away | over | +0 | 1-0 | 26.5 (-115) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 12263 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_home | over | +0 | 1-0 | 23.5 (-125) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 8199 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_home | over | +0 | 1-0 | 16.5 (-120) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 7411 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_home | over | +0 | 1-0 | 28.5 (-104) | 27.5 | 1 | 28.5 ($2,000) |  |  | 0% / 0% | 7754 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_away | under | +0 | 1-0 | 25.5 (-111) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 7754 | pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | tt_home | over | +0 | 1-0 | 13.5 (-104) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 6427 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_away | over | +0 | 1-0 | 19.5 (-130) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 6835 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-0 | 17.5 (-111) | 18.5 | 1 | 17.5 ($2,000) |  |  | 0% / 0% | 4806 | follow_move->under (9-10 fit · 27-32 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | spread | home | +0 | 9-1 | -5.5 (-114) | -3.5 | 2 | -5.5 ($30,000) |  | away 83% | 17% / 23% | 10703 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_home | over | +0 | 2-0 | 29.5 (-111) | 28.5 | 1 | 31.5 ($2,000) | -2 |  | 0% / 0% | 5250 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_home | over | +0 | 1-1 | 18.5 (-113) | 17.5 | 1 | 16.5 ($2,000) | +2 |  | 0% / 0% | 11218 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_away | over | +0 | 1-0 | 20.5 (-104) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 11218 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | spread | away | +0 | 5-1 | 3.5 (-110) | 3.5 |  | 3.5 ($20,000) |  |  | 29% / 36% | 5296 | pre_move->away (1-3 fit · 3-0 fwd); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*); pin_rlm->away (0-2 fit · 4-8 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_home | over | +0 | 1-0 | 22.5 (-125) | 22.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 5296 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_away | over | +0 | 1-0 | 19.5 (-104) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 5296 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | moneyline | away | -2.5 | 3-1 | 166 (+166) | 166 |  | 164 ($10,000) |  |  | 6% / 7% | 5296 | money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | total | over | -6.8 | 2-1 | 45.5 (-108) | 45.5 |  | 45.5 ($3,000) |  |  | 76% / 75% | 8279 | money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |

