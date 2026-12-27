# NFL board

Generated 2026-12-27 20:00 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 159 | — | 152 | 9% | 1.44 | 5-10 fit · 18-27 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 129 | — | 124 | 17% | 2.24 | 5-10 fit · 18-27 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | FanDuel | 166 -> 152 | — | 152 | 9% | 1.44 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 240 | — | 240 | 3% | 1.67 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | FanDuel | 144 -> 124 | — | 124 | 17% | 2.24 | 6-14 fit · 15-24 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 39% | 0.87 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 27% | 1.0 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 126 | **+2.1** | 126 | 16% | 0.94 | 9-32 fit · 41-50-1 fwd |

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
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | +29.6 | 4-2 | 47.5 (-116) | 48.5 | 1 | 47 ($30,000) | -0.5 | over 73% | 27% / 27% | 80284 | follow_move->under (10-9 fit · 39-19 fwd*); rlm->under (4-5 fit · 20-11 fwd*); rlm_quiet->under (3-4 fit · 18-10 fwd); money_level->over (23-19 fit · 44-35 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->under (12-11 fit · 20-14 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over | +59.1 | 4-0 | 56.5 (-112) | 54.5 | 2 | 56.5 ($30,000) |  |  | 67% / 77% | 61705 | follow_move->over (10-9 fit · 39-19 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +56.9 | 5-1 | 50.5 (-105) | 48.5 | 2 | 50 ($10,000) | +0.5 |  | 65% / 71% | 21325 | follow_move->over (10-9 fit · 39-19 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->under (12-11 fit · 20-14 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +12.1 | 2-1 | 51.5 (-115) | 51.5 |  | 51.5 ($30,000) |  |  | 63% / 74% | 76462 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_away | over | +5.9 | 1-1 | 25.5 (-111) | 24.5 | 1 | 24.5 ($3,000) | +1 |  | 0% / 0% | 76462 | follow_move->over (9-7 fit · 27-20 fwd*); pin_value->under (14-12 fit · 27-27 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +5.9 | 1-0 | 24.5 (-122) | 25.5 | 1 | 24.5 ($3,000) |  |  | 0% / 0% | 80284 | follow_move->under (9-7 fit · 27-20 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_away | over | +5.9 | 1-1 | 30.5 (-113) | 29.5 | 1 | 29.5 ($3,000) | +1 |  | 0% / 0% | 61705 | follow_move->over (9-7 fit · 27-20 fwd*); pin_value->under (14-12 fit · 27-27 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | away | +2.1 | 3-0 | 2.5 (+100) | 2.5 |  | 2.5 ($100,000) |  |  | 49% / 50% | 76462 | money_delta->away (3-14 fit · 15-15 fwd*); sharp_gap->away (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home | +2.1 | 6-0 | 2.5 (-110) | 3 | 0.5 | 2.5 ($100,000) |  |  | 48% / 54% | 80284 | money_delta->home (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); money_level->home (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_move->home (8-10 fit · 25-37 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home | +2.1 | 3-1 | 3.5 (-120) | 3.5 |  | 3.5 ($100,000) |  |  | 43% / 53% | 61705 | pre_move->home (1-3 fit · 2-0 fwd); money_level->home (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | +1.3 | 9-1 | 124 (+124) | 144 | 3.7 | 129 ($100,000) |  | away 83% | 17% / 38% | 80284 | money_delta->home (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*); pin_rlm->home (2-7 fit · 6-17 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | away **SPLIT** | -0.5 | 4-3 | 126 (+126) | 132 | 1.3 | 130 ($100,000) **retraced +2.1** |  | home 84% | 16% / 15% | 76462 | follow_move->away (17-18 fit · 37-38-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home **SPLIT** | -0.5 | 7-2 | 152 (+152) | 166 | 2.1 | 159 ($100,000) |  | away 91% | 9% / 13% | 61705 | follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*); pin_rlm->home (2-7 fit · 6-17 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | -0.5 | 6-2 | 240 (+240) | 250 | 0.3 | 228 ($30,000) |  | home 97% | 3% / 5% | 21325 | follow_move->away (17-18 fit · 37-38-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -2.1 | 5-4 | 5.5 (+100) | 6.5 | 1 | 6 ($50,000) | -0.5 | home 61% | 39% / 34% | 21325 | money_delta->away (3-14 fit · 15-15 fwd*); follow_move->away (16-21 fit · 28-35-1 fwd*); rlm->away (1-11 fit · 11-17-1 fwd); rlm_quiet->away (1-9 fit · 11-17-1 fwd); money_level->home (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_value->home (16-3 fit · 18-18 fwd*); pin_move->away (8-10 fit · 25-37 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-108) | 26.5 | 1 | 27.5 ($3,000) |  |  | 0% / 0% | 76462 | follow_move->over (9-10 fit · 23-28 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | over | +0 | 1-1 | 23.5 (-100) | 22.5 | 1 | 21.5 ($3,000) | +2 |  | 0% / 0% | 80284 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 26.5 (-128) | 24.5 | 2 | 24.5 ($3,000) | +2 |  | 0% / 0% | 61705 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-106) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 21325 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 21325 | pin_value->under (14-12 fit · 27-27 fwd*) |

