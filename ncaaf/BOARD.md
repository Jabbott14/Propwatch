# NCAAF board

Generated 2026-12-27 22:58 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | ARMY@VT | moneyline | away | Pinnacle | 154 -> -160 | — | -156 | 23% | 2.09 | 0-0 fit · 12-37 fwd |
| PINNACLE moved vs public | BAY@MIZ | spread | away | Pinnacle | 7 -> 3 | **+0.5** | 2.5 | 21% | 2.52 | 0-0 fit · 12-37 fwd |
| PINNACLE moved vs public | BAY@MIZ | moneyline | away | Pinnacle | 232 -> 135 | **+6** | 122 | 5% | 1.2 | 0-0 fit · 12-37 fwd |
| PINNACLE moved vs public | HOU@ORE | moneyline | away | Pinnacle | 164 -> 152 | **+2.1** | 140 | 10% | 1.2 | 0-0 fit · 12-37 fwd |
| PINNACLE moved vs public | IOWA@ND | moneyline | away | Pinnacle | 358 -> 292 | — | 330 | 6% | 4.5 | 0-0 fit · 12-37 fwd |
| PINNACLE moved vs public | OU@WIS | spread | home | Pinnacle | 5 -> 3 | — | 2.5 | 28% | 2.79 | 0-0 fit · 12-37 fwd |
| PINNACLE moved vs public | OU@WIS | moneyline | home | Pinnacle | 184 -> 129 | — | 130 | 3% | 23.0 | 0-0 fit · 12-37 fwd |
| FanDuel moved vs public | ARMY@VT | moneyline | away | FanDuel | 114 -> -156 | — | -156 | 23% | 2.09 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | BAY@MIZ | spread | away | FanDuel | 7.5 -> 2.5 | **+0.5** | 2.5 | 21% | 2.52 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | BAY@MIZ | moneyline | away | FanDuel | 275 -> 122 | **+6** | 122 | 5% | 1.2 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | FLA@NEB | moneyline | home | FanDuel | 128 -> 122 | **+1.8** | 122 | 8% | 2.12 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | HOU@ORE | moneyline | away | FanDuel | 142 -> 140 | **+2.1** | 140 | 10% | 1.2 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | MIA@UTAH | moneyline | home | FanDuel | -100 -> -104 |  | -104 | 38% | 1.68 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | OHIO@NDSU | moneyline | away | FanDuel | 350 -> 310 | **+0.6** | 310 | 1% | 97.0 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | OKST@CLEM | spread | home | FanDuel | 1.5 -> -2.5 | **+4.5** | -2.5 | 40% | 1.5 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | OU@WIS | spread | home | FanDuel | 5.5 -> 2.5 | — | 2.5 | 28% | 2.79 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | OU@WIS | moneyline | home | FanDuel | 205 -> 130 | — | 130 | 3% | 23.0 | 0-0 fit · 19-43 fwd |
| FanDuel moved vs public | USC@MISS | total | over | FanDuel | 57.5 -> 64.5 |  | 64.5 | 43% | 1.56 | 0-0 fit · 19-43 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 17:00 | DUKE@ARI | moneyline | home **SPLIT** | +10.6 | 3-2 | -375 (-375) | -205 | -333 ($3,000) | 95% / 95% | 10662 | follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); consensus_gap->away (0-0 fit · 26-30 fwd*); pin_value->away (0-0 fit · 3-11 fwd*); pin_move->home (0-0 fit · 36-22 fwd*) |
| Wed 15:00 | PSU@UK | moneyline | home **SPLIT** | +10.6 | 3-2 | -176 (-176) | -156 | -184 ($1,000) | 89% / 80% | 6694 | follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); pin_move->home (0-0 fit · 36-22 fwd*) |
| Sat 15:30 | MEM@LT | moneyline | away **SPLIT** | +10.6 | 3-3 | -365 (-365) | 132 | -353 ($500) | 98% / 97% | 7613 | follow_move->away (0-0 fit · 62-38 fwd*); money_level->away (0-0 fit · 74-28 fwd*); sharp_gap->home (0-0 fit · 31-67 fwd*); money_moving->home (0-0 fit · 35-64 fwd*); consensus_gap->home (0-0 fit · 26-30 fwd*); pin_move->away (0-0 fit · 36-22 fwd*) |
| Wed 11:30 | LOU@AUB | spread | home | +19.8 | 6-0 | -7.5 (-110) | -1.5 | -7.5 ($1,000) | 65% / 89% | 6851 | follow_move->home (0-0 fit · 47-37 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); consensus_gap->home (0-0 fit · 21-13 fwd*); pin_move->home (0-0 fit · 39-33 fwd*) |
| Mon 14:00 | ARMY@VT | spread | away | +11 | 5-1 | -3.5 (-100) | 2.5 | -3 ($5,000) | 51% / 73% | 11854 | follow_move->away (0-0 fit · 47-37 fwd*); money_level->away (0-0 fit · 55-45 fwd*); sharp_gap->away (0-0 fit · 54-49 fwd*); money_moving->away (0-0 fit · 54-49 fwd*); pin_value->home (0-0 fit · 26-24 fwd*); pin_move->away (0-0 fit · 39-33 fwd*) |
| Mon 17:00 | DUKE@ARI | spread | home | +11 | 5-0 | -9.5 (-110) | -6.5 | -9.5 ($5,000) | 69% / 86% | 10662 | follow_move->home (0-0 fit · 47-37 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); pin_move->home (0-0 fit · 39-33 fwd*) |
| Sat 15:30 | MEM@LT | spread | away | +11 | 5-1 | -8.5 (-115) | 3.5 | -8 ($1,000) | 63% / 87% | 7613 | follow_move->away (0-0 fit · 47-37 fwd*); money_level->away (0-0 fit · 55-45 fwd*); sharp_gap->away (0-0 fit · 54-49 fwd*); money_moving->away (0-0 fit · 54-49 fwd*); pin_value->home (0-0 fit · 26-24 fwd*); pin_move->away (0-0 fit · 39-33 fwd*) |
| Sat 12:00 | OU@WIS | moneyline | home | +10.6 | 8-0 | 130 (+130) | 205 | 129 ($500) | 3% / 69% | 4180 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 62-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->home (0-0 fit · 31-67 fwd*); money_moving->home (0-0 fit · 35-64 fwd*); pin_move->home (0-0 fit · 36-22 fwd*); pin_rlm->home (0-0 fit · 7-20 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 19:30 | ISU@LSU | spread | home **SPLIT** | +7.8 | 4-3 | -6.5 (-124) | -7.5 |  | 84% / 91% | 2635 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->away (0-0 fit · 47-37 fwd*); rlm_quiet->away (0-0 fit · 8-7 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); consensus_gap->home (0-0 fit · 21-13 fwd*) |
| Tue 17:30 | OKST@CLEM | spread | home **SPLIT** | +7 | 6-2 | -2.5 (-115) | 1.5 | -2 ($2,000) **retraced +4.5** | 40% / 60% | 10536 | money_delta->home (0-0 fit · 21-20 fwd*); follow_move->home (0-0 fit · 47-37 fwd*); rlm_ratio->home (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); pin_value->away (0-0 fit · 26-24 fwd*); pin_move->away (0-0 fit · 39-33 fwd*) |
| Thu 19:30 | BAY@MIZ | moneyline | away **SPLIT** | +4.6 | 7-2 | 122 (+122) | 275 | 135 ($500) **retraced +6** | 5% / 6% | 4049 | follow_move->away (0-0 fit · 62-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); consensus_gap->home (0-0 fit · 26-30 fwd*); pin_move->away (0-0 fit · 36-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Fri 12:00 | IOWA@ND | moneyline | away **SPLIT** | +4.6 | 5-2 | 330 (+330) | 330 | 292 ($5,000) | 6% / 27% | 13101 | follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); pin_value->away (0-0 fit · 3-11 fwd*); pin_move->away (0-0 fit · 36-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Tue 21:00 | HOU@ORE | spread | away **SPLIT** | +3 | 3-3 | 3.5 (-112) | 4.5 | 3.5 ($1,000) | 44% / 41% | 9471 | follow_move->away (0-0 fit · 47-37 fwd*); rlm_quiet->away (0-0 fit · 8-7 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); pin_move->away (0-0 fit · 39-33 fwd*) |
| Sat 16:30 | OHIO@NDSU | spread | away **SPLIT** | +2.8 | 3-2 | 10.5 (-114) | 10.5 | 10.5 ($1,000) | 38% / 44% | 1767 | money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->away (0-0 fit · 54-49 fwd*); money_moving->away (0-0 fit · 54-49 fwd*); consensus_gap->away (0-0 fit · 21-13 fwd*); pin_move->home (0-0 fit · 39-33 fwd*) |
| Tue 14:00 | ECU@SC | spread | home **SPLIT** | +2.2 | 5-2 | -15.5 (-105) | -12.5 | -14.5 ($2,000) | 66% / 91% | 4508 | follow_move->home (0-0 fit · 47-37 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); consensus_gap->away (0-0 fit · 21-13 fwd*); pin_value->away (0-0 fit · 26-24 fwd*); pin_move->home (0-0 fit · 39-33 fwd*) |
| Thu 19:30 | BAY@MIZ | spread | away **SPLIT** | +2.2 | 8-2 | 2.5 (-100) | 7.5 | 3 ($1,000) | 21% / 53% | 4049 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->away (0-0 fit · 47-37 fwd*); rlm_ratio->away (0-0 fit · 6-9 fwd*); money_level->away (0-0 fit · 55-45 fwd*); sharp_gap->away (0-0 fit · 54-49 fwd*); money_moving->away (0-0 fit · 54-49 fwd*); consensus_gap->home (0-0 fit · 21-13 fwd*); pin_value->home (0-0 fit · 26-24 fwd*); pin_move->away (0-0 fit · 39-33 fwd*); pin_rlm->away (0-0 fit · 4-3 fwd*) |
| Sat 12:00 | OU@WIS | spread | home **SPLIT** | +2.2 | 7-2 | 2.5 (+104) | 5.5 | 3 ($1,000) | 28% / 78% | 4180 | follow_move->home (0-0 fit · 47-37 fwd*); rlm_ratio->home (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); consensus_gap->away (0-0 fit · 21-13 fwd*); pin_value->away (0-0 fit · 26-24 fwd*); pin_move->home (0-0 fit · 39-33 fwd*); pin_rlm->home (0-0 fit · 4-3 fwd*) |
| Wed 15:00 | PSU@UK | spread | home | +9 | 4-0 | -3.5 (-114) | -2.5 | -3.5 ($2,000) **retraced +1** | 67% / 74% | 6694 | follow_move->home (0-0 fit · 47-37 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*) |
| Thu 14:00 | SMU@UCLA | spread | home | +9 | 4-1 | -6.5 (-116) | -4.5 |  | 64% / 81% | 3963 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->home (0-0 fit · 47-37 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*) |
| Thu 12:00 | FLA@NEB | spread | away | +6 | 5-0 | -2.5 (-116) | -2.5 | -3 ($2,000) | 72% / 84% | 5477 | money_level->away (0-0 fit · 55-45 fwd*); sharp_gap->away (0-0 fit · 54-49 fwd*); money_moving->away (0-0 fit · 54-49 fwd*); pin_value->away (0-0 fit · 26-24 fwd*); pin_move->away (0-0 fit · 39-33 fwd*) |
| Mon 14:00 | ARMY@VT | moneyline | away | +4.6 | 7-1 | -156 (-156) | 114 | -160 ($3,000) | 23% / 48% | 11854 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->away (0-0 fit · 62-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); pin_move->away (0-0 fit · 36-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Wed 19:30 | MIA@UTAH | spread | home | +4 | 3-0 | 1.5 (-112) | 1.5 |  | 67% / 81% | 9208 | money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*) |
| Wed 19:30 | MIA@UTAH | moneyline | home | +3 | 7-0 | -104 (-104) | -100 |  | 38% / 64% | 9208 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 62-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->home (0-0 fit · 31-67 fwd*); money_moving->home (0-0 fit · 35-64 fwd*); consensus_gap->home (0-0 fit · 26-30 fwd*) |
| Thu 15:45 | USC@MISS | moneyline | home | +3 | 5-1 | 102 (+102) | 116 |  | 51% / 52% | 3579 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->home (0-0 fit · 31-67 fwd*); money_moving->home (0-0 fit · 35-64 fwd*); consensus_gap->home (0-0 fit · 26-30 fwd*) |
| Sat 16:30 | OHIO@NDSU | moneyline | away | +3 | 6-0 | 310 (+310) | 350 | 324 ($500) | 1% / 97% | 1767 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->away (0-0 fit · 62-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); money_level->away (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 14:00 | ARMY@VT | total | under **SPLIT** | +0 | 3-3 | 44.5 (-114) | 50.5 | 44.5 ($2,000) | 42% / 35% | 11813 | follow_move->under (0-0 fit · 40-51 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_move->under (0-0 fit · 32-38 fwd*) |
| Tue 14:00 | ECU@SC | total | over **SPLIT** | +0 | 5-2 | 47.5 (-110) | 44.5 | 47 ($1,000) | 63% / 70% | 4508 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->over (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_value->under (0-0 fit · 20-25 fwd*); pin_move->over (0-0 fit · 32-38 fwd*) |
| Tue 17:30 | OKST@CLEM | total | under **SPLIT** | +0 | 5-2 | 51.5 (-120) | 49.5 | 51 ($1,000) **retraced +1** | 51% / 52% | 10536 | follow_move->over (0-0 fit · 40-51 fwd*); money_level->under (0-0 fit · 55-49 fwd*); sharp_gap->under (0-0 fit · 48-55 fwd*); money_moving->under (0-0 fit · 48-55 fwd*); consensus_gap->under (0-0 fit · 6-9 fwd*); pin_value->under (0-0 fit · 20-25 fwd*); pin_move->over (0-0 fit · 32-38 fwd*) |
| Wed 11:30 | LOU@AUB | total | over **SPLIT** | +0 | 4-3 | 49.5 (-110) | 53.5 | 50 ($500) | 66% / 73% | 6851 | follow_move->under (0-0 fit · 40-51 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_value->over (0-0 fit · 20-25 fwd*); pin_move->under (0-0 fit · 32-38 fwd*) |
| Wed 15:00 | PSU@UK | total | under **SPLIT** | +0 | 5-3 | 45.5 (-115) | 46.5 | 45 ($1,000) | 31% / 22% | 6694 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->under (0-0 fit · 40-51 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_value->under (0-0 fit · 20-25 fwd*); pin_move->under (0-0 fit · 32-38 fwd*) |
| Thu 12:00 | FLA@NEB | total | under **SPLIT** | +0 | 4-2 | 47.5 (-115) | 46.5 | 47 ($1,000) | 38% / 40% | 5487 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->over (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->under (0-0 fit · 48-55 fwd*); money_moving->under (0-0 fit · 48-55 fwd*); pin_value->under (0-0 fit · 20-25 fwd*) |
| Thu 14:00 | SMU@UCLA | total | over **SPLIT** | +0 | 4-3 | 48.5 (-120) | 50.5 |  | 65% / 69% | 3963 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->under (0-0 fit · 40-51 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); consensus_gap->over (0-0 fit · 6-9 fwd*) |
| Thu 19:30 | BAY@MIZ | total | under **SPLIT** | +0 | 3-3 | 42.5 (-110) | 45.5 | 42.5 ($500) | 19% / 12% | 4049 | follow_move->under (0-0 fit · 40-51 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_move->under (0-0 fit · 32-38 fwd*) |
| Fri 20:00 | TEX@WF | total | under **SPLIT** | +0 | 3-3 | 50.5 (-114) | 51.5 | 50.5 ($3,000) | 45% / 33% | 10248 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->under (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_move->under (0-0 fit · 32-38 fwd*) |
| Sat 15:30 | MEM@LT | total | over **SPLIT** | +0 | 5-2 | 55.5 (-106) | 58.5 | 56 ($500) | 47% / 59% | 7613 | money_delta->over (0-0 fit · 15-25 fwd*); follow_move->under (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_value->over (0-0 fit · 20-25 fwd*); pin_move->under (0-0 fit · 32-38 fwd*) |
| Tue 17:30 | OKST@CLEM | moneyline | away **SPLIT** | -3 | 2-2 | 118 (+118) | -118 | 114 ($1,000) **retraced +12.5** | 22% / 22% | 10536 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); consensus_gap->away (0-0 fit · 26-30 fwd*) |
| Thu 14:00 | SMU@UCLA | moneyline | away **SPLIT** | -3 | 3-2 | 210 (+210) | 155 |  | 5% / 12% | 3867 | follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); consensus_gap->away (0-0 fit · 26-30 fwd*) |
| Fri 12:00 | IOWA@ND | spread | home **SPLIT** | -3 | 5-2 | -9.5 (-120) | -10.5 | -10 ($10,000) **retraced +1** | 41% / 60% | 13101 | money_delta->home (0-0 fit · 21-20 fwd*); follow_move->away (0-0 fit · 47-37 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->home (0-0 fit · 54-49 fwd*); money_moving->home (0-0 fit · 54-49 fwd*); pin_value->home (0-0 fit · 26-24 fwd*); pin_move->away (0-0 fit · 39-33 fwd*) |
| Fri 16:00 | BYU@UGA | moneyline | away **SPLIT** | -3 | 3-2 | 680 (+680) | 650 |  | 4% / 17% | 11718 | follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); consensus_gap->away (0-0 fit · 26-30 fwd*) |
| Sat 19:30 | ISU@LSU | moneyline | away **SPLIT** | -3 | 3-2 | 225 (+225) | 202 |  | 0% / 2% | 2635 | follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); consensus_gap->away (0-0 fit · 26-30 fwd*) |
| Fri 20:00 | TEX@WF | moneyline | away **SPLIT** | -4.6 | 4-2 | -178 (-178) | -166 | -162 ($5,000) | 84% / 86% | 10203 | follow_move->away (0-0 fit · 62-38 fwd*); money_level->away (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); consensus_gap->home (0-0 fit · 26-30 fwd*); pin_move->home (0-0 fit · 36-22 fwd*) |
| Fri 20:00 | TEX@WF | spread | away **SPLIT** | -6 | 3-3 | -3.5 (-105) | -3.5 | -3 ($7,500) | 17% / 34% | 10248 | money_delta->away (0-0 fit · 21-20 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->away (0-0 fit · 54-49 fwd*); money_moving->away (0-0 fit · 54-49 fwd*); pin_value->home (0-0 fit · 26-24 fwd*); pin_move->home (0-0 fit · 39-33 fwd*) |
| Fri 16:00 | BYU@UGA | spread | home **SPLIT** | -7.8 | 2-2 | -17.5 (-108) | -17 |  | 34% / 34% | 11718 | follow_move->home (0-0 fit · 47-37 fwd*); rlm_quiet->home (0-0 fit · 8-7 fwd*); money_level->away (0-0 fit · 55-45 fwd*); consensus_gap->away (0-0 fit · 21-13 fwd*) |
| Thu 15:45 | USC@MISS | spread | away **SPLIT** | -9 | 3-2 | -1.5 (-112) | -2.5 |  | 38% / 44% | 3650 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->home (0-0 fit · 47-37 fwd*); money_level->home (0-0 fit · 55-45 fwd*); sharp_gap->away (0-0 fit · 54-49 fwd*); money_moving->away (0-0 fit · 54-49 fwd*) |
| Tue 14:00 | ECU@SC | moneyline | away **SPLIT** | -10.6 | 4-3 | 480 (+480) | 440 | 461 ($1,000) | 1% / 26% | 4508 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); consensus_gap->away (0-0 fit · 26-30 fwd*); pin_move->home (0-0 fit · 36-22 fwd*) |
| Wed 11:30 | LOU@AUB | moneyline | away **SPLIT** | -10.6 | 4-3 | 245 (+245) | 102 | 255 ($500) | 4% / 9% | 6851 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 62-38 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); consensus_gap->away (0-0 fit · 26-30 fwd*); pin_move->home (0-0 fit · 36-22 fwd*) |
| Mon 17:00 | DUKE@ARI | total | over | +0 | 5-0 | 50.5 (-110) | 50.5 | 51 ($2,000) | 48% / 61% | 10662 | money_delta->over (0-0 fit · 15-25 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_value->over (0-0 fit · 20-25 fwd*) |
| Tue 21:00 | HOU@ORE | total | over | +0 | 7-0 | 59.5 (-114) | 55.5 | 60 ($500) | 47% / 66% | 9471 | follow_move->over (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); consensus_gap->over (0-0 fit · 6-9 fwd*); pin_value->over (0-0 fit · 20-25 fwd*); pin_move->over (0-0 fit · 32-38 fwd*) |
| Wed 19:30 | MIA@UTAH | total | over | +0 | 3-0 | 59.5 (-110) | 59.5 |  | 48% / 74% | 9208 | money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*) |
| Thu 15:45 | USC@MISS | total | over | +0 | 5-0 | 64.5 (-110) | 57.5 |  | 43% / 67% | 3650 | follow_move->over (0-0 fit · 40-51 fwd*); rlm_ratio->over (0-0 fit · 3-16 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*) |
| Fri 12:00 | IOWA@ND | total | over | +0 | 5-1 | 43.5 (-110) | 43.5 | 44 ($3,000) | 75% / 84% | 13101 | money_delta->under (0-0 fit · 15-25 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*); pin_value->over (0-0 fit · 20-25 fwd*); pin_move->over (0-0 fit · 32-38 fwd*) |
| Fri 16:00 | BYU@UGA | total | over | +0 | 4-0 | 49.5 (-120) | 48.5 |  | 62% / 86% | 11718 | follow_move->over (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*) |
| Sat 12:00 | OU@WIS | total | over | +0 | 4-0 | 37.5 (-110) | 36.5 | 37.5 ($500) | 88% / 93% | 4180 | follow_move->over (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*) |
| Sat 16:30 | OHIO@NDSU | total | over | +0 | 4-0 | 44.5 (-110) | 43.5 | 44.5 ($500) | 80% / 87% | 1767 | follow_move->over (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*) |
| Sat 19:30 | ISU@LSU | total | over | +0 | 4-0 | 52.5 (-104) | 51.5 |  | 51% / 59% | 2635 | follow_move->over (0-0 fit · 40-51 fwd*); money_level->over (0-0 fit · 55-49 fwd*); sharp_gap->over (0-0 fit · 48-55 fwd*); money_moving->over (0-0 fit · 48-55 fwd*) |
| Tue 21:00 | HOU@ORE | moneyline | away | -3 | 6-1 | 140 (+140) | 142 | 152 ($500) **retraced +2.1** | 10% / 12% | 9486 | follow_move->away (0-0 fit · 62-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 74-28 fwd*); sharp_gap->away (0-0 fit · 31-67 fwd*); money_moving->away (0-0 fit · 35-64 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Thu 12:00 | FLA@NEB | moneyline | home | -3 | 6-1 | 122 (+122) | 128 | 122 ($1,000) **retraced +1.8** | 8% / 17% | 5477 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 62-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); rlm_quiet->home (0-0 fit · 8-16 fwd*); money_level->away (0-0 fit · 74-28 fwd*); sharp_gap->home (0-0 fit · 31-67 fwd*); money_moving->home (0-0 fit · 35-64 fwd*) |

