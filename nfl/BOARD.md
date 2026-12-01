# NFL board

Generated 2026-12-01 00:01 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| line moved off the public (no ratio test) | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | FanDuel | -2.5 -> -3.5 | — | -3.5 | 36% | 1.17 | 9-32 fit · 14-21-1 fwd |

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

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | moneyline | away **SPLIT** | -7 | 5-2 | 160 (+160) | 126 | 5.8 | 162 ($75,000) **retraced +1.7** |  |  | 32% / 62% | 99924 | money_delta->away (4-5 fit · 2-3 fwd); follow_move->home (17-18 fit · 8-16 fwd); money_level->away (35-7 fit · 20-7 fwd); sharp_gap->away (21-19 fit · 6-18 fwd); money_moving->away (14-19 fit · 13-12 fwd); consensus_gap->away (13-30 fit · 8-19 fwd); pin_move->home (15-11 fit · 7-15 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | total | under **SPLIT** | -9.3 | 2-2 | 43.5 (-110) | 43.5 |  | 43.5 ($20,000) |  |  | 26% / 28% | 99924 | money_delta->under (4-7 fit · 4-6 fwd); money_level->over (23-19 fit · 14-13 fwd); sharp_gap->under (21-22 fit · 13-10 fwd); money_moving->over (15-18 fit · 15-11 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | tt_home | over | -4.6 | 1-0 | 23.5 (-115) | 22.5 | 1 | 23.5 ($5,000) |  |  | 0% / 0% | 99924 | follow_move->over (9-10 fit · 10-8 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | -112 | 6-1 | -3.5 (-100) | -2.5 | 1 | -3.5 ($100,000) |  | away 64% | 36% / 42% | 99924 | follow_move->home (16-21 fit · 8-16-1 fwd); rlm->home (1-11 fit · 3-9-1 fwd); rlm_quiet->home (1-9 fit · 3-9-1 fwd); money_level->away (25-17 fit · 12-13-1 fwd); sharp_gap->home (17-25 fit · 10-12-1 fwd); money_moving->home (10-21 fit · 9-14-1 fwd); pin_move->home (8-10 fit · 5-14 fwd) |

