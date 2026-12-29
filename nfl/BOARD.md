# NFL board

Generated 2026-12-29 23:57 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Cincinnati Bengals | total | over | Pinnacle | 50.5 -> 51.5 | — | 51.5 | 25% | 2.12 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | spread | home | Pinnacle | 3.5 -> 3 | — | 3 | 39% | 1.44 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Houston Texans @ Green Bay Packers | spread | away | Pinnacle | 4.5 -> 3.5 | — | 3.5 | 35% | 1.71 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Cleveland Browns | total | over | Pinnacle | 40 -> 41 | — | 40.5 | 34% | 1.71 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | Pinnacle | 1027 -> 990 | — | 1040 | 2% | 10.5 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | Pinnacle | 266 -> 254 | **+1.1** | 240 | 6% | 2.17 | 5-10 fit · 21-29 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | spread | home | FanDuel | 4.5 -> 3 | — | 3 | 39% | 1.44 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Cleveland Browns | total | over | FanDuel | 39.5 -> 40.5 | — | 40.5 | 34% | 1.71 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | New York Giants @ Dallas Cowboys | total | over | FanDuel | 52.5 -> 53.5 | — | 53.5 | 20% | 1.8 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | FanDuel | 1100 -> 1040 | — | 1040 | 2% | 10.5 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | FanDuel | 245 -> 240 | **+1.1** | 240 | 6% | 2.17 | 6-14 fit · 18-26 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New England Patriots | moneyline | home | FanDuel | 140 -> 136 | — | 136 | 13% | 1.08 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Chicago Bears | spread | home | FanDuel | -3.5 -> -4.5 | — | -4.5 | 23% | 0.91 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Kansas City Chiefs @ Los Angeles Chargers | spread | home | FanDuel | 8.5 -> 7.5 | **+0.5** | 7.5 | 22% | 0.77 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home | FanDuel | 172 -> 168 | — | 168 | 11% | 0.82 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New York Giants @ Dallas Cowboys | spread | home | FanDuel | -3 -> -3.5 | — | -3.5 | 36% | 1.06 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Philadelphia Eagles @ San Francisco 49ers | total | over | FanDuel | 39.5 -> 40.5 | — | 40.5 | 35% | 0.97 | 9-32 fit · 44-53-2 fwd |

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
| Sun 13:00 | New York Giants @ Dallas Cowboys | total | over **SPLIT** | +60.5 | 5-2 | 53.5 (-110) | 52.5 | 1 | 53.5 ($3,000) |  | under 80% | 20% / 36% | 3256 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); rlm_quiet->over (3-4 fit · 20-10 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | total | under | +50.4 | 5-0 | 49.5 (-110) | 50.5 | 1 | 49.5 ($3,000) |  |  | 55% / 69% | 3402 | follow_move->under (10-9 fit · 42-22 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | total | under | +32.4 | 4-1 | 43.5 (-105) | 43.5 |  | 44 ($3,000) | +0.5 |  | 60% / 69% | 2817 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | total | under | +32.4 | 5-0 | 42.5 (-115) | 42.5 |  | 41.5 ($3,000) | -1 |  | 66% / 72% | 2160 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | total | over | +29 | 7-0 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 25% / 53% | 8239 | money_delta->over (4-7 fit · 19-16 fwd*); pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_move->over (14-13 fit · 48-23 fwd*); pin_rlm->over (3-1 fit · 9-3 fwd) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | total | over | +29 | 10-0 | 40.5 (-116) | 39.5 | 1 | 41 ($3,000) | -0.5 | under 66% | 34% / 58% | 3973 | money_delta->over (4-7 fit · 19-16 fwd*); follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->over (14-13 fit · 48-23 fwd*); pin_rlm->over (3-1 fit · 9-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | total | over **SPLIT** | +19.9 | 5-3 | 40.5 (-110) | 39.5 | 1 | 41 ($3,000) | -0.5 | under 65% | 35% / 34% | 2181 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_quiet->over (3-4 fit · 20-10 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | total | under | +13.2 | 5-0 | 38.5 (-115) | 38.5 |  | 38.5 ($3,000) |  |  | 38% / 52% | 2483 | money_delta->under (4-7 fit · 19-16 fwd*); pre_move->under (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | total | over | +11.2 | 4-1 | 44.5 (-115) | 44.5 |  | 45 ($3,000) | -0.5 |  | 27% / 45% | 1494 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | total | over | +11.2 | 3-1 | 46.5 (-108) | 46.5 |  | 46.5 ($3,000) |  |  | 20% / 27% | 1777 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | total | under | +11.2 | 3-0 | 38.5 (-105) | 38.5 |  | 38.5 ($3,000) |  |  | 70% / 77% | 5871 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | spread | away **SPLIT** | +6 | 3-2 | 17.5 (-120) | 3 | 14.5 | 17.5 ($20,000) |  |  | 36% / 44% | 2181 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); consensus_gap->away (5-3 fit · 8-10-1 fwd) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | moneyline | away **SPLIT** | +3.7 | 8-2 | 1040 (+1040) | 1100 | 0.4 | 990 ($10,000) |  | home 98% | 2% / 21% | 2181 | follow_move->away (17-18 fit · 44-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_ratio->away (3-7 fit · 5-14 fwd); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 20:20 | Denver Broncos @ New England Patriots | moneyline | home **SPLIT** | +3.7 | 6-2 | 136 (+136) | 140 | 0.7 | 137 ($10,000) |  | away 87% | 13% / 14% | 5871 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | spread | home **SPLIT** | +2.6 | 4-2 | -10.5 (-105) | -8.5 | 2 | -10 ($20,000) | -0.5 |  | 65% / 71% | 8239 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | spread | away **SPLIT** | +2.6 | 3-2 | 6.5 (-110) | 7.5 | 1 | 7 ($20,000) | -0.5 |  | 50% / 63% | 3897 | follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | spread | away **SPLIT** | +2.6 | 3-2 | -4.5 (-110) | -4.5 |  | -4.5 ($20,000) |  |  | 57% / 73% | 3392 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | spread | home **SPLIT** | +2.6 | 5-2 | -3.5 (-105) | -3 | 0.5 | -3 ($10,000) | -0.5 | away 64% | 36% / 38% | 3256 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | spread | home **SPLIT** | +2.6 | 3-2 | 3 (-114) | 3 |  | 2.5 ($20,000) | +0.5 |  | 35% / 45% | 1494 | pre_move->home (1-3 fit · 3-0 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | spread | away **SPLIT** | +2.6 | 3-2 | -17.5 (+100) | -17.5 |  | -17 ($10,000) | -0.5 |  | 69% / 78% | 2817 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | moneyline | home **SPLIT** | +2.5 | 3-2 | -260 (-260) | -250 | 0.8 | -222 ($10,000) |  |  | 96% / 96% | 3973 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | moneyline | home **SPLIT** | +2.5 | 3-2 | -176 (-176) | -164 | 1.6 | -185 ($5,000) |  |  | 69% / 62% | 3256 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | moneyline | away **SPLIT** | +2.5 | 3-2 | -1800 (-1800) | -1800 |  | -1910 ($5,000) |  |  | 97% / 92% | 2817 | pre_move->home (1-3 fit · 1-3 fwd); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | total | over | +6.8 | 3-1 | 40.5 (-110) | 40.5 |  | 40.5 ($3,000) |  |  | 30% / 65% | 1837 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | total | under | +6.8 | 3-1 | 45.5 (-116) | 45.5 |  | 45.5 ($3,000) |  |  | 40% / 54% | 3054 | pre_move->under (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | moneyline | away | +3.7 | 8-1 | 240 (+240) | 245 | 0.3 | 254 ($10,000) **retraced +1.1** |  | home 94% | 6% / 13% | 3897 | follow_move->away (17-18 fit · 44-40-1 fwd*); rlm->away (4-16 fit · 11-24 fwd*); rlm_ratio->away (3-7 fit · 5-14 fwd); rlm_quiet->away (2-15 fit · 10-22 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 20:20 | Denver Broncos @ New England Patriots | spread | home | +3.4 | 8-1 | 3 (-110) | 4.5 | 1.5 | 3 ($20,000) |  | away 61% | 39% / 56% | 5871 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); consensus_gap->home (5-3 fit · 8-10-1 fwd); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | spread | home | +2.6 | 3-1 | -4.5 (-116) | -4.5 |  | -4.5 ($20,000) |  |  | 69% / 74% | 3973 | money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | spread | away | +2.6 | 2-1 | -3.5 (-115) | -3.5 |  | -3.5 ($20,000) |  |  | 70% / 73% | 1837 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | spread | away | +2.6 | 2-1 | -5.5 (-120) | -5.5 |  | -5.5 ($10,000) |  |  | 73% / 78% | 1777 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | moneyline | home | +2.5 | 4-1 | -560 (-560) | -460 | 2.7 | -498 ($10,000) |  |  | 95% / 95% | 8239 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | moneyline | away | +2.5 | 3-1 | -215 (-215) | -215 |  | -211 ($10,000) **retraced +1** |  |  | 90% / 91% | 3392 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | moneyline | away | +2.5 | 3-0 | -164 (-164) | -164 |  | -164 ($10,000) |  |  | 77% / 87% | 1494 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | moneyline | away | +2.5 | 3-1 | -126 (-126) | -126 |  | -121 ($10,000) |  |  | 80% / 89% | 2483 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | moneyline | away | +2.5 | 4-0 | -174 (-174) | -174 |  | -188 ($10,000) |  |  | 86% / 89% | 3054 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | moneyline | away | +2.5 | 3-1 | -310 (-310) | -275 | 2.2 | -262 ($5,000) |  |  | 94% / 95% | 1777 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_value->home (2-7 fit · 7-19 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | moneyline | home | +2.5 | 2-1 | -198 (-198) | -198 |  | -186 ($10,000) |  |  | 94% / 95% | 2160 | money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_away | under | +2.2 | 1-1 | 18.5 (-113) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 3897 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_away | over | +2.2 | 1-1 | 17.5 (-111) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 3973 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_away | under | +2.2 | 1-0 | 24.5 (-113) | 25.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 3256 | follow_move->under (9-7 fit · 29-24 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | tt_away | under | +2.2 | 1-1 | 21.5 (-108) | 23.5 | 2 | 22.5 ($2,000) | +1 |  | 0% / 0% | 3402 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_away | over | +2.2 | 2-0 | 11.5 (-113) | 10.5 | 1 | 13.5 ($2,000) | -2 |  | 0% / 0% | 2181 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Detroit Lions @ Chicago Bears | moneyline | away **SPLIT** | -0.7 | 3-3 | 200 (+200) | 184 | 2.3 | 195 ($10,000) |  |  | 20% / 28% | 3402 | money_delta->away (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -2.5 | 3-3 | 168 (+168) | 172 | 0.5 | 171 ($10,000) |  | away 89% | 11% / 9% | 1837 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | spread | home **SPLIT** | -2.6 | 5-3 | 7.5 (-115) | 8.5 | 1 | 7 ($20,000) | +0.5 | away 78% | 22% / 17% | 5654 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | spread | home **SPLIT** | -2.6 | 4-2 | 1.5 (-110) | 1.5 |  | 1 ($20,000) | +0.5 |  | 40% / 31% | 2483 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | spread | home **SPLIT** | -2.6 | 2-2 | 3.5 (-120) | 3.5 |  | 3.5 ($20,000) |  |  | 49% / 39% | 3054 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | spread | home **SPLIT** | -2.6 | 5-2 | -4.5 (-120) | -3.5 | 1 | -4.5 ($20,000) |  | away 77% | 23% / 21% | 3402 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | total | over **SPLIT** | -14.4 | 3-2 | 37.5 (-112) | 37.5 |  | 37.5 ($3,000) |  |  | 36% / 58% | 3392 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | total | over **SPLIT** | -26 | 4-3 | 43.5 (-112) | 45.5 | 2 | 44 ($5,000) | -0.5 |  | 31% / 48% | 3897 | money_delta->over (4-7 fit · 19-16 fwd*); follow_move->under (10-9 fit · 42-22 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | tt_home | over | +0 | 1-1 | 31.5 (-113) | 30.5 | 1 | 28.5 ($2,000) | +3 |  | 0% / 0% | 8239 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 25.5 (-111) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 3897 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_home | over | +0 | 1-0 | 17.5 (-100) | 17.5 |  | 18.5 ($2,000) | -1 |  | 0% / 0% | 5654 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_away | over | +0 | 1-0 | 26.5 (-111) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 5654 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_home | over | +0 | 1-0 | 23.5 (-106) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 3973 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_home | over | +0 | 1-0 | 16.5 (-111) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 3392 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_away | over | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 3392 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_home | over | +0 | 1-0 | 28.5 (-113) | 27.5 | 1 | 28.5 ($2,000) |  |  | 0% / 0% | 3256 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | tt_home | over | +0 | 1-0 | 13.5 (-102) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 2817 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_away | over | +0 | 1-0 | 19.5 (-115) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 2483 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-0 | 18.5 (-115) | 18.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 1837 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | tt_away | over | +0 | 1-0 | 23.5 (-130) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 3054 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 19.5 (+104) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 1777 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_home | over | +0 | 1-0 | 28.5 (-115) | 28.5 |  | 31.5 ($2,000) | -3 |  | 0% / 0% | 2181 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_home | under | +0 | 1-0 | 17.5 (-113) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 5871 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_away | over | +0 | 1-0 | 20.5 (-113) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 5871 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | spread | away | +0 | 7-0 | 3.5 (-110) | 3.5 |  | 3.5 ($20,000) |  |  | 35% / 60% | 2160 | money_delta->away (3-14 fit · 17-18-2 fwd*); pre_move->away (1-3 fit · 3-0 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*); pin_rlm->away (0-2 fit · 4-8 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_home | over | +0 | 2-0 | 23.5 (-100) | 22.5 | 1 | 24.5 ($2,000) | -1 |  | 0% / 0% | 2160 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_away | over | +0 | 1-0 | 19.5 (-106) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 2160 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | moneyline | away | -3.7 | 3-1 | -405 (-405) | -375 | 1.2 | -385 ($10,000) |  |  | 97% / 98% | 5654 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | total | over | -10 | 5-1 | 43.5 (-110) | 43.5 |  | 44 ($5,000) | -0.5 |  | 32% / 56% | 5654 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |

