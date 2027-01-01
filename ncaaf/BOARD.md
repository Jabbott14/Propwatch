# NCAAF board

Generated 2027-01-01 17:34 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | OU@WIS | moneyline | home | Pinnacle | 184 -> 110 | — | 112 | 12% | 3.5 | 0-0 fit · 15-40 fwd |
| PINNACLE moved vs public | TEX@WF | total | under | Pinnacle | 51.5 -> 45 | **+1** | 45.5 | 35% | 1.43 | 0-0 fit · 15-40 fwd |
| FanDuel moved vs public | OHIO@NDSU | moneyline | away | FanDuel | 350 -> 310 | **+0.9** | 310 | 3% | 30.0 | 0-0 fit · 22-47 fwd |
| FanDuel moved vs public | OU@WIS | moneyline | home | FanDuel | 205 -> 112 | — | 112 | 12% | 3.5 | 0-0 fit · 22-47 fwd |
| FanDuel moved vs public | TEX@WF | total | under | FanDuel | 51.5 -> 45.5 | **+1** | 45.5 | 35% | 1.43 | 0-0 fit · 22-47 fwd |

## A  weighted ROI >= +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 15:30 | MEM@LT | spread | away | +21.6 | 5-1 | -11.5 (-115) | 3.5 | -10.5 ($4,000) | 56% / 84% | 12576 | follow_move->away (0-0 fit · 54-40 fwd*); money_level->away (0-0 fit · 63-49 fwd*); sharp_gap->away (0-0 fit · 62-53 fwd*); money_moving->away (0-0 fit · 62-53 fwd*); pin_value->home (0-0 fit · 29-26 fwd*); pin_move->away (0-0 fit · 45-36 fwd*) |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 16:30 | OHIO@NDSU | spread | home | +14.3 | 4-0 | -10.5 (-100) | -10.5 | -10.5 ($4,000) | 58% / 74% | 4690 | money_level->home (0-0 fit · 63-49 fwd*); sharp_gap->home (0-0 fit · 62-53 fwd*); money_moving->home (0-0 fit · 62-53 fwd*); pin_move->home (0-0 fit · 45-36 fwd*) |
| Fri 20:00 | TEX@WF | spread | away | +10.2 | 4-0 | -3.5 (-110) | -3.5 | -3.5 ($20,000) | 33% / 55% | 45968 | money_delta->away (0-0 fit · 25-23 fwd*); money_level->away (0-0 fit · 63-49 fwd*); sharp_gap->away (0-0 fit · 62-53 fwd*); money_moving->away (0-0 fit · 62-53 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 16:00 | BYU@UGA | moneyline | home **SPLIT** | +2.5 | 2-2 | -1200 (-1200) | -1055 |  | 96% / 80% | 52254 | follow_move->home (0-0 fit · 72-40 fwd*); money_level->home (0-0 fit · 82-31 fwd*); sharp_gap->away (0-0 fit · 35-75 fwd*); money_moving->away (0-0 fit · 39-72 fwd*) |
| Sat 12:00 | OU@WIS | spread | home **SPLIT** | +1.2 | 3-3 | 2.5 (-115) | 5.5 | 2.5 ($4,000) | 25% / 13% | 9304 | follow_move->home (0-0 fit · 54-40 fwd*); rlm_quiet->home (0-0 fit · 9-7 fwd*); money_level->away (0-0 fit · 63-49 fwd*); sharp_gap->away (0-0 fit · 62-53 fwd*); money_moving->away (0-0 fit · 62-53 fwd*); pin_move->home (0-0 fit · 45-36 fwd*) |
| Sat 12:00 | OU@WIS | moneyline | home | +6 | 7-1 | 112 (+112) | 205 | 110 ($2,000) | 12% / 42% | 9304 | follow_move->home (0-0 fit · 72-40 fwd*); rlm_ratio->home (0-0 fit · 12-19 fwd*); rlm_quiet->home (0-0 fit · 9-17 fwd*); money_level->away (0-0 fit · 82-31 fwd*); sharp_gap->home (0-0 fit · 35-75 fwd*); money_moving->home (0-0 fit · 39-72 fwd*); pin_move->home (0-0 fit · 43-24 fwd*); pin_rlm->home (0-0 fit · 9-21 fwd*) |
| Sat 16:30 | OHIO@NDSU | moneyline | away | +2.6 | 6-0 | 310 (+310) | 350 | 319 ($2,000) | 3% / 90% | 4690 | money_delta->away (0-0 fit · 12-30 fwd*); follow_move->away (0-0 fit · 72-40 fwd*); rlm_ratio->away (0-0 fit · 12-19 fwd*); money_level->away (0-0 fit · 82-31 fwd*); sharp_gap->away (0-0 fit · 35-75 fwd*); money_moving->away (0-0 fit · 39-72 fwd*) |
| Fri 16:00 | BYU@UGA | spread | home | +1.3 | 2-1 | -17.5 (-112) | -17 |  | 48% / 48% | 52254 | money_delta->home (0-0 fit · 25-23 fwd*); follow_move->home (0-0 fit · 54-40 fwd*); money_level->away (0-0 fit · 63-49 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 12:00 | OU@WIS | total | under **SPLIT** | +0 | 4-3 | 38.5 (-114) | 36.5 | 38 ($1,500) | 14% / 15% | 9304 | money_delta->under (0-0 fit · 17-29 fwd*); follow_move->over (0-0 fit · 42-59 fwd*); money_level->over (0-0 fit · 60-56 fwd*); sharp_gap->under (0-0 fit · 51-64 fwd*); money_moving->under (0-0 fit · 51-64 fwd*); pin_value->under (0-0 fit · 23-29 fwd*); pin_move->over (0-0 fit · 34-45 fwd*) |
| Sat 15:30 | MEM@LT | total | over **SPLIT** | +0 | 5-2 | 54.5 (-110) | 58.5 | 55 ($1,500) | 48% / 62% | 12576 | money_delta->over (0-0 fit · 17-29 fwd*); follow_move->under (0-0 fit · 42-59 fwd*); money_level->over (0-0 fit · 60-56 fwd*); sharp_gap->over (0-0 fit · 51-64 fwd*); money_moving->over (0-0 fit · 51-64 fwd*); pin_value->over (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 34-45 fwd*) |
| Sat 19:30 | ISU@LSU | moneyline | away **SPLIT** | -2.5 | 3-2 | 210 (+210) | 202 |  | 2% / 9% | 5821 | money_delta->away (0-0 fit · 12-30 fwd*); follow_move->home (0-0 fit · 72-40 fwd*); money_level->home (0-0 fit · 82-31 fwd*); sharp_gap->away (0-0 fit · 35-75 fwd*); money_moving->away (0-0 fit · 39-72 fwd*) |
| Sat 19:30 | ISU@LSU | spread | away **SPLIT** | -2.9 | 3-3 | 6.5 (-100) | 7.5 |  | 33% / 13% | 5821 | money_delta->away (0-0 fit · 25-23 fwd*); follow_move->away (0-0 fit · 54-40 fwd*); rlm_quiet->away (0-0 fit · 9-7 fwd*); money_level->home (0-0 fit · 63-49 fwd*); sharp_gap->home (0-0 fit · 62-53 fwd*); money_moving->home (0-0 fit · 62-53 fwd*) |
| Fri 20:00 | TEX@WF | moneyline | away **SPLIT** | -5.9 | 4-2 | -194 (-194) | -166 | -163 ($10,000) **retraced +1.2** | 81% / 82% | 50699 | follow_move->away (0-0 fit · 72-40 fwd*); money_level->away (0-0 fit · 82-31 fwd*); sharp_gap->away (0-0 fit · 35-75 fwd*); money_moving->away (0-0 fit · 39-72 fwd*); pin_value->home (0-0 fit · 3-12 fwd*); pin_move->home (0-0 fit · 43-24 fwd*) |
| Sat 15:30 | MEM@LT | moneyline | home **SPLIT** | -10.9 | 3-3 | 365 (+365) | -160 | 346 ($2,000) | 4% / 15% | 12576 | money_delta->home (0-0 fit · 12-30 fwd*); follow_move->away (0-0 fit · 72-40 fwd*); money_level->away (0-0 fit · 82-31 fwd*); sharp_gap->home (0-0 fit · 35-75 fwd*); money_moving->home (0-0 fit · 39-72 fwd*); pin_move->away (0-0 fit · 43-24 fwd*) |
| Fri 16:00 | BYU@UGA | total | over | +0 | 4-0 | 49.5 (-120) | 48.5 |  | 67% / 72% | 52254 | follow_move->over (0-0 fit · 42-59 fwd*); money_level->over (0-0 fit · 60-56 fwd*); sharp_gap->over (0-0 fit · 51-64 fwd*); money_moving->over (0-0 fit · 51-64 fwd*) |
| Fri 20:00 | TEX@WF | total | under | +0 | 8-0 | 45.5 (-116) | 51.5 | 45 ($5,000) **retraced +1** | 35% / 50% | 50699 | money_delta->under (0-0 fit · 17-29 fwd*); follow_move->under (0-0 fit · 42-59 fwd*); rlm_ratio->under (0-0 fit · 3-19 fwd*); sharp_gap->under (0-0 fit · 51-64 fwd*); money_moving->under (0-0 fit · 51-64 fwd*); pin_value->under (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 34-45 fwd*); pin_rlm->under (0-0 fit · 1-16 fwd*) |
| Sat 16:30 | OHIO@NDSU | total | over | +0 | 4-1 | 43.5 (-112) | 43.5 | 44 ($1,500) | 74% / 81% | 4690 | money_level->over (0-0 fit · 60-56 fwd*); sharp_gap->over (0-0 fit · 51-64 fwd*); money_moving->over (0-0 fit · 51-64 fwd*); pin_value->over (0-0 fit · 23-29 fwd*); pin_move->under (0-0 fit · 34-45 fwd*) |
| Sat 19:30 | ISU@LSU | total | over | +0 | 4-0 | 52.5 (-114) | 51.5 |  | 50% / 59% | 5821 | follow_move->over (0-0 fit · 42-59 fwd*); money_level->over (0-0 fit · 60-56 fwd*); sharp_gap->over (0-0 fit · 51-64 fwd*); money_moving->over (0-0 fit · 51-64 fwd*) |

