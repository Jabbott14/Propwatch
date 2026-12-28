# NFL board

Generated 2026-12-28 05:58 UTC. Upcoming games with a FanDuel line, grouped by how many signals
agree on each market. Every game is listed; nothing is cut. Each call shows that
signal's graded CLOSE record so far, so you can see which ones are earning.

`Pin` is Pinnacle's number and the size it will take — **Gate A, a price floor and
a guide to which book to use. It is not a veto.** `gap` is FanDuel minus Pinnacle in
points. `public` names the ticket majority when it is over 60% — when the line has
moved the other way, `rlm` fires.

This is analysis, not picks.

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
| Mon 20:15 | New York Giants @ Detroit Lions | total | over **SPLIT** | +54.6 | 5-2 | 50.5 (-105) | 48.5 | 2 | 50 ($10,000) | +0.5 |  | 62% / 67% | 27449 | money_delta->under (4-7 fit · 18-16 fwd*); follow_move->over (10-9 fit · 42-21 fwd*); money_level->over (23-19 fit · 46-42 fwd*); sharp_gap->over (21-22 fit · 48-33 fwd*); money_moving->over (15-18 fit · 46-38 fwd*); pin_value->under (12-11 fit · 21-19 fwd*); pin_move->over (14-13 fit · 48-22 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | home **SPLIT** | +2.3 | 4-2 | -320 (-320) | -300 | 1.2 | -293 ($30,000) |  |  | 96% / 95% | 27449 | follow_move->home (17-18 fit · 43-40-1 fwd*); money_level->home (35-7 fit · 60-27-1 fwd*); sharp_gap->away (21-19 fit · 30-51-1 fwd*); money_moving->home (14-19 fit · 38-43-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 31-37 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | home | +2.6 | 5-1 | -6.5 (-112) | -6.5 |  | -7 ($50,000) | +0.5 |  | 63% / 69% | 27449 | money_delta->away (3-14 fit · 17-18-1 fwd*); money_level->home (25-17 fit · 38-47-2 fwd*); sharp_gap->home (17-25 fit · 41-35-2 fwd*); money_moving->home (10-21 fit · 34-47-2 fwd*); pin_value->home (16-3 fit · 18-19 fwd*); pin_move->home (8-10 fit · 29-39-1 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-115) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 27449 | follow_move->over (9-10 fit · 27-31 fwd*); pin_value->under (17-12 fit · 32-30 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-115) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 27449 | pin_value->under (14-12 fit · 31-28 fwd*) |

