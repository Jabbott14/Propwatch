# NFL board

Generated 2026-12-13 19:42 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Los Angeles Chargers @ Las Vegas Raiders | spread | away | Pinnacle | 3.5 -> 3 | **+0.5** | 2.5 | 28% | 1.36 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | Pinnacle | 167 -> 139 | **+2.3** | 130 | 8% | 3.25 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | Pinnacle | 40.5 -> 38 | — | 39.5 | 25% | 1.4 | 5-10 fit · 7-16 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away | Pinnacle | 236 -> 234 | — | 250 | 10% | 1.7 | 5-10 fit · 7-16 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Las Vegas Raiders | spread | away | FanDuel | 4 -> 2.5 | **+0.5** | 2.5 | 28% | 1.36 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | FanDuel | 148 -> 130 | **+2.3** | 130 | 8% | 3.25 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | FanDuel | 40.5 -> 39.5 | — | 39.5 | 25% | 1.4 | 6-14 fit · 6-12 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | total | under | FanDuel | 44.5 -> 43.5 | — | 43.5 | 39% | 0.87 | 9-32 fit · 25-30-1 fwd |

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
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | total | under **SPLIT** | +54.9 | 4-3 | 43.5 (-110) | 44.5 | 1 | 43.5 ($20,000) |  | over 61% | 39% / 34% | 52102 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->over (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | spread | home **SPLIT** | +28.3 | 4-3 | -7.5 (-100) | -7 | 0.5 | -10 ($100,000) | +2.5 |  | 49% / 45% | 51259 | follow_move->home (16-21 fit · 17-21-1 fwd*); money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*); consensus_gap->home (5-3 fit · 4-6-1 fwd); pin_value->home (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 14-21 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | +35.1 | 10-1 | 39.5 (-120) | 40.5 | 1 | 38 ($10,000) | -1.5 | over 75% | 25% / 35% | 22158 | money_delta->under (4-7 fit · 9-12 fwd); follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*); pin_rlm->under (3-1 fit · 4-1 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | total | over | +33.9 | 5-0 | 49.5 (-110) | 49.5 |  | 51 ($20,000) | -1.5 |  | 64% / 70% | 58453 | money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->over (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | moneyline | away **SPLIT** | +1.2 | 4-3 | 230 (+230) | 220 | 0.7 | 209 ($75,000) **retraced +2.7** |  |  | 5% / 7% | 59196 | follow_move->home (17-18 fit · 18-22 fwd*); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->home (15-11 fit · 13-21 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away **SPLIT** | +1.2 | 4-3 | 250 (+250) | 235 | 1.3 | 234 ($30,000) |  |  | 10% / 17% | 22158 | follow_move->home (17-18 fit · 18-22 fwd*); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_rlm->away (2-7 fit · 1-10 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | +3 | 10-1 | 130 (+130) | 148 | 3.1 | 139 ($75,000) **retraced +2.3** |  | home 92% | 8% / 26% | 52102 | money_delta->away (4-5 fit · 4-7 fwd); follow_move->away (17-18 fit · 18-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-10 fwd) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | total | under | +0.7 | 4-1 | 40.5 (-112) | 40.5 |  | 40.5 ($20,000) **retraced +1** |  |  | 26% / 37% | 51259 | money_delta->under (4-7 fit · 9-12 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->under (21-22 fit · 21-18 fwd*); money_moving->under (15-18 fit · 21-20 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | tt_away | under | +0.3 | 1-0 | 20.5 (-115) | 20.5 |  | 19.5 ($3,000) | -1 |  | 0% / 0% | 52102 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | tt_away | over | +0.3 | 1-0 | 20.5 (+102) | 20.5 |  | 21.5 ($3,000) | -1 |  | 0% / 0% | 59196 | pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_away | over | +0.3 | 1-0 | 25.5 (-120) | 25.5 |  | 26.5 ($3,000) | -1 |  | 0% / 0% | 58453 | pin_value->over (14-12 fit · 8-19 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | spread | home **SPLIT** | +0 | 2-2 | 2.5 (-106) | 2.5 |  | 2.5 ($100,000) |  |  | 39% / 37% | 58453 | money_delta->home (3-14 fit · 6-7 fwd); money_level->away (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | +0 | 4-2 | 6.5 (-108) | 7 | 0.5 | 6.5 ($50,000) |  |  | 44% / 36% | 22158 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->away (16-21 fit · 17-21-1 fwd*); rlm_quiet->away (1-9 fit · 6-11-1 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | moneyline | home **SPLIT** | -1.2 | 5-2 | -355 (-355) | -330 | 1.3 | -429 ($75,000) |  |  | 93% / 84% | 51259 | follow_move->home (17-18 fit · 18-22 fwd*); money_level->home (35-7 fit · 30-13 fwd*); sharp_gap->away (21-19 fit · 11-28 fwd*); money_moving->home (14-19 fit · 19-21 fwd*); consensus_gap->away (13-30 fit · 15-28 fwd*); pin_value->home (2-7 fit · 4-10 fwd); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | moneyline | away **SPLIT** | -1.2 | 3-2 | -144 (-144) | -142 | 0.4 | -144 ($75,000) **retraced +1.8** |  |  | 87% / 85% | 58453 | follow_move->away (17-18 fit · 18-22 fwd*); money_level->away (35-7 fit · 30-13 fwd*); sharp_gap->home (21-19 fit · 11-28 fwd*); money_moving->away (14-19 fit · 19-21 fwd*); consensus_gap->home (13-30 fit · 15-28 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | spread | away **SPLIT** | -24.9 | 9-2 | 2.5 (-100) | 4 | 1.5 | 3 ($100,000) | -0.5 | home 72% | 28% / 38% | 52102 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->away (16-21 fit · 17-21-1 fwd*); rlm->away (1-11 fit · 6-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); rlm_quiet->away (1-9 fit · 6-11-1 fwd); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 15-22-1 fwd*); pin_value->home (16-3 fit · 10-10 fwd); pin_move->away (8-10 fit · 14-21 fwd*); pin_rlm->away (0-2 fit · 2-5 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | spread | home **SPLIT** | -28.3 | 5-2 | -6.5 (-100) | -4 | 2.5 | -5.5 ($100,000) **retraced +1** | -1 |  | 63% / 64% | 59196 | follow_move->home (16-21 fit · 17-21-1 fwd*); money_level->home (25-17 fit · 20-21-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 15-22-1 fwd*); consensus_gap->away (5-3 fit · 4-6-1 fwd); pin_value->away (16-3 fit · 10-10 fwd); pin_move->home (8-10 fit · 14-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | tt_home | over | +0 | 1-1 | 24.5 (-104) | 23.5 | 1 | 23.5 ($3,000) | +1 |  | 0% / 0% | 51259 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 22.5 (+102) | 23.5 | 1 | 23.5 ($3,000) | +1 |  | 0% / 0% | 22158 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | total | over | -27.3 | 3-1 | 46.5 (-112) | 46.5 |  | 46.5 ($20,000) |  |  | 75% / 79% | 59196 | money_level->over (23-19 fit · 23-20 fwd*); sharp_gap->over (21-22 fit · 21-18 fwd*); money_moving->over (15-18 fit · 21-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*) |

