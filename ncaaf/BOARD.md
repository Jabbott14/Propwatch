# NCAAF board

Generated 2027-01-01 23:49 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | OU@WIS | moneyline | home | Pinnacle | 184 -> 102 | — | 104 | 12% | 3.25 | 0-0 fit · 15-41 fwd |
| FanDuel moved vs public | OHIO@NDSU | moneyline | away | FanDuel | 350 -> 310 | **+1** | 310 | 3% | 29.67 | 0-0 fit · 22-47 fwd |
| FanDuel moved vs public | OU@WIS | moneyline | home | FanDuel | 205 -> 104 | — | 104 | 12% | 3.25 | 0-0 fit · 22-47 fwd |

## A  weighted ROI >= +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 15:30 | MEM@LT | spread | away | +23.6 | 5-1 | -11.5 (-115) | 3.5 | -10.5 ($4,000) | 56% / 84% | 13535 | follow_move->away (0-0 fit · 54-40 fwd*); money_level->away (0-0 fit · 64-49 fwd*); sharp_gap->away (0-0 fit · 63-53 fwd*); money_moving->away (0-0 fit · 63-53 fwd*); pin_value->home (0-0 fit · 29-26 fwd*); pin_move->away (0-0 fit · 45-36 fwd*) |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 19:30 | ISU@LSU | spread | home **SPLIT** | +14.5 | 4-3 | -6.5 (-122) | -7.5 |  | 68% / 86% | 6527 | money_delta->away (0-0 fit · 26-23 fwd*); follow_move->away (0-0 fit · 54-40 fwd*); rlm_quiet->away (0-0 fit · 9-7 fwd*); money_level->home (0-0 fit · 64-49 fwd*); sharp_gap->home (0-0 fit · 63-53 fwd*); money_moving->home (0-0 fit · 63-53 fwd*); consensus_gap->home (0-0 fit · 25-15 fwd*) |
| Sat 16:30 | OHIO@NDSU | spread | home | +16.3 | 4-0 | -10.5 (-100) | -10.5 | -10.5 ($4,000) | 58% / 73% | 5356 | money_level->home (0-0 fit · 64-49 fwd*); sharp_gap->home (0-0 fit · 63-53 fwd*); money_moving->home (0-0 fit · 63-53 fwd*); pin_move->home (0-0 fit · 45-36 fwd*) |
| Fri 20:00 | TEX@WF | spread | home | +15.6 | 5-1 | 3.5 (-122) | 3.5 | 3 ($20,000) | 62% / 63% | 69576 | money_delta->away (0-0 fit · 26-23 fwd*); money_level->home (0-0 fit · 64-49 fwd*); sharp_gap->home (0-0 fit · 63-53 fwd*); money_moving->home (0-0 fit · 63-53 fwd*); pin_value->home (0-0 fit · 29-26 fwd*); pin_move->home (0-0 fit · 45-36 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 20:00 | TEX@WF | moneyline | home **SPLIT** | +5.9 | 5-2 | 134 (+134) | 140 | 143 ($10,000) | 21% / 23% | 69793 | follow_move->home (0-0 fit · 73-40 fwd*); rlm_quiet->home (0-0 fit · 9-17 fwd*); money_level->away (0-0 fit · 83-31 fwd*); sharp_gap->home (0-0 fit · 35-76 fwd*); money_moving->home (0-0 fit · 39-73 fwd*); consensus_gap->away (0-0 fit · 30-32 fwd*); pin_move->home (0-0 fit · 43-24 fwd*) |
| Sat 12:00 | OU@WIS | moneyline | home | +6 | 7-1 | 104 (+104) | 205 | 102 ($2,000) | 12% / 39% | 10455 | follow_move->home (0-0 fit · 73-40 fwd*); rlm_ratio->home (0-0 fit · 12-19 fwd*); rlm_quiet->home (0-0 fit · 9-17 fwd*); money_level->away (0-0 fit · 83-31 fwd*); sharp_gap->home (0-0 fit · 35-76 fwd*); money_moving->home (0-0 fit · 39-73 fwd*); pin_move->home (0-0 fit · 43-24 fwd*); pin_rlm->home (0-0 fit · 9-22 fwd*) |
| Sat 16:30 | OHIO@NDSU | moneyline | away | +2.6 | 6-0 | 310 (+310) | 350 | 318 ($2,000) **retraced +1** | 3% / 89% | 5356 | money_delta->away (0-0 fit · 12-30 fwd*); follow_move->away (0-0 fit · 73-40 fwd*); rlm_ratio->away (0-0 fit · 12-19 fwd*); money_level->away (0-0 fit · 83-31 fwd*); sharp_gap->away (0-0 fit · 35-76 fwd*); money_moving->away (0-0 fit · 39-73 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 12:00 | OU@WIS | total | under **SPLIT** | +0 | 4-3 | 38.5 (-114) | 36.5 | 38 ($1,500) | 14% / 15% | 10455 | money_delta->under (0-0 fit · 17-30 fwd*); follow_move->over (0-0 fit · 43-59 fwd*); money_level->over (0-0 fit · 61-56 fwd*); sharp_gap->under (0-0 fit · 52-64 fwd*); money_moving->under (0-0 fit · 52-64 fwd*); pin_value->under (0-0 fit · 23-29 fwd*); pin_move->over (0-0 fit · 35-45 fwd*) |
| Sat 15:30 | MEM@LT | total | over **SPLIT** | +0 | 4-2 | 54.5 (-110) | 58.5 | 55 ($1,500) | 50% / 64% | 13535 | follow_move->under (0-0 fit · 43-59 fwd*); money_level->over (0-0 fit · 61-56 fwd*); sharp_gap->over (0-0 fit · 52-64 fwd*); money_moving->over (0-0 fit · 52-64 fwd*); pin_value->over (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 35-45 fwd*) |
| Sat 12:00 | OU@WIS | spread | home **SPLIT** | -0.8 | 4-3 | 2.5 (-115) | 5.5 | 1 ($4,000) | 26% / 14% | 10455 | follow_move->home (0-0 fit · 54-40 fwd*); rlm_quiet->home (0-0 fit · 9-7 fwd*); money_level->away (0-0 fit · 64-49 fwd*); sharp_gap->away (0-0 fit · 63-53 fwd*); money_moving->away (0-0 fit · 63-53 fwd*); pin_value->home (0-0 fit · 29-26 fwd*); pin_move->home (0-0 fit · 45-36 fwd*) |
| Sat 19:30 | ISU@LSU | moneyline | away **SPLIT** | -2.5 | 3-3 | 215 (+215) | 202 |  | 2% / 8% | 6558 | money_delta->away (0-0 fit · 12-30 fwd*); follow_move->home (0-0 fit · 73-40 fwd*); money_level->home (0-0 fit · 83-31 fwd*); sharp_gap->away (0-0 fit · 35-76 fwd*); money_moving->away (0-0 fit · 39-73 fwd*); consensus_gap->home (0-0 fit · 30-32 fwd*) |
| Sat 15:30 | MEM@LT | moneyline | home **SPLIT** | -10.9 | 3-3 | 365 (+365) | -160 | 346 ($2,000) | 4% / 14% | 13535 | money_delta->home (0-0 fit · 12-30 fwd*); follow_move->away (0-0 fit · 73-40 fwd*); money_level->away (0-0 fit · 83-31 fwd*); sharp_gap->home (0-0 fit · 35-76 fwd*); money_moving->home (0-0 fit · 39-73 fwd*); pin_move->away (0-0 fit · 43-24 fwd*) |
| Fri 20:00 | TEX@WF | total | under | +0 | 7-1 | 49.5 (-108) | 51.5 | 45 ($5,000) **retraced +1** | 30% / 35% | 69793 | money_delta->under (0-0 fit · 17-30 fwd*); follow_move->under (0-0 fit · 43-59 fwd*); rlm_quiet->under (0-0 fit · 14-16 fwd*); money_level->over (0-0 fit · 61-56 fwd*); sharp_gap->under (0-0 fit · 52-64 fwd*); money_moving->under (0-0 fit · 52-64 fwd*); pin_value->under (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 35-45 fwd*) |
| Sat 16:30 | OHIO@NDSU | total | over | +0 | 4-1 | 43.5 (-112) | 43.5 | 44 ($1,500) | 74% / 81% | 5356 | money_level->over (0-0 fit · 61-56 fwd*); sharp_gap->over (0-0 fit · 52-64 fwd*); money_moving->over (0-0 fit · 52-64 fwd*); pin_value->over (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 35-45 fwd*) |
| Sat 19:30 | ISU@LSU | total | over | +0 | 5-0 | 52.5 (-114) | 51.5 |  | 52% / 59% | 6527 | follow_move->over (0-0 fit · 43-59 fwd*); money_level->over (0-0 fit · 61-56 fwd*); sharp_gap->over (0-0 fit · 52-64 fwd*); money_moving->over (0-0 fit · 52-64 fwd*); consensus_gap->over (0-0 fit · 7-10 fwd*) |
| Fri 19:30 | ND@UTAH | moneyline | away | +0 | 1-1 | -240 (-240) | -235 |  | 0% / 0% | 1196 | follow_move->away (0-0 fit · 73-40 fwd*); consensus_gap->home (0-0 fit · 30-32 fwd*) |

