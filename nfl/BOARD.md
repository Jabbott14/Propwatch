# NFL board

Generated 2027-01-02 07:01 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ Miami Dolphins | total | under | Pinnacle | 46.5 -> 44 | — | 43.5 | 29% | 1.21 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Buffalo Bills @ Miami Dolphins | moneyline | home | Pinnacle | 886 -> 862 | — | 1040 | 2% | 5.0 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | moneyline | home | Pinnacle | 157 -> 123 | — | 124 | 11% | 1.36 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Detroit Lions @ Chicago Bears | spread | home | Pinnacle | -4.5 -> -5.5 | — | -5.5 | 16% | 1.38 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Houston Texans @ Green Bay Packers | total | under | Pinnacle | 45 -> 41.5 | — | 41.5 | 34% | 1.32 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Kansas City Chiefs @ Los Angeles Chargers | spread | home | Pinnacle | 8.5 -> 7.5 | **+1** | 7.5 | 17% | 1.29 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | New York Giants @ Dallas Cowboys | moneyline | away | Pinnacle | 142 -> 135 | **+1** | 130 | 31% | 1.23 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | total | under | Pinnacle | 45.5 -> 38 | — | 38.5 | 29% | 1.69 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | Pinnacle | 1027 -> 979 | — | 1040 | 2% | 5.5 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Seattle Seahawks @ Carolina Panthers | spread | away | Pinnacle | -3.5 -> -4 | — | -3.5 | 38% | 1.26 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | Pinnacle | 266 -> 258 | **+1.4** | 250 | 7% | 1.57 | 5-10 fit · 21-29 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | moneyline | home | FanDuel | 140 -> 124 | — | 124 | 11% | 1.36 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Detroit Lions @ Chicago Bears | spread | home | FanDuel | -3.5 -> -5.5 | — | -5.5 | 16% | 1.38 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Houston Texans @ Green Bay Packers | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 34% | 1.32 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Los Angeles Chargers | spread | home | FanDuel | 8.5 -> 7.5 | **+1** | 7.5 | 17% | 1.29 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | New York Giants @ Dallas Cowboys | moneyline | away | FanDuel | 138 -> 130 | **+1** | 130 | 31% | 1.23 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Philadelphia Eagles @ San Francisco 49ers | total | under | FanDuel | 39.5 -> 38.5 | — | 38.5 | 29% | 1.69 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | FanDuel | 1100 -> 1040 | — | 1040 | 2% | 5.5 | 6-14 fit · 18-26 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ Miami Dolphins | spread | home | FanDuel | 17.5 -> 16.5 | — | 16.5 | 28% | 0.96 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New England Patriots | spread | home | FanDuel | 4.5 -> 2.5 | — | 2.5 | 25% | 1.12 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Chicago Bears | total | under | FanDuel | 50.5 -> 49.5 | — | 49.5 | 35% | 0.94 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Green Bay Packers | moneyline | away | FanDuel | 166 -> 160 | **+0.5** | 160 | 6% | 1.17 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Las Vegas Raiders @ Arizona Cardinals | moneyline | home | FanDuel | 225 -> 198 | **+0.7** | 198 | 5% | 0.4 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home | FanDuel | 172 -> 164 | **+0.8** | 164 | 9% | 0.78 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Minnesota Vikings @ New York Jets | moneyline | home | FanDuel | 180 -> 166 | **+2.7** | 166 | 14% | 0.93 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | spread | home | FanDuel | 3 -> 2.5 | **+0.5** | 2.5 | 36% | 0.97 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Atlanta Falcons | moneyline | home | FanDuel | 138 -> 114 | — | 114 | 20% | 1.0 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Washington Commanders @ Jacksonville Jaguars | total | under | FanDuel | 45.5 -> 43.5 | — | 43.5 | 37% | 0.76 | 9-32 fit · 44-53-2 fwd |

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
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | total | under **SPLIT** | +61 | 5-2 | 43.5 (-110) | 45.5 | 2 | 43 ($10,000) | -0.5 | over 63% | 37% / 28% | 24829 | follow_move->under (10-9 fit · 43-22 fwd*); rlm->under (4-5 fit · 22-11 fwd*); rlm_quiet->under (3-4 fit · 20-10 fwd*); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); pin_value->under (12-11 fit · 21-20 fwd*); pin_move->under (14-13 fit · 49-23 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | total | under **SPLIT** | +58.8 | 4-3 | 49.5 (-115) | 50.5 | 1 | 49.5 ($3,000) |  | over 65% | 35% / 33% | 18150 | follow_move->under (10-9 fit · 43-22 fwd*); rlm->under (4-5 fit · 22-11 fwd*); rlm_quiet->under (3-4 fit · 20-10 fwd*); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 49-23 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | total | over **SPLIT** | +48.5 | 4-2 | 41.5 (-110) | 39.5 | 2 | 41 ($3,000) | +0.5 |  | 60% / 71% | 13540 | follow_move->over (10-9 fit · 43-22 fwd*); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-20 fwd*); pin_move->over (14-13 fit · 49-23 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | total | under **SPLIT** | +27.8 | 4-3 | 43.5 (+100) | 43.5 |  | 44 ($3,000) | +0.5 |  | 29% / 35% | 10980 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->under (21-22 fit · 49-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-20 fwd*); pin_move->under (14-13 fit · 49-23 fwd*); pin_rlm->under (3-1 fit · 9-3 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | total | under | +27.8 | 8-1 | 38.5 (-110) | 39.5 | 1 | 38 ($3,000) | -0.5 | over 71% | 29% / 49% | 9183 | follow_move->under (10-9 fit · 43-22 fwd*); rlm->under (4-5 fit · 22-11 fwd*); rlm_ratio->under (3-1 fit · 10-4 fwd); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->under (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-20 fwd*); pin_move->under (14-13 fit · 49-23 fwd*); pin_rlm->under (3-1 fit · 9-3 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | total | under | +27.8 | 7-1 | 41.5 (-110) | 42.5 | 1 | 41.5 ($5,000) |  | over 66% | 34% / 45% | 8077 | follow_move->under (10-9 fit · 43-22 fwd*); rlm->under (4-5 fit · 22-11 fwd*); rlm_ratio->under (3-1 fit · 10-4 fwd); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->under (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 49-23 fwd*); pin_rlm->under (3-1 fit · 9-3 fwd) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | total | over | +26.5 | 3-1 | 53.5 (+100) | 52.5 | 1 | 53.5 ($5,000) |  |  | 59% / 75% | 14626 | follow_move->over (10-9 fit · 43-22 fwd*); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | total | over | +12 | 3-0 | 45.5 (-108) | 45.5 |  | 45.5 ($5,000) |  |  | 73% / 74% | 14530 | money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | total | over | +12 | 3-0 | 46.5 (-112) | 46.5 |  | 46.5 ($3,000) |  |  | 51% / 65% | 10163 | money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | total | under **SPLIT** | +7.6 | 2-2 | 38.5 (-112) | 38.5 |  | 38.5 ($5,000) |  |  | 27% / 33% | 10582 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->under (21-22 fit · 49-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | spread | away **SPLIT** | +6.9 | 4-3 | 16.5 (-115) | 3 | 13.5 | 16 ($10,000) | +0.5 |  | 30% / 34% | 9183 | follow_move->home (16-21 fit · 31-37-3 fwd*); money_level->home (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); consensus_gap->away (5-3 fit · 8-10-1 fwd); pin_value->away (16-3 fit · 18-20-1 fwd*); pin_move->away (8-10 fit · 29-40-2 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | total | over **SPLIT** | +4.5 | 3-3 | 44.5 (-104) | 43.5 | 1 | 44 ($10,000) | +0.5 |  | 60% / 68% | 24662 | follow_move->over (10-9 fit · 43-22 fwd*); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-20 fwd*); pin_move->under (14-13 fit · 49-23 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | total | over **SPLIT** | +4.5 | 3-3 | 38.5 (-105) | 37.5 | 1 | 37.5 ($3,000) | +1 |  | 65% / 68% | 13318 | follow_move->over (10-9 fit · 43-22 fwd*); money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-20 fwd*); pin_move->under (14-13 fit · 49-23 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | moneyline | home **SPLIT** | +3.6 | 3-2 | 340 (+340) | 300 | 2.3 | 307 ($30,000) **retraced +2.3** |  |  | 2% / 2% | 24662 | follow_move->away (17-18 fit · 45-40-1 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_value->home (2-7 fit · 7-20 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | moneyline | away **SPLIT** | +3.6 | 8-2 | 1040 (+1040) | 1100 | 0.4 | 979 ($5,000) |  | home 98% | 2% / 11% | 9183 | follow_move->away (17-18 fit · 45-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_ratio->away (3-7 fit · 5-14 fwd); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_value->away (2-7 fit · 7-20 fwd); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | spread | away **SPLIT** | +3.5 | 3-2 | 6.5 (-110) | 7.5 | 1 | 7 ($50,000) | -0.5 |  | 44% / 51% | 24829 | follow_move->away (16-21 fit · 31-37-3 fwd*); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_value->home (16-3 fit · 18-20-1 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | spread | home **SPLIT** | +3.5 | 5-2 | 2.5 (-105) | 4.5 | 2 | 2.5 ($30,000) |  | away 75% | 25% / 28% | 17216 | follow_move->home (16-21 fit · 31-37-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->home (17-25 fit · 42-35-3 fwd*); money_moving->away (10-21 fit · 35-47-3 fwd*); pin_move->home (8-10 fit · 29-40-2 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | moneyline | away **SPLIT** | +2.8 | 3-2 | 215 (+215) | 184 | 3.5 | 211 ($20,000) |  |  | 23% / 50% | 18150 | money_delta->away (4-5 fit · 11-19 fwd*); follow_move->home (17-18 fit · 45-40-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->away (14-19 fit · 39-44-1 fwd*); pin_move->home (15-11 fit · 33-37 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | moneyline | home **SPLIT** | +0.2 | 5-2 | 166 (+166) | 180 | 1.9 | 169 ($10,000) **retraced +2.7** |  | away 86% | 14% / 13% | 13318 | money_delta->home (4-5 fit · 11-19 fwd*); follow_move->home (17-18 fit · 45-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | total | under | +8.5 | 3-1 | 38.5 (-105) | 38.5 |  | 38.5 ($3,000) |  |  | 51% / 55% | 17216 | money_delta->over (4-7 fit · 20-16 fwd*); money_level->under (23-19 fit · 47-43 fwd*); sharp_gap->under (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | total | over | +7.6 | 3-1 | 44.5 (-115) | 44.5 |  | 45 ($3,000) | -0.5 |  | 58% / 70% | 7971 | money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-20 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | total | over | +7.6 | 2-1 | 40.5 (-110) | 40.5 |  | 40.5 ($5,000) |  |  | 58% / 74% | 8830 | money_level->over (23-19 fit · 47-43 fwd*); sharp_gap->over (21-22 fit · 49-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | moneyline | home | +3.6 | 9-1 | 124 (+124) | 140 | 3 | 123 ($20,000) |  | away 89% | 11% / 15% | 17216 | follow_move->home (17-18 fit · 45-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_ratio->home (3-7 fit · 5-14 fwd); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); sharp_gap->home (21-19 fit · 30-53-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_move->home (15-11 fit · 33-37 fwd*); pin_rlm->home (2-7 fit · 8-18 fwd) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | spread | home | +3.5 | 5-0 | -6.5 (-110) | -4.5 | 2 | -6.5 ($20,000) |  |  | 71% / 77% | 13540 | follow_move->home (16-21 fit · 31-37-3 fwd*); money_level->home (25-17 fit · 38-48-3 fwd*); sharp_gap->home (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_move->home (8-10 fit · 29-40-2 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | spread | away | +3.5 | 4-1 | 2.5 (+100) | 3 | 0.5 | 2.5 ($20,000) |  |  | 59% / 62% | 14626 | follow_move->away (16-21 fit · 31-37-3 fwd*); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_move->away (8-10 fit · 29-40-2 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | spread | away | +3.5 | 4-1 | -2.5 (-115) | -1.5 | 1 | -2.5 ($30,000) |  |  | 49% / 54% | 10582 | follow_move->away (16-21 fit · 31-37-3 fwd*); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_move->away (8-10 fit · 29-40-2 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | spread | away | +3.5 | 3-1 | -3.5 (-112) | -3.5 |  | -3.5 ($30,000) |  |  | 55% / 64% | 8830 | money_delta->home (3-14 fit · 18-18-2 fwd*); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->away (10-21 fit · 35-47-3 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | moneyline | home | +2.6 | 4-0 | -310 (-310) | -250 | 4.2 | -284 ($10,000) |  |  | 96% / 96% | 13540 | follow_move->home (17-18 fit · 45-40-1 fwd*); money_level->home (35-7 fit · 62-27-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); pin_move->home (15-11 fit · 33-37 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | moneyline | away | +2.6 | 5-0 | -210 (-210) | -174 | 4.4 | -206 ($20,000) |  |  | 84% / 87% | 14530 | follow_move->away (17-18 fit · 45-40-1 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->away (14-19 fit · 39-44-1 fwd*); pin_move->away (15-11 fit · 33-37 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_away | over | +1 | 1-0 | 20.5 (+104) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 10582 | follow_move->over (9-7 fit · 29-25 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | tt_away | over | +1 | 1-0 | 24.5 (-111) | 23.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 14530 | follow_move->over (9-7 fit · 29-25 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_away | over | +0.7 | 1-0 | 26.5 (-115) | 26.5 |  | 27.5 ($3,000) | -1 |  | 0% / 0% | 24662 | pin_value->over (14-12 fit · 33-28 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_away | under | +0.7 | 1-0 | 25.5 (-115) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 14626 | pin_value->under (14-12 fit · 33-28 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_away | over | +0.7 | 1-0 | 10.5 (-104) | 10.5 |  | 13.5 ($2,000) | -3 |  | 0% / 0% | 9183 | pin_value->over (14-12 fit · 33-28 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_away | over | +0.7 | 1-0 | 20.5 (-102) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 17216 | pin_value->over (14-12 fit · 33-28 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_away | under | +0.3 | 1-1 | 18.5 (-118) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 24829 | follow_move->under (9-7 fit · 29-25 fwd*); pin_value->over (14-12 fit · 33-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_away | over | +0.3 | 1-1 | 17.5 (-100) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 13540 | follow_move->over (9-7 fit · 29-25 fwd*); pin_value->under (14-12 fit · 33-28 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_away | under | +0.3 | 1-1 | 20.5 (-111) | 21.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 13318 | follow_move->under (9-7 fit · 29-25 fwd*); pin_value->over (14-12 fit · 33-28 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | tt_away | under | +0.3 | 1-1 | 21.5 (-118) | 23.5 | 2 | 22.5 ($2,000) | +1 |  | 0% / 0% | 18150 | follow_move->under (9-7 fit · 29-25 fwd*); pin_value->over (14-12 fit · 33-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_away | under | +0.3 | 1-1 | 18.5 (-106) | 19.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 8077 | follow_move->under (9-7 fit · 29-25 fwd*); pin_value->over (14-12 fit · 33-28 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | moneyline | home | +0.2 | 6-1 | 114 (+114) | 138 | 4.7 | 113 ($10,000) |  | away 80% | 20% / 20% | 7971 | money_delta->home (4-5 fit · 11-19 fwd*); follow_move->home (17-18 fit · 45-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); pin_move->home (15-11 fit · 33-37 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | spread | away **SPLIT** | +0 | 5-2 | -3.5 (-115) | -3.5 |  | -4 ($30,000) | +0.5 |  | 38% / 48% | 14530 | pre_move->away (1-3 fit · 3-0 fwd); money_level->home (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_value->away (16-3 fit · 18-20-1 fwd*); pin_move->away (8-10 fit · 29-40-2 fwd*); pin_rlm->away (0-2 fit · 4-8 fwd) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | moneyline | away **SPLIT** | -0.2 | 4-2 | -154 (-154) | -126 | 4.6 | -144 ($20,000) |  |  | 75% / 80% | 10582 | money_delta->home (4-5 fit · 11-19 fwd*); follow_move->away (17-18 fit · 45-40-1 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); pin_move->away (15-11 fit · 33-37 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | moneyline | home **SPLIT** | -2.6 | 4-2 | 1040 (+1040) | 980 | 0.5 | 862 ($5,000) |  |  | 2% / 10% | 10980 | follow_move->away (17-18 fit · 45-40-1 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); sharp_gap->home (21-19 fit · 30-53-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); pin_value->home (2-7 fit · 7-20 fwd); pin_rlm->home (2-7 fit · 8-18 fwd) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -2.6 | 3-3 | 164 (+164) | 172 | 1.1 | 170 ($20,000) |  | away 91% | 9% / 7% | 8830 | follow_move->home (17-18 fit · 45-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->away (14-19 fit · 39-44-1 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | moneyline | home **SPLIT** | -2.6 | 3-3 | 198 (+198) | 225 | 2.8 | 212 ($10,000) |  | away 95% | 5% / 2% | 10163 | follow_move->home (17-18 fit · 45-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->away (14-19 fit · 39-44-1 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | spread | home **SPLIT** | -3.5 | 3-2 | 4.5 (-120) | 4.5 |  | 4 ($30,000) | +0.5 |  | 55% / 52% | 13318 | money_level->home (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_value->home (16-3 fit · 18-20-1 fwd*); pin_move->away (8-10 fit · 29-40-2 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | spread | home **SPLIT** | -3.5 | 3-3 | 2.5 (-110) | 3 | 0.5 | 2.5 ($20,000) |  | away 64% | 36% / 35% | 7971 | follow_move->home (16-21 fit · 31-37-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->away (10-21 fit · 35-47-3 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | spread | home **SPLIT** | -3.5 | 5-4 | 16.5 (-105) | 17.5 | 1 | 17 ($10,000) | -0.5 | away 72% | 28% / 27% | 10980 | money_delta->home (3-14 fit · 18-18-2 fwd*); follow_move->home (16-21 fit · 31-37-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_value->away (16-3 fit · 18-20-1 fwd*); pin_move->away (8-10 fit · 29-40-2 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | spread | home **SPLIT** | -3.5 | 3-2 | 5.5 (-120) | 5.5 |  | 4.5 ($20,000) | +1 |  | 22% / 20% | 10163 | money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_value->home (16-3 fit · 18-20-1 fwd*); pin_move->home (8-10 fit · 29-40-2 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | spread | home **SPLIT** | -3.5 | 2-2 | -3.5 (-110) | -3.5 |  | -3.5 ($30,000) |  |  | 70% / 68% | 8077 | money_level->home (25-17 fit · 38-48-3 fwd*); sharp_gap->away (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_move->away (8-10 fit · 29-40-2 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | moneyline | home **SPLIT** | -3.6 | 3-3 | -310 (-310) | -300 | 0.6 | -309 ($30,000) **retraced +1.4** |  |  | 93% / 89% | 24829 | follow_move->home (17-18 fit · 45-40-1 fwd*); money_level->home (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->home (14-19 fit · 39-44-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 25.5 (-113) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 24829 | follow_move->under (9-10 fit · 28-32 fwd*); pin_value->over (17-12 fit · 33-31 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | spread | home | +0 | 8-1 | 7.5 (-115) | 8.5 | 1 | 7.5 ($50,000) **retraced +1** |  | away 83% | 17% / 22% | 24662 | follow_move->home (16-21 fit · 31-37-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->home (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_move->home (8-10 fit · 29-40-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_home | over | +0 | 1-0 | 17.5 (-102) | 17.5 |  | 18.5 ($3,000) | -1 |  | 0% / 0% | 24662 | pin_value->over (17-12 fit · 33-31 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_home | over | +0 | 1-1 | 24.5 (-100) | 22.5 | 2 | 23.5 ($2,000) | +1 |  | 0% / 0% | 13540 | follow_move->over (9-10 fit · 28-32 fwd*); pin_value->under (17-12 fit · 33-31 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_home | over | +0 | 1-0 | 16.5 (-120) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 13318 | pin_value->over (17-12 fit · 33-31 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_home | over | +0 | 1-0 | 27.5 (-111) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 14626 | pin_value->over (17-12 fit · 33-31 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | tt_home | over | +0 | 1-0 | 13.5 (-106) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 10980 | pin_value->over (17-12 fit · 33-31 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_home | under | +0 | 1-1 | 17.5 (-113) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 10582 | follow_move->under (9-10 fit · 28-32 fwd*); pin_value->over (17-12 fit · 33-31 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-0 | 18.5 (-115) | 18.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 8830 | pin_value->under (17-12 fit · 33-31 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | spread | home | +0 | 9-1 | -5.5 (-116) | -3.5 | 2 | -5.5 ($30,000) |  | away 84% | 16% / 22% | 18150 | money_delta->home (3-14 fit · 18-18-2 fwd*); follow_move->home (16-21 fit · 31-37-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-48-3 fwd*); sharp_gap->home (17-25 fit · 42-35-3 fwd*); money_moving->home (10-21 fit · 35-47-3 fwd*); pin_move->home (8-10 fit · 29-40-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_home | under | +0 | 1-1 | 26.5 (+104) | 28.5 | 2 | 31.5 ($2,000) | +5 |  | 0% / 0% | 9183 | follow_move->under (9-10 fit · 28-32 fwd*); pin_value->over (17-12 fit · 33-31 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_home | over | +0 | 1-1 | 18.5 (-113) | 17.5 | 1 | 16.5 ($2,000) | +2 |  | 0% / 0% | 17216 | follow_move->over (9-10 fit · 28-32 fwd*); pin_value->under (17-12 fit · 33-31 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_home | over | +0 | 1-0 | 22.5 (-122) | 22.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 8077 | pin_value->over (17-12 fit · 33-31 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | moneyline | away | -2.6 | 8-1 | 130 (+130) | 138 | 1.5 | 135 ($10,000) **retraced +1** |  | home 69% | 31% / 38% | 14626 | follow_move->away (17-18 fit · 45-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_ratio->away (3-7 fit · 5-14 fwd); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->away (14-19 fit · 39-44-1 fwd*); pin_move->away (15-11 fit · 33-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | moneyline | away | -2.6 | 6-1 | 160 (+160) | 166 | 0.9 | 163 ($20,000) |  | home 94% | 6% / 7% | 8077 | follow_move->away (17-18 fit · 45-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 62-27-1 fwd*); sharp_gap->away (21-19 fit · 30-53-1 fwd*); money_moving->away (14-19 fit · 39-44-1 fwd*); pin_move->away (15-11 fit · 33-37 fwd*) |

