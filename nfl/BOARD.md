# NFL board

Generated 2026-12-14 21:09 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | Pinnacle | 40.5 -> 37.5 | **+0.5** | 37.5 | 27% | 1.52 | 5-10 fit · 11-19 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away | Pinnacle | 236 -> 216 | — | 225 | 14% | 1.79 | 5-10 fit · 11-19 fwd |
| FanDuel moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | FanDuel | 40.5 -> 37.5 | **+0.5** | 37.5 | 27% | 1.52 | 6-14 fit · 10-17 fwd |
| FanDuel moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away | FanDuel | 235 -> 225 | — | 225 | 14% | 1.79 | 6-14 fit · 10-17 fwd |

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
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | +27.6 | 9-1 | 37.5 (-110) | 40.5 | 3 | 37.5 ($20,000) |  | over 73% | 27% / 41% | 64209 | money_delta->under (4-7 fit · 9-15 fwd); follow_move->under (10-9 fit · 30-12 fwd*); rlm->under (4-5 fit · 14-9 fwd); rlm_ratio->under (3-1 fit · 4-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-23 fwd*); sharp_gap->under (21-22 fit · 29-23 fwd*); money_moving->under (15-18 fit · 29-24 fwd*); pin_move->under (14-13 fit · 34-10 fwd*); pin_rlm->under (3-1 fit · 4-2 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | tt_away | under | +3.6 | 1-1 | 15.5 (-100) | 16.5 | 1 | 16.5 ($3,000) | +1 |  | 0% / 0% | 64209 | follow_move->under (9-7 fit · 18-14 fwd*); pin_value->over (14-12 fit · 15-21 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away | +0.5 | 11-1 | 225 (+225) | 235 | 1 | 216 ($50,000) |  | home 86% | 14% / 25% | 64209 | money_delta->away (4-5 fit · 5-9 fwd); follow_move->away (17-18 fit · 26-27 fwd*); rlm->away (4-16 fit · 9-17 fwd); rlm_ratio->away (3-7 fit · 3-10 fwd); rlm_quiet->away (2-15 fit · 9-15 fwd); money_level->home (35-7 fit · 39-17 fwd*); sharp_gap->away (21-19 fit · 18-33 fwd*); money_moving->away (14-19 fit · 22-30 fwd*); consensus_gap->away (13-30 fit · 20-36 fwd*); pin_value->away (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-25 fwd*); pin_rlm->away (2-7 fit · 3-12 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | -25.4 | 5-3 | 5.5 (-105) | 7 | 1.5 | 6 ($75,000) | -0.5 |  | 43% / 40% | 64209 | money_delta->away (3-14 fit · 9-9 fwd); follow_move->away (16-21 fit · 23-25-1 fwd*); rlm_quiet->away (1-9 fit · 9-13-1 fwd); money_level->home (25-17 fit · 26-28-1 fwd*); sharp_gap->home (17-25 fit · 25-23-1 fwd*); money_moving->away (10-21 fit · 20-30-1 fwd*); pin_value->home (16-3 fit · 11-14 fwd); pin_move->away (8-10 fit · 19-25 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | tt_home | under | +0 | 1-1 | 21.5 (-108) | 23.5 | 2 | 23.5 ($3,000) | +2 |  | 0% / 0% | 64209 | follow_move->under (9-10 fit · 18-20 fwd*); pin_value->over (17-12 fit · 19-17 fwd*) |

