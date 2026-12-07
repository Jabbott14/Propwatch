# CBB board

Generated 2026-12-07 00:42 UTC. Upcoming games with a FanDuel line. Every game is listed;
nothing is cut.

Ranked by **weighted ROI**: each agreeing signal contributes its own return per
unit risked, and contributes nothing until it has 30 decided outcomes. A
signal earns positive weight only if it **both** beats its own base rate and
makes money. Hit-rate edge alone is blind to price — `money_level` on CBB
moneylines beats its base rate by 3.6 points while returning −3.5%, because it
lays −880 favourites, and on 2026-11-17 that ranked a −880 chalk first here.
Raw agreement count is shown too, but it is the weaker number — a
market can have five signals agreeing where four have losing records.

**SPLIT** marks a market where at least two signals point each way. Those average
to a weak score and land in band D looking empty, when our inputs are in
conflict — often the markets worth the most attention. They sort first inside
whatever band they fall in.

Each call shows **two** records: `fit` (games the signal was chosen on, before
2026-11-21 — a good number there proves nothing) and `fwd` (games since,
which it had no hand in choosing). A `*` means the weight came from the forward
record, which happens once that record reaches 30 decided outcomes.

This is analysis, not picks.

## FLAGGED — reverse line movement with split confirmation

The crowd holds the tickets on the other side, the money on this side is
outsized relative to its ticket count (>= 1.2x), and the number moved
here anyway. Pinnacle tier first: that is the sharp book moving, not a retail
book reacting to its own flow.


`moved` is **that tier's own book** moving — Pinnacle's number for the Pinnacle
tier, FanDuel's for the FanDuel tier. `FD now` is what you would be buying.
This table used to print one book's number next to the other's in one row.

`retraced` is how far Pinnacle's number has already come BACK against the move
in the `moved` column. `moved` compares first-seen with current, so a number
that went 136.5 -> 131 -> 135 prints as a drop while it is actually climbing.
A large `retraced` means the move is finished and reversing, and you would be
buying the wrong end of it. This is shown, not gated -- it is not a signal.

| tier | game | market | side | book | moved | retraced | FD now | tickets | money/tix | record |
|---|---|---|---|---|---|---|---|---|---|---|
| PINNACLE moved vs public | VAN@CAL | moneyline | home | Pinnacle | 388 -> 354 | **+0.6** | 350 | 4% | 1.75 | 140-161 fit · 156-199 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:00 | VAN@CAL | total | under **SPLIT** | +5.7 | 3-2 | 151.5 (-114) | 150.5 | 151 ($1,500) | 5% / 10% | 3937 | follow_move->over (296-297 fit · 335-333 fwd*); money_level->over (351-321 fit · 368-391 fwd*); sharp_gap->under (321-339 fit · 365-355 fwd*); money_moving->under (317-346 fit · 370-357 fwd*); pin_value->under (178-158 fit · 207-186 fwd*) |
| Mon 19:00 | IND@IOWA | spread | away | +0.7 | 1-0 | 3.5 (-115) | 3.5 | 3 ($500) | 0% / 0% | 186 | pin_value->away (159-148 fit · 186-159 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:00 | WM@MISS | spread | away | -2.8 | 1-0 | 22.5 (-102) | 24.5 |  | 0% / 0% | 45 | follow_move->away (247-261 fit · 268-262 fwd*) |
| Sun 20:00 | VAN@CAL | spread | home | -3.1 | 3-1 | 9.5 (-114) | 9.5 | 9 ($3,000) | 31% / 31% | 4074 | money_delta->home (122-125 fit · 86-91 fwd*); money_level->away (315-326 fit · 326-316 fwd*); pin_value->home (159-148 fit · 186-159 fwd*); pin_move->home (194-208 fit · 221-206 fwd*) |
| Mon 20:00 | WM@MISS | total | over | -3.9 | 1-0 | 158.5 (-110) | 156.5 |  | 0% / 0% | 45 | follow_move->over (296-297 fit · 335-333 fwd*) |
| Mon 20:00 | WM@MISS | moneyline | away | -6.6 | 1-0 | 2000 (+2000) | 2100 |  | 0% / 0% | 45 | follow_move->away (313-205 fit · 320-342 fwd*) |
| Mon 19:00 | IND@IOWA | total | over | -13.4 | 4-0 | 139.5 (-110) | 139.5 | 140 ($250) | 54% / 75% | 186 | money_level->over (351-321 fit · 368-391 fwd*); sharp_gap->over (321-339 fit · 365-355 fwd*); money_moving->over (317-346 fit · 370-357 fwd*); pin_value->over (178-158 fit · 207-186 fwd*) |
| Sun 20:00 | VAN@CAL | moneyline | home | -17.1 | 5-1 | 350 (+350) | 350 | 354 ($3,000) | 4% / 7% | 4074 | money_level->away (416-157 fit · 476-238 fwd*); sharp_gap->home (201-326 fit · 268-391 fwd*); money_moving->home (209-316 fit · 276-380 fwd*); consensus_gap->home (140-272 fit · 198-152 fwd*); pin_move->home (103-103 fit · 159-160 fwd*); pin_rlm->home (38-74 fit · 50-117 fwd*) |
| Mon 19:00 | IND@IOWA | moneyline | away | -27.5 | 4-1 | 126 (+126) | 126 | 133 ($500) | 44% / 83% | 186 | money_delta->away (49-165 fit · 83-172 fwd*); money_level->away (416-157 fit · 476-238 fwd*); sharp_gap->away (201-326 fit · 268-391 fwd*); money_moving->away (209-316 fit · 276-380 fwd*); consensus_gap->home (140-272 fit · 198-152 fwd*) |

