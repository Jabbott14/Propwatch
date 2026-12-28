# NFL board

Generated 2026-12-28 00:57 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 150 | — | 156 | 10% | 1.6 | 5-10 fit · 21-27 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | FanDuel | 166 -> 156 | — | 156 | 10% | 1.6 | 6-14 fit · 18-24 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 240 | — | 240 | 3% | 1.67 | 6-14 fit · 18-24 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 38% | 0.84 | 9-32 fit · 44-51-2 fwd |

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
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over | +60.5 | 5-0 | 56.5 (-110) | 54.5 | 2 | 56.5 ($30,000) |  |  | 65% / 77% | 107552 | follow_move->over (10-9 fit · 42-20 fwd*); money_level->over (23-19 fit · 46-41 fwd*); sharp_gap->over (21-22 fit · 48-32 fwd*); money_moving->over (15-18 fit · 46-37 fwd*); pin_move->over (14-13 fit · 48-21 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +60.5 | 5-1 | 50.5 (-105) | 48.5 | 2 | 50 ($10,000) | +0.5 |  | 63% / 71% | 23981 | follow_move->over (10-9 fit · 42-20 fwd*); money_level->over (23-19 fit · 46-41 fwd*); sharp_gap->over (21-22 fit · 48-32 fwd*); money_moving->over (15-18 fit · 46-37 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->over (14-13 fit · 48-21 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home **SPLIT** | +3.7 | 3-2 | 3.5 (-120) | 3.5 |  | 3 ($100,000) | +0.5 |  | 40% / 46% | 107552 | money_level->away (25-17 fit · 38-46-2 fwd*); sharp_gap->home (17-25 fit · 41-34-2 fwd*); money_moving->away (10-21 fit · 33-47-2 fwd*); pin_value->home (16-3 fit · 18-19 fwd*); pin_move->home (8-10 fit · 29-38-1 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_away | over | +3.6 | 1-1 | 30.5 (-108) | 29.5 | 1 | 29.5 ($3,000) | +1 |  | 0% / 0% | 107552 | follow_move->over (9-7 fit · 29-23 fwd*); pin_value->under (14-12 fit · 30-28 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home **SPLIT** | -1.8 | 7-2 | 156 (+156) | 166 | 1.5 | 150 ($100,000) |  | away 90% | 10% / 16% | 107552 | follow_move->home (17-18 fit · 43-39-1 fwd*); rlm->home (4-16 fit · 11-23 fwd*); rlm_ratio->home (3-7 fit · 5-13 fwd); rlm_quiet->home (2-15 fit · 10-21 fwd*); money_level->away (35-7 fit · 59-27-1 fwd*); sharp_gap->home (21-19 fit · 30-50-1 fwd*); money_moving->away (14-19 fit · 38-42-1 fwd*); pin_move->home (15-11 fit · 31-36 fwd*); pin_rlm->home (2-7 fit · 8-17 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | -1.8 | 5-2 | 240 (+240) | 250 | 0.3 | 234 ($30,000) |  | home 97% | 3% / 5% | 23981 | follow_move->away (17-18 fit · 43-39-1 fwd*); rlm->away (4-16 fit · 11-23 fwd*); rlm_ratio->away (3-7 fit · 5-13 fwd); rlm_quiet->away (2-15 fit · 10-21 fwd*); money_level->home (35-7 fit · 59-27-1 fwd*); sharp_gap->away (21-19 fit · 30-50-1 fwd*); money_moving->home (14-19 fit · 38-42-1 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -3.7 | 5-4 | 5.5 (+100) | 6.5 | 1 | 6 ($50,000) | -0.5 | home 62% | 38% / 32% | 23981 | money_delta->away (3-14 fit · 17-18-1 fwd*); follow_move->away (16-21 fit · 31-35-2 fwd*); rlm->away (1-11 fit · 11-17-2 fwd); rlm_quiet->away (1-9 fit · 11-17-2 fwd); money_level->home (25-17 fit · 38-46-2 fwd*); sharp_gap->home (17-25 fit · 41-34-2 fwd*); money_moving->home (10-21 fit · 33-47-2 fwd*); pin_value->home (16-3 fit · 18-19 fwd*); pin_move->away (8-10 fit · 29-38-1 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 26.5 (-125) | 24.5 | 2 | 24.5 ($3,000) | +2 |  | 0% / 0% | 107552 | follow_move->over (9-10 fit · 27-30 fwd*); pin_value->under (17-12 fit · 31-30 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-106) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 23981 | follow_move->over (9-10 fit · 27-30 fwd*); pin_value->under (17-12 fit · 31-30 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 23981 | pin_value->under (14-12 fit · 30-28 fwd*) |

