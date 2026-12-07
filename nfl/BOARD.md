# NFL board

Generated 2026-12-07 08:52 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Dallas Cowboys @ Seattle Seahawks | spread | home | Pinnacle | -6.5 -> -7 | — | -6.5 | 36% | 1.42 | 5-10 fit · 8-13 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | Pinnacle | 248 -> 243 | — | 260 | 16% | 2.5 | 5-10 fit · 8-13 fwd |
| FanDuel moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | FanDuel | 265 -> 260 | — | 260 | 16% | 2.5 | 6-14 fit · 7-10 fwd |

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

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home | +6.1 | 8-0 | -6.5 (-115) | -6.5 |  | -7 ($50,000) | +0.5 |  | 36% / 51% | 30660 | pre_move->home (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 20-19-1 fwd*); sharp_gap->home (17-25 fit · 16-20-1 fwd*); money_moving->home (10-21 fit · 14-21-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 10-9 fwd); pin_move->home (8-10 fit · 13-20 fwd*); pin_rlm->home (0-2 fit · 2-5 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | +5.2 | 2-1 | 51.5 (-105) | 51.5 |  | 51.5 ($10,000) |  |  | 74% / 75% | 30660 | money_level->over (23-19 fit · 22-19 fwd*); sharp_gap->over (21-22 fit · 21-16 fwd*); money_moving->under (15-18 fit · 21-18 fwd*) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | +0.1 | 1-0 | 29.5 (-108) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 30660 | follow_move->under (9-10 fit · 16-14 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away | -54 | 10-1 | 260 (+260) | 265 | 0.6 | 243 ($30,000) |  | home 84% | 16% / 40% | 30660 | money_delta->away (4-5 fit · 4-5 fwd); follow_move->away (17-18 fit · 17-21 fwd*); rlm->away (4-16 fit · 6-13 fwd); rlm_ratio->away (3-7 fit · 1-6 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-12 fwd*); sharp_gap->away (21-19 fit · 11-26 fwd*); money_moving->away (14-19 fit · 19-19 fwd*); consensus_gap->away (13-30 fit · 15-26 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_rlm->away (2-7 fit · 1-8 fwd) |

