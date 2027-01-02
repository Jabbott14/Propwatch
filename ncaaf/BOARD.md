# NCAAF board

Generated 2027-01-02 06:40 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| FanDuel moved vs public | OHIO@NDSU | moneyline | away | FanDuel | 350 -> 300 | **+1.4** | 300 | 3% | 28.67 | 0-0 fit · 22-47 fwd |

## A  weighted ROI >= +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 15:30 | MEM@LT | spread | away | +20.5 | 6-0 | -13.5 (-115) | 3.5 | -14 ($4,000) | 57% / 88% | 15575 | follow_move->away (0-0 fit · 54-41 fwd*); money_level->away (0-0 fit · 64-50 fwd*); sharp_gap->away (0-0 fit · 63-54 fwd*); money_moving->away (0-0 fit · 63-54 fwd*); pin_value->away (0-0 fit · 29-26 fwd*); pin_move->away (0-0 fit · 45-36 fwd*) |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 16:30 | OHIO@NDSU | spread | home | +10 | 3-1 | -10.5 (+102) | -10.5 | -9.5 ($4,000) **retraced +1** | 59% / 74% | 7128 | money_level->home (0-0 fit · 64-50 fwd*); sharp_gap->home (0-0 fit · 63-54 fwd*); money_moving->home (0-0 fit · 63-54 fwd*); pin_value->away (0-0 fit · 29-26 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 19:30 | ND@UTAH | spread | home | +8.6 | 1-0 | 6.5 (-114) | 6.5 |  | 0% / 0% | 2418 | consensus_gap->home (0-0 fit · 25-16 fwd*) |
| Sat 12:00 | OU@WIS | moneyline | home | +5.8 | 5-1 | -104 (-104) | 205 | 106 ($2,000) **retraced +1** | 12% / 14% | 15070 | follow_move->home (0-0 fit · 74-40 fwd*); rlm_quiet->home (0-0 fit · 9-17 fwd*); money_level->away (0-0 fit · 84-31 fwd*); sharp_gap->home (0-0 fit · 35-77 fwd*); money_moving->home (0-0 fit · 39-74 fwd*); pin_move->home (0-0 fit · 43-24 fwd*) |
| Sat 16:30 | OHIO@NDSU | moneyline | away | +2.7 | 6-1 | 300 (+300) | 350 | 310 ($2,000) **retraced +1.4** | 3% / 86% | 7128 | money_delta->away (0-0 fit · 12-30 fwd*); follow_move->away (0-0 fit · 74-40 fwd*); rlm_ratio->away (0-0 fit · 12-19 fwd*); money_level->away (0-0 fit · 84-31 fwd*); sharp_gap->away (0-0 fit · 35-77 fwd*); money_moving->away (0-0 fit · 39-74 fwd*); consensus_gap->home (0-0 fit · 30-33 fwd*) |
| Fri 19:30 | ND@UTAH | moneyline | home | +2.6 | 4-1 | 176 (+176) | 190 |  | 49% / 97% | 2418 | follow_move->home (0-0 fit · 74-40 fwd*); money_level->home (0-0 fit · 84-31 fwd*); sharp_gap->home (0-0 fit · 35-77 fwd*); money_moving->home (0-0 fit · 39-74 fwd*); consensus_gap->away (0-0 fit · 30-33 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 12:00 | OU@WIS | total | over **SPLIT** | +0 | 5-2 | 38.5 (-106) | 36.5 | 38 ($1,500) | 86% / 88% | 15070 | money_delta->under (0-0 fit · 17-30 fwd*); follow_move->over (0-0 fit · 43-59 fwd*); money_level->over (0-0 fit · 61-57 fwd*); sharp_gap->over (0-0 fit · 52-64 fwd*); money_moving->over (0-0 fit · 52-64 fwd*); pin_value->under (0-0 fit · 23-29 fwd*); pin_move->over (0-0 fit · 35-45 fwd*) |
| Sat 15:30 | MEM@LT | total | over **SPLIT** | +0 | 4-2 | 54.5 (-110) | 58.5 | 55 ($1,500) | 52% / 64% | 15575 | follow_move->under (0-0 fit · 43-59 fwd*); money_level->over (0-0 fit · 61-57 fwd*); sharp_gap->over (0-0 fit · 52-64 fwd*); money_moving->over (0-0 fit · 52-64 fwd*); pin_value->over (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 35-45 fwd*) |
| Sat 12:00 | OU@WIS | spread | away **SPLIT** | -0.5 | 4-3 | -1.5 (-108) | -5.5 | -2 ($4,000) **retraced +1** | 72% / 82% | 15070 | follow_move->home (0-0 fit · 54-41 fwd*); rlm_quiet->home (0-0 fit · 9-7 fwd*); money_level->away (0-0 fit · 64-50 fwd*); sharp_gap->away (0-0 fit · 63-54 fwd*); money_moving->away (0-0 fit · 63-54 fwd*); pin_value->away (0-0 fit · 29-26 fwd*); pin_move->home (0-0 fit · 45-36 fwd*) |
| Sat 19:30 | ISU@LSU | moneyline | away **SPLIT** | -2.6 | 4-2 | 205 (+205) | 202 |  | 2% / 8% | 8567 | money_delta->away (0-0 fit · 12-30 fwd*); follow_move->home (0-0 fit · 74-40 fwd*); money_level->home (0-0 fit · 84-31 fwd*); sharp_gap->away (0-0 fit · 35-77 fwd*); money_moving->away (0-0 fit · 39-74 fwd*); consensus_gap->away (0-0 fit · 30-33 fwd*) |
| Sat 19:30 | ISU@LSU | spread | away **SPLIT** | -2.9 | 3-3 | 6.5 (-105) | 7.5 |  | 31% / 16% | 8567 | money_delta->away (0-0 fit · 26-23 fwd*); follow_move->away (0-0 fit · 54-41 fwd*); rlm_quiet->away (0-0 fit · 9-7 fwd*); money_level->home (0-0 fit · 64-50 fwd*); sharp_gap->home (0-0 fit · 63-54 fwd*); money_moving->home (0-0 fit · 63-54 fwd*) |
| Sat 15:30 | MEM@LT | moneyline | home **SPLIT** | -11 | 5-3 | 440 (+440) | -160 | 385 ($2,000) | 4% / 11% | 15575 | money_delta->home (0-0 fit · 12-30 fwd*); follow_move->away (0-0 fit · 74-40 fwd*); money_level->away (0-0 fit · 84-31 fwd*); sharp_gap->home (0-0 fit · 35-77 fwd*); money_moving->home (0-0 fit · 39-74 fwd*); consensus_gap->home (0-0 fit · 30-33 fwd*); pin_value->home (0-0 fit · 3-12 fwd*); pin_move->away (0-0 fit · 43-24 fwd*) |
| Sat 16:30 | OHIO@NDSU | total | over | +0 | 4-1 | 43.5 (-112) | 43.5 | 44 ($1,500) | 75% / 77% | 7128 | money_level->over (0-0 fit · 61-57 fwd*); sharp_gap->over (0-0 fit · 52-64 fwd*); money_moving->over (0-0 fit · 52-64 fwd*); pin_value->over (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 35-45 fwd*) |
| Sat 19:30 | ISU@LSU | total | over | +0 | 5-1 | 52.5 (-114) | 51.5 |  | 52% / 57% | 8567 | money_delta->under (0-0 fit · 17-30 fwd*); follow_move->over (0-0 fit · 43-59 fwd*); money_level->over (0-0 fit · 61-57 fwd*); sharp_gap->over (0-0 fit · 52-64 fwd*); money_moving->over (0-0 fit · 52-64 fwd*); consensus_gap->over (0-0 fit · 7-10 fwd*) |

