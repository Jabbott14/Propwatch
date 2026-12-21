# NFL board

Generated 2026-12-21 10:35 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | total | under | Pinnacle | 39 -> 37 | — | 36.5 | 18% | 2.11 | 5-10 fit · 14-24 fwd |
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | moneyline | away | Pinnacle | 462 -> 466 | — | 480 | 6% | 2.0 | 5-10 fit · 14-24 fwd |
| FanDuel moved vs public | New England Patriots @ Kansas City Chiefs | total | under | FanDuel | 38.5 -> 36.5 | — | 36.5 | 18% | 2.11 | 6-14 fit · 13-22 fwd |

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
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | under **SPLIT** | +23.2 | 9-2 | 36.5 (-105) | 38.5 | 2 | 37 ($10,000) | +0.5 | over 82% | 18% / 38% | 27838 | money_delta->under (4-7 fit · 11-15 fwd); follow_move->under (10-9 fit · 36-16 fwd*); rlm->under (4-5 fit · 17-10 fwd); rlm_ratio->under (3-1 fit · 6-3 fwd); rlm_quiet->under (3-4 fit · 15-9 fwd); money_level->over (23-19 fit · 42-30 fwd*); sharp_gap->under (21-22 fit · 40-27 fwd*); money_moving->under (15-18 fit · 37-32 fwd*); pin_value->over (12-11 fit · 15-14 fwd); pin_move->under (14-13 fit · 43-17 fwd*); pin_rlm->under (3-1 fit · 6-2 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home | +13.3 | 4-0 | -10.5 (-110) | -10.5 |  | -10.5 ($50,000) |  |  | 56% / 70% | 27838 | money_level->home (25-17 fit · 31-39-1 fwd*); sharp_gap->home (17-25 fit · 33-29-1 fwd*); money_moving->home (10-21 fit · 26-40-1 fwd*); book_lag->home (4-0 fit · 0-1 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | away **SPLIT** | +0.5 | 4-2 | 480 (+480) | 440 | 1.2 | 466 ($20,000) |  |  | 6% / 12% | 27838 | follow_move->home (17-18 fit · 34-34-1 fwd*); money_level->home (35-7 fit · 48-23-1 fwd*); sharp_gap->away (21-19 fit · 24-42-1 fwd*); money_moving->away (14-19 fit · 30-36-1 fwd*); consensus_gap->away (13-30 fit · 25-46-1 fwd*); pin_rlm->away (2-7 fit · 4-15 fwd) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_away | under | +2.5 | 1-1 | 12.5 (-102) | 13.5 | 1 | 13.5 ($2,000) | +1 |  | 0% / 0% | 27838 | follow_move->under (9-7 fit · 23-19 fwd*); pin_value->over (14-12 fit · 24-24 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_home | under | +0 | 1-1 | 23.5 (-104) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 27838 | follow_move->under (9-10 fit · 21-26 fwd*); pin_value->over (17-12 fit · 27-23 fwd*) |

