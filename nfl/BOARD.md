# NFL board

Generated 2026-12-07 00:35 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | Pinnacle | 41 -> 36.5 | — | 36.5 | 27% | 1.22 | 5-10 fit · 7-13 fwd |
| FanDuel moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | FanDuel | 265 -> 260 | — | 260 | 15% | 1.93 | 6-14 fit · 6-10 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 36.5 | — | 36.5 | 27% | 1.22 | 6-14 fit · 6-10 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 108 | — | 108 | 31% | 0.81 | 9-32 fit · 23-28-1 fwd |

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
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home **SPLIT** | +34 | 3-2 | -6.5 (-116) | -6.5 |  | -7 ($50,000) | +0.5 |  | 35% / 35% | 24844 | money_level->away (25-17 fit · 20-18-1 fwd*); money_moving->away (10-21 fit · 14-21-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 10-8 fwd); pin_move->home (8-10 fit · 12-20 fwd*) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under | +22.2 | 9-1 | 36.5 (-112) | 40.5 | 4 | 36.5 ($20,000) |  | over 73% | 27% / 33% | 68758 | money_delta->under (4-7 fit · 7-12 fwd); follow_move->under (10-9 fit · 25-6 fwd*); rlm->under (4-5 fit · 13-3 fwd); rlm_ratio->under (3-1 fit · 4-0 fwd); rlm_quiet->under (3-4 fit · 11-3 fwd); money_level->over (23-19 fit · 22-18 fwd*); sharp_gap->under (21-22 fit · 20-16 fwd*); money_moving->under (15-18 fit · 20-18 fwd*); pin_move->under (14-13 fit · 28-6 fwd*); pin_rlm->under (3-1 fit · 4-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | +2.9 | 1-1 | 51.5 (-105) | 51.5 |  | 51.5 ($10,000) |  |  | 76% / 76% | 24844 | money_level->over (23-19 fit · 22-18 fwd*); money_moving->under (15-18 fit · 20-18 fwd*) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 19.5 (-122) | 21.5 | 2 | 22.5 ($5,000) | +3 |  | 0% / 0% | 68758 | follow_move->under (9-7 fit · 16-9 fwd); pin_value->over (14-12 fit · 8-18 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home **SPLIT** | -53.2 | 5-3 | 108 (+108) | 128 | 4.2 | 111 ($75,000) |  | away 69% | 31% / 25% | 68758 | follow_move->home (17-18 fit · 16-21 fwd*); rlm->home (4-16 fit · 5-13 fwd); rlm_quiet->home (2-15 fit · 5-12 fwd); money_level->away (35-7 fit · 29-11 fwd*); sharp_gap->away (21-19 fit · 11-25 fwd*); money_moving->away (14-19 fit · 19-18 fwd*); consensus_gap->home (13-30 fit · 14-26 fwd*); pin_move->home (15-11 fit · 12-20 fwd*) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away **SPLIT** | -86.6 | 6-2 | 260 (+260) | 265 | 0.6 | 256 ($30,000) |  | home 85% | 15% / 29% | 24844 | follow_move->away (17-18 fit · 16-21 fwd*); rlm->away (4-16 fit · 5-13 fwd); rlm_ratio->away (3-7 fit · 1-6 fwd); rlm_quiet->away (2-15 fit · 5-12 fwd); money_level->home (35-7 fit · 29-11 fwd*); sharp_gap->away (21-19 fit · 11-25 fwd*); money_moving->home (14-19 fit · 19-18 fwd*); consensus_gap->away (13-30 fit · 14-26 fwd*) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | -4.6 | 1-0 | 29.5 (-102) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 24844 | follow_move->under (9-10 fit · 15-14 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 17.5 (-125) | 19.5 | 2 | 19.5 ($5,000) | +2 |  | 0% / 0% | 68758 | follow_move->under (9-10 fit · 15-14 fwd); pin_value->over (17-12 fit · 14-14 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -45.8 | 5-1 | 2.5 (-116) | 3 | 0.5 | 2.5 ($100,000) |  |  | 45% / 47% | 68758 | follow_move->home (16-21 fit · 15-21-1 fwd*); money_level->away (25-17 fit · 20-18-1 fwd*); sharp_gap->home (17-25 fit · 15-20-1 fwd*); money_moving->home (10-21 fit · 14-21-1 fwd*); consensus_gap->home (5-3 fit · 4-4-1 fwd); pin_move->home (8-10 fit · 12-20 fwd*) |

