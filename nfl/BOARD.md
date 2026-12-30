# NFL board

Generated 2026-12-30 14:27 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Cincinnati Bengals | total | over | Pinnacle | 50.5 -> 51.5 | — | 51.5 | 26% | 2.19 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Denver Broncos @ New England Patriots | spread | home | Pinnacle | 3.5 -> 3 | — | 3 | 34% | 1.56 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Houston Texans @ Green Bay Packers | spread | away | Pinnacle | 4.5 -> 3.5 | — | 3.5 | 33% | 1.58 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Cleveland Browns | total | over | Pinnacle | 40 -> 41 | — | 40.5 | 37% | 1.49 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Cleveland Browns | moneyline | away | Pinnacle | 227 -> 191 | — | 210 | 4% | 1.25 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Philadelphia Eagles @ San Francisco 49ers | moneyline | away | Pinnacle | 1027 -> 991 | — | 1100 | 2% | 9.0 | 5-10 fit · 21-29 fwd |
| PINNACLE moved vs public | Washington Commanders @ Jacksonville Jaguars | moneyline | away | Pinnacle | 266 -> 253 | **+1** | 245 | 6% | 2.0 | 5-10 fit · 21-29 fwd |
| FanDuel moved vs public | Buffalo Bills @ Miami Dolphins | moneyline | home | FanDuel | 980 -> 900 | — | 900 | 3% | 3.33 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Denver Broncos @ New England Patriots | spread | home | FanDuel | 4.5 -> 3 | — | 3 | 34% | 1.56 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Cleveland Browns | total | over | FanDuel | 39.5 -> 40.5 | — | 40.5 | 37% | 1.49 | 6-14 fit · 18-26 fwd |
| FanDuel moved vs public | New York Giants @ Dallas Cowboys | total | over | FanDuel | 52.5 -> 53.5 | — | 53.5 | 23% | 1.43 | 6-14 fit · 18-26 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New England Patriots | moneyline | home | FanDuel | 140 -> 132 | — | 132 | 12% | 1.17 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Chicago Bears | spread | home | FanDuel | -3.5 -> -4.5 | — | -4.5 | 20% | 0.9 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Kansas City Chiefs @ Los Angeles Chargers | spread | home | FanDuel | 8.5 -> 7.5 | **+0.5** | 7.5 | 19% | 0.89 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home | FanDuel | 172 -> 168 | — | 168 | 11% | 0.82 | 9-32 fit · 44-53-2 fwd |
| line moved off the public (no ratio test) | New York Giants @ Dallas Cowboys | spread | home | FanDuel | -3 -> -3.5 | — | -3.5 | 36% | 1.06 | 9-32 fit · 44-53-2 fwd |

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
| Sun 13:00 | New York Giants @ Dallas Cowboys | total | over **SPLIT** | +60.5 | 5-2 | 53.5 (-110) | 52.5 | 1 | 53.5 ($3,000) |  | under 77% | 23% / 33% | 4200 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); rlm_quiet->over (3-4 fit · 20-10 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | total | under **SPLIT** | +30.4 | 4-2 | 43.5 (+100) | 43.5 |  | 44 ($3,000) | +0.5 |  | 55% / 64% | 3412 | money_delta->over (4-7 fit · 19-16 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | total | under | +46 | 4-1 | 49.5 (-110) | 50.5 | 1 | 49.5 ($3,000) |  |  | 50% / 59% | 4685 | follow_move->under (10-9 fit · 42-22 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | total | under | +32.4 | 5-0 | 42.5 (-115) | 42.5 |  | 41.5 ($3,000) | -1 |  | 63% / 70% | 2862 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | total | over | +29 | 7-0 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 26% / 57% | 11011 | money_delta->over (4-7 fit · 19-16 fwd*); pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_move->over (14-13 fit · 48-23 fwd*); pin_rlm->over (3-1 fit · 9-3 fwd) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | total | over | +27 | 8-1 | 40.5 (-116) | 39.5 | 1 | 41 ($3,000) | -0.5 | under 63% | 37% / 55% | 4685 | follow_move->over (10-9 fit · 42-22 fwd*); rlm->over (4-5 fit · 22-11 fwd*); rlm_ratio->over (3-1 fit · 10-4 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->over (14-13 fit · 48-23 fwd*); pin_rlm->over (3-1 fit · 9-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Minnesota Vikings @ New York Jets | total | under **SPLIT** | +14.4 | 3-2 | 37.5 (-108) | 37.5 |  | 37.5 ($3,000) |  |  | 62% / 52% | 4150 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | total | over | +11.2 | 4-1 | 44.5 (-105) | 44.5 |  | 45 ($3,000) | -0.5 |  | 30% / 49% | 1933 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | total | under | +11.2 | 4-0 | 38.5 (-115) | 38.5 |  | 38.5 ($3,000) |  |  | 38% / 51% | 3291 | pre_move->under (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | total | over | +11.2 | 3-1 | 46.5 (-108) | 46.5 |  | 46.5 ($3,000) |  |  | 22% / 29% | 2382 | pre_move->over (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | total | under | +11.2 | 3-0 | 38.5 (-105) | 38.5 |  | 38.5 ($3,000) |  |  | 67% / 74% | 6896 | money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | spread | away **SPLIT** | +6 | 3-2 | 17.5 (-120) | 3 | 14.5 | 17.5 ($20,000) |  |  | 34% / 42% | 2852 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); consensus_gap->away (5-3 fit · 8-10-1 fwd) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | moneyline | away **SPLIT** | +4.3 | 4-2 | 200 (+200) | 184 | 2.3 | 202 ($10,000) |  |  | 23% / 52% | 4685 | money_delta->away (4-5 fit · 11-18 fwd); follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | moneyline | away **SPLIT** | +3.7 | 5-2 | 1100 (+1100) | 1100 |  | 991 ($10,000) |  |  | 2% / 18% | 2852 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | spread | away **SPLIT** | +2.6 | 3-2 | -4.5 (-110) | -4.5 |  | -4.5 ($20,000) |  |  | 57% / 70% | 4150 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | spread | home **SPLIT** | +2.6 | 5-2 | -3.5 (-105) | -3 | 0.5 | -3 ($10,000) | -0.5 | away 64% | 36% / 38% | 4200 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->away (16-3 fit · 18-19-1 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | moneyline | home **SPLIT** | +2.5 | 3-3 | -670 (-670) | -460 | 4.9 | -526 ($10,000) |  |  | 95% / 93% | 11011 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | total | over **SPLIT** | +2.3 | 4-4 | 40.5 (-110) | 39.5 | 1 | 41 ($3,000) | -0.5 |  | 42% / 37% | 2852 | money_delta->over (4-7 fit · 19-16 fwd*); follow_move->over (10-9 fit · 42-22 fwd*); rlm_quiet->over (3-4 fit · 20-10 fwd*); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | total | over | +6.8 | 3-1 | 40.5 (-110) | 40.5 |  | 40.5 ($3,000) |  |  | 33% / 65% | 2362 | pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->under (15-18 fit · 46-39 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | total | under | +6.8 | 3-1 | 45.5 (-116) | 45.5 |  | 45.5 ($3,000) |  |  | 39% / 51% | 4245 | pre_move->under (1-2 fit · 1-0 fwd); money_level->under (23-19 fit · 46-43 fwd*); sharp_gap->under (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | moneyline | away | +3.7 | 6-1 | 245 (+245) | 245 |  | 253 ($10,000) **retraced +1** |  |  | 6% / 12% | 5392 | pre_move->away (1-3 fit · 1-3 fwd); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 20:20 | Denver Broncos @ New England Patriots | spread | home | +3.4 | 9-0 | 3 (-115) | 4.5 | 1.5 | 3 ($20,000) |  | away 66% | 34% / 53% | 6896 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_ratio->home (0-6 fit · 3-8 fwd); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); consensus_gap->home (5-3 fit · 8-10-1 fwd); pin_move->home (8-10 fit · 29-39-2 fwd*); pin_rlm->home (0-2 fit · 4-8 fwd) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | spread | home | +2.6 | 5-1 | -10.5 (-112) | -8.5 | 2 | -11 ($20,000) | +0.5 |  | 64% / 71% | 11011 | follow_move->home (16-21 fit · 31-36-3 fwd*); money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | spread | home | +2.6 | 2-1 | -4.5 (-116) | -4.5 |  | -4.5 ($20,000) |  |  | 73% / 74% | 4685 | money_level->home (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | spread | away | +2.6 | 3-0 | -3.5 (-115) | -3.5 |  | -3.5 ($20,000) |  |  | 72% / 79% | 2362 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | spread | away | +2.6 | 2-1 | -3.5 (-105) | -3.5 |  | -3.5 ($20,000) |  |  | 50% / 59% | 4245 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | spread | away | +2.6 | 2-1 | -5.5 (-120) | -5.5 |  | -5.5 ($10,000) |  |  | 78% / 82% | 2382 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | moneyline | away | +2.5 | 3-1 | -215 (-215) | -215 |  | -211 ($10,000) **retraced +1** |  |  | 88% / 90% | 4150 | money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | moneyline | home | +2.5 | 4-1 | -172 (-172) | -164 | 1.1 | -182 ($5,000) |  |  | 66% / 63% | 4200 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | moneyline | away | +2.5 | 4-1 | -168 (-168) | -164 | 0.7 | -164 ($10,000) |  |  | 79% / 88% | 1933 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | moneyline | away | +2.5 | 5-0 | -132 (-132) | -126 | 0.9 | -129 ($10,000) |  |  | 77% / 89% | 3291 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | moneyline | away | +2.5 | 5-0 | -186 (-186) | -174 | 1.6 | -191 ($10,000) |  |  | 85% / 89% | 4245 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | moneyline | away | +2.5 | 4-0 | -280 (-280) | -275 | 0.5 | -262 ($5,000) |  |  | 94% / 96% | 2382 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | moneyline | home | +2.5 | 3-1 | -198 (-198) | -198 |  | -183 ($10,000) |  |  | 93% / 95% | 2862 | money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_away | under | +2.2 | 1-1 | 17.5 (-111) | 19.5 | 2 | 19.5 ($2,000) | +2 |  | 0% / 0% | 5392 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_away | over | +2.2 | 1-1 | 17.5 (-106) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 4685 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->under (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_away | under | +2.2 | 1-0 | 24.5 (-111) | 25.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 4200 | follow_move->under (9-7 fit · 29-24 fwd*) |
| Sun 13:00 | Seattle Seahawks @ Carolina Panthers | tt_away | over | +2.2 | 1-0 | 24.5 (-104) | 23.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 4245 | follow_move->over (9-7 fit · 29-24 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | tt_away | under | +2.2 | 1-1 | 21.5 (-108) | 23.5 | 2 | 22.5 ($2,000) | +1 |  | 0% / 0% | 4685 | follow_move->under (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_away | over | +2.2 | 2-0 | 11.5 (-113) | 10.5 | 1 | 13.5 ($2,000) | -2 |  | 0% / 0% | 2852 | follow_move->over (9-7 fit · 29-24 fwd*); pin_value->over (14-12 fit · 32-28 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | moneyline | away **SPLIT** | -2.5 | 4-2 | 210 (+210) | 205 | 0.4 | 191 ($10,000) |  |  | 4% / 5% | 4685 | follow_move->home (17-18 fit · 44-40-1 fwd*); money_level->home (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->away (15-11 fit · 32-37 fwd*); pin_rlm->away (2-7 fit · 8-18 fwd) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | moneyline | home **SPLIT** | -2.5 | 6-2 | 900 (+900) | 980 | 0.7 | 1092 ($5,000) |  | away 97% | 3% / 10% | 3412 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_ratio->home (3-7 fit · 5-14 fwd); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); money_moving->home (14-19 fit · 39-43-1 fwd*); pin_move->away (15-11 fit · 32-37 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -2.5 | 3-3 | 168 (+168) | 172 | 0.5 | 171 ($10,000) |  | away 89% | 11% / 9% | 2362 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); money_moving->away (14-19 fit · 39-43-1 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | spread | home **SPLIT** | -2.6 | 3-3 | -6.5 (-110) | -7.5 | 1 | -7 ($20,000) | +0.5 |  | 49% / 43% | 5392 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | spread | home **SPLIT** | -2.6 | 6-2 | 7.5 (-115) | 8.5 | 1 | 7 ($20,000) | +0.5 | away 81% | 19% / 17% | 7073 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | New Orleans Saints @ Atlanta Falcons | spread | away **SPLIT** | -2.6 | 2-2 | -3 (-110) | -3 |  | -2.5 ($20,000) | -0.5 |  | 67% / 63% | 1933 | money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->home (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | spread | home **SPLIT** | -2.6 | 3-3 | 17.5 (-120) | 17.5 |  | 17 ($10,000) | +0.5 |  | 30% / 24% | 3412 | money_delta->home (3-14 fit · 17-18-2 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | spread | home **SPLIT** | -2.6 | 4-3 | 2.5 (-112) | 1.5 | 1 | 1 ($20,000) | +1.5 |  | 44% / 34% | 3291 | money_delta->home (3-14 fit · 17-18-2 fwd*); follow_move->away (16-21 fit · 31-36-3 fwd*); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 16:25 | Detroit Lions @ Chicago Bears | spread | home **SPLIT** | -2.6 | 6-2 | -4.5 (-120) | -3.5 | 1 | -5.5 ($20,000) | +1 | away 80% | 20% / 18% | 4685 | follow_move->home (16-21 fit · 31-36-3 fwd*); rlm->home (1-11 fit · 11-18-2 fwd); rlm_quiet->home (1-9 fit · 11-17-2 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->home (10-21 fit · 34-47-3 fwd*); pin_value->home (16-3 fit · 18-19-1 fwd*); pin_move->home (8-10 fit · 29-39-2 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | moneyline | home **SPLIT** | -8.7 | 5-2 | 132 (+132) | 140 | 1.4 | 134 ($10,000) |  | away 88% | 12% / 14% | 6896 | follow_move->home (17-18 fit · 44-40-1 fwd*); rlm->home (4-16 fit · 11-24 fwd*); rlm_quiet->home (2-15 fit · 10-22 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->home (21-19 fit · 30-52-1 fwd*); consensus_gap->away (13-30 fit · 26-46-1 fwd*); pin_move->home (15-11 fit · 32-37 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | total | over **SPLIT** | -26 | 4-2 | 43.5 (-112) | 45.5 | 2 | 44 ($5,000) | -0.5 |  | 35% / 50% | 5392 | money_delta->over (4-7 fit · 19-16 fwd*); follow_move->under (10-9 fit · 42-22 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |
| Thu 20:15 | Baltimore Ravens @ Cincinnati Bengals | tt_home | over | +0 | 1-1 | 32.5 (-111) | 30.5 | 2 | 28.5 ($2,000) | +4 |  | 0% / 0% | 11011 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->under (17-12 fit · 33-30 fwd*) |
| Sat 16:30 | Washington Commanders @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 25.5 (-113) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 5392 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_home | over | +0 | 1-0 | 17.5 (-100) | 17.5 |  | 18.5 ($2,000) | -1 |  | 0% / 0% | 7073 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | tt_away | over | +0 | 1-0 | 26.5 (-111) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 7073 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Cleveland Browns | tt_home | over | +0 | 1-0 | 23.5 (-111) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 4685 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_home | over | +0 | 1-0 | 16.5 (-111) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 4150 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Minnesota Vikings @ New York Jets | tt_away | over | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 4150 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | New York Giants @ Dallas Cowboys | tt_home | over | +0 | 1-0 | 28.5 (-108) | 27.5 | 1 | 28.5 ($2,000) |  |  | 0% / 0% | 4200 | follow_move->over (9-10 fit · 27-32 fwd*) |
| Sun 13:00 | Buffalo Bills @ Miami Dolphins | tt_home | over | +0 | 1-0 | 13.5 (-100) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 3412 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 13:00 | Pittsburgh Steelers @ Tennessee Titans | tt_away | over | +0 | 1-0 | 19.5 (-120) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 3291 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sun 13:00 | Los Angeles Rams @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-0 | 18.5 (-115) | 18.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 2362 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 16:05 | Las Vegas Raiders @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 19.5 (+102) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 2382 | follow_move->under (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 16:25 | Philadelphia Eagles @ San Francisco 49ers | tt_home | over | +0 | 1-0 | 28.5 (-118) | 28.5 |  | 31.5 ($2,000) | -3 |  | 0% / 0% | 2852 | pin_value->over (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_home | under | +0 | 1-0 | 17.5 (-111) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 6896 | pin_value->under (17-12 fit · 33-30 fwd*) |
| Sun 20:20 | Denver Broncos @ New England Patriots | tt_away | over | +0 | 1-0 | 20.5 (-111) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 6896 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | spread | away | +0 | 7-0 | 3.5 (-110) | 3.5 |  | 3.5 ($20,000) |  |  | 33% / 52% | 2862 | money_delta->away (3-14 fit · 17-18-2 fwd*); pre_move->away (1-3 fit · 3-0 fwd); money_level->away (25-17 fit · 38-47-3 fwd*); sharp_gap->away (17-25 fit · 41-35-3 fwd*); money_moving->away (10-21 fit · 34-47-3 fwd*); pin_move->away (8-10 fit · 29-39-2 fwd*); pin_rlm->away (0-2 fit · 4-8 fwd) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_home | over | +0 | 2-0 | 23.5 (-100) | 22.5 | 1 | 24.5 ($2,000) | -1 |  | 0% / 0% | 2862 | follow_move->over (9-10 fit · 27-32 fwd*); pin_value->over (17-12 fit · 33-30 fwd*) |
| Mon 20:15 | Houston Texans @ Green Bay Packers | tt_away | over | +0 | 1-0 | 19.5 (-106) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 2862 | pin_value->over (14-12 fit · 32-28 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | moneyline | away | -3.7 | 3-1 | -405 (-405) | -375 | 1.2 | -385 ($10,000) |  |  | 97% / 98% | 7073 | follow_move->away (17-18 fit · 44-40-1 fwd*); money_level->away (35-7 fit · 61-27-1 fwd*); sharp_gap->away (21-19 fit · 30-52-1 fwd*); consensus_gap->home (13-30 fit · 26-46-1 fwd*) |
| Sat 20:00 | Kansas City Chiefs @ Los Angeles Chargers | total | over | -8 | 6-1 | 43.5 (-110) | 43.5 |  | 44 ($5,000) | -0.5 |  | 34% / 60% | 7073 | money_delta->over (4-7 fit · 19-16 fwd*); pre_move->over (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 46-43 fwd*); sharp_gap->over (21-22 fit · 48-34 fwd*); money_moving->over (15-18 fit · 46-39 fwd*); pin_value->over (12-11 fit · 21-19 fwd*); pin_move->under (14-13 fit · 48-23 fwd*) |

