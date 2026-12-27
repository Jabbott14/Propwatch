# NCAAF board

Generated 2026-12-27 01:35 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | ARMY@VT | moneyline | away | Pinnacle | 154 -> 105 | — | 106 | 16% | 2.69 | 0-0 fit · 12-36 fwd |
| PINNACLE moved vs public | BAY@MIZ | spread | away | Pinnacle | 7 -> 3 | **+0.5** | 2.5 | 22% | 2.45 | 0-0 fit · 12-36 fwd |
| PINNACLE moved vs public | BAY@MIZ | moneyline | away | Pinnacle | 232 -> 135 | **+6** | 122 | 5% | 1.4 | 0-0 fit · 12-36 fwd |
| PINNACLE moved vs public | HOU@ORE | moneyline | away | Pinnacle | 164 -> 146 | **+1** | 128 | 9% | 2.22 | 0-0 fit · 12-36 fwd |
| PINNACLE moved vs public | IOWA@ND | moneyline | away | Pinnacle | 358 -> 314 | **+1.6** | 330 | 6% | 5.17 | 0-0 fit · 12-36 fwd |
| PINNACLE moved vs public | OU@WIS | spread | home | Pinnacle | 5 -> 3 | — | 2.5 | 30% | 2.67 | 0-0 fit · 12-36 fwd |
| PINNACLE moved vs public | OU@WIS | moneyline | home | Pinnacle | 184 -> 129 | — | 130 | 3% | 23.33 | 0-0 fit · 12-36 fwd |
| FanDuel moved vs public | ARMY@VT | moneyline | away | FanDuel | 114 -> 106 | — | 106 | 16% | 2.69 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | BAY@MIZ | spread | away | FanDuel | 7.5 -> 2.5 | **+0.5** | 2.5 | 22% | 2.45 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | BAY@MIZ | moneyline | away | FanDuel | 275 -> 122 | **+6** | 122 | 5% | 1.4 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | BYU@UGA | moneyline | away | FanDuel | 650 -> 640 |  | 640 | 4% | 10.5 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | FLA@NEB | moneyline | home | FanDuel | 128 -> 126 | **+1.2** | 126 | 8% | 2.25 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | HOU@ORE | moneyline | away | FanDuel | 142 -> 128 | **+1** | 128 | 9% | 2.22 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | MIA@UTAH | moneyline | home | FanDuel | -100 -> -102 |  | -102 | 40% | 1.6 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | OHIO@NDSU | moneyline | away | FanDuel | 350 -> 310 | **+0.6** | 310 | 1% | 97.0 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | OKST@CLEM | spread | home | FanDuel | 1.5 -> -2.5 | **+4.5** | -2.5 | 40% | 1.35 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | OU@WIS | spread | home | FanDuel | 5.5 -> 2.5 | — | 2.5 | 30% | 2.67 | 0-0 fit · 19-42 fwd |
| FanDuel moved vs public | OU@WIS | moneyline | home | FanDuel | 205 -> 130 | — | 130 | 3% | 23.33 | 0-0 fit · 19-42 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 17:00 | DUKE@ARI | moneyline | home **SPLIT** | +9.4 | 3-2 | -235 (-235) | -205 | -254 ($500) | 95% / 94% | 8456 | follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); pin_move->home (0-0 fit · 35-22 fwd*) |
| Sat 15:30 | MEM@LT | moneyline | away **SPLIT** | +9.4 | 3-3 | -365 (-365) | 132 | -338 ($500) | 98% / 97% | 7446 | follow_move->away (0-0 fit · 60-38 fwd*); money_level->away (0-0 fit · 72-28 fwd*); sharp_gap->home (0-0 fit · 31-66 fwd*); money_moving->home (0-0 fit · 35-63 fwd*); consensus_gap->home (0-0 fit · 26-29 fwd*); pin_move->away (0-0 fit · 35-22 fwd*) |
| Sat 19:30 | ISU@LSU | spread | home **SPLIT** | +8.3 | 4-2 | -6.5 (-124) | -7.5 |  | 84% / 93% | 2524 | follow_move->away (0-0 fit · 45-37 fwd*); rlm_quiet->away (0-0 fit · 8-7 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); consensus_gap->home (0-0 fit · 20-13 fwd*) |
| Fri 12:00 | IOWA@ND | spread | home **SPLIT** | +7.2 | 6-2 | -9.5 (-120) | -10.5 | -10 ($10,000) **retraced +1** | 40% / 58% | 10950 | money_delta->home (0-0 fit · 21-19 fwd*); follow_move->away (0-0 fit · 45-37 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); consensus_gap->home (0-0 fit · 20-13 fwd*); pin_value->home (0-0 fit · 25-24 fwd*); pin_move->away (0-0 fit · 38-33 fwd*) |
| Tue 17:30 | OKST@CLEM | spread | home **SPLIT** | +6.5 | 6-2 | -2.5 (-115) | 1.5 | -2 ($1,000) **retraced +4.5** | 40% / 54% | 9971 | money_delta->home (0-0 fit · 21-19 fwd*); follow_move->home (0-0 fit · 45-37 fwd*); rlm_ratio->home (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); pin_value->away (0-0 fit · 25-24 fwd*); pin_move->away (0-0 fit · 38-33 fwd*) |
| Tue 21:00 | HOU@ORE | moneyline | away **SPLIT** | +5 | 8-3 | 128 (+128) | 142 | 146 ($500) **retraced +1** | 9% / 20% | 8916 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->away (0-0 fit · 60-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->home (0-0 fit · 26-29 fwd*); pin_value->home (0-0 fit · 3-11 fwd*); pin_move->away (0-0 fit · 35-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Thu 19:30 | BAY@MIZ | moneyline | away **SPLIT** | +5 | 7-2 | 122 (+122) | 275 | 135 ($500) **retraced +6** | 5% / 7% | 3902 | follow_move->away (0-0 fit · 60-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->home (0-0 fit · 26-29 fwd*); pin_move->away (0-0 fit · 35-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Fri 12:00 | IOWA@ND | moneyline | away **SPLIT** | +5 | 5-2 | 330 (+330) | 330 | 314 ($3,000) **retraced +1.6** | 6% / 31% | 10950 | follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*); pin_move->away (0-0 fit · 35-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Tue 17:30 | OKST@CLEM | moneyline | home **SPLIT** | +2.2 | 4-2 | -142 (-142) | -102 | -131 ($500) | 75% / 78% | 9971 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->home (0-0 fit · 31-66 fwd*); money_moving->home (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*) |
| Wed 15:00 | PSU@UK | moneyline | home **SPLIT** | +2.2 | 2-2 | -156 (-156) | -156 | -169 ($500) | 88% / 77% | 6366 | money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->home (0-0 fit · 26-29 fwd*) |
| Thu 15:45 | USC@MISS | moneyline | home **SPLIT** | +2.2 | 4-2 | -104 (-104) | 116 |  | 52% / 53% | 3296 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->home (0-0 fit · 31-66 fwd*); money_moving->home (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*) |
| Sat 16:30 | OHIO@NDSU | spread | away **SPLIT** | +2.2 | 3-2 | 10.5 (-114) | 10.5 | 10.5 ($1,000) | 38% / 46% | 1691 | money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*); consensus_gap->away (0-0 fit · 20-13 fwd*); pin_move->home (0-0 fit · 38-33 fwd*) |
| Tue 14:00 | ECU@SC | spread | home **SPLIT** | +1.2 | 5-2 | -15.5 (-105) | -12.5 | -14 ($1,000) | 73% / 92% | 4139 | follow_move->home (0-0 fit · 45-37 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); consensus_gap->away (0-0 fit · 20-13 fwd*); pin_value->away (0-0 fit · 25-24 fwd*); pin_move->home (0-0 fit · 38-33 fwd*) |
| Thu 19:30 | BAY@MIZ | spread | away **SPLIT** | +1.2 | 8-2 | 2.5 (-100) | 7.5 | 3 ($1,000) | 22% / 54% | 3902 | money_delta->away (0-0 fit · 21-19 fwd*); follow_move->away (0-0 fit · 45-37 fwd*); rlm_ratio->away (0-0 fit · 6-9 fwd*); money_level->away (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*); consensus_gap->home (0-0 fit · 20-13 fwd*); pin_value->home (0-0 fit · 25-24 fwd*); pin_move->away (0-0 fit · 38-33 fwd*); pin_rlm->away (0-0 fit · 4-3 fwd*) |
| Sat 12:00 | OU@WIS | spread | home **SPLIT** | +1.2 | 7-2 | 2.5 (+104) | 5.5 | 3 ($1,000) | 30% / 80% | 4038 | follow_move->home (0-0 fit · 45-37 fwd*); rlm_ratio->home (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); consensus_gap->away (0-0 fit · 20-13 fwd*); pin_value->away (0-0 fit · 25-24 fwd*); pin_move->home (0-0 fit · 38-33 fwd*); pin_rlm->home (0-0 fit · 4-3 fwd*) |
| Thu 14:00 | SMU@UCLA | spread | home **SPLIT** | +0.1 | 4-2 | -6.5 (-110) | -4.5 |  | 64% / 78% | 2317 | money_delta->away (0-0 fit · 21-19 fwd*); follow_move->home (0-0 fit · 45-37 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); consensus_gap->away (0-0 fit · 20-13 fwd*) |
| Sat 12:00 | OU@WIS | moneyline | home | +9.4 | 9-0 | 130 (+130) | 205 | 129 ($500) | 3% / 70% | 4038 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 60-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->home (0-0 fit · 31-66 fwd*); money_moving->home (0-0 fit · 35-63 fwd*); consensus_gap->home (0-0 fit · 26-29 fwd*); pin_move->home (0-0 fit · 35-22 fwd*); pin_rlm->home (0-0 fit · 7-20 fwd*) |
| Mon 14:00 | ARMY@VT | spread | away | +8.7 | 6-0 | 1.5 (-105) | 2.5 | 1.5 ($4,000) | 48% / 65% | 8951 | money_delta->away (0-0 fit · 21-19 fwd*); follow_move->away (0-0 fit · 45-37 fwd*); money_level->away (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*); pin_move->away (0-0 fit · 38-33 fwd*) |
| Wed 11:30 | LOU@AUB | spread | home | +8.7 | 5-0 | -7.5 (-110) | -1.5 | -7.5 ($1,000) | 68% / 92% | 6300 | follow_move->home (0-0 fit · 45-37 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); pin_move->home (0-0 fit · 38-33 fwd*) |
| Sat 15:30 | MEM@LT | spread | away | +8.7 | 5-1 | -8.5 (-115) | 3.5 | -8 ($1,000) | 67% / 86% | 7446 | follow_move->away (0-0 fit · 45-37 fwd*); money_level->away (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*); pin_value->home (0-0 fit · 25-24 fwd*); pin_move->away (0-0 fit · 38-33 fwd*) |
| Wed 15:00 | PSU@UK | spread | home | +7.6 | 4-0 | -3.5 (-104) | -2.5 | -3.5 ($1,000) **retraced +1** | 67% / 68% | 6366 | follow_move->home (0-0 fit · 45-37 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*) |
| Mon 17:00 | DUKE@ARI | spread | home | +5.3 | 4-0 | -6.5 (-110) | -6.5 | -6.5 ($1,000) | 68% / 85% | 8456 | money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); pin_move->home (0-0 fit · 38-33 fwd*) |
| Thu 12:00 | FLA@NEB | spread | away | +5.3 | 5-0 | -2.5 (-120) | -2.5 | -3 ($1,000) | 74% / 84% | 4765 | money_level->away (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*); pin_value->away (0-0 fit · 25-24 fwd*); pin_move->away (0-0 fit · 38-33 fwd*) |
| Mon 14:00 | ARMY@VT | moneyline | away | +5 | 9-1 | 106 (+106) | 114 | 105 ($2,000) | 16% / 43% | 8951 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->away (0-0 fit · 60-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*); pin_move->away (0-0 fit · 35-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Wed 19:30 | MIA@UTAH | spread | home | +4.2 | 3-0 | 1.5 (-110) | 1.5 |  | 67% / 85% | 7143 | money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*) |
| Wed 19:30 | MIA@UTAH | moneyline | home | +2.2 | 6-1 | -102 (-102) | -100 |  | 40% / 64% | 7143 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 60-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->home (0-0 fit · 31-66 fwd*); money_moving->home (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*) |
| Sat 16:30 | OHIO@NDSU | moneyline | away | +2.2 | 6-0 | 310 (+310) | 350 | 324 ($500) | 1% / 97% | 1691 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->away (0-0 fit · 60-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); money_level->away (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*) |
| Tue 21:00 | HOU@ORE | spread | away | +0.3 | 6-1 | 3.5 (-120) | 4.5 | 3 ($1,000) | 41% / 42% | 8916 | follow_move->away (0-0 fit · 45-37 fwd*); rlm_quiet->away (0-0 fit · 8-7 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*); pin_value->away (0-0 fit · 25-24 fwd*); pin_move->away (0-0 fit · 38-33 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 14:00 | ECU@SC | total | over **SPLIT** | +0 | 5-3 | 47.5 (-110) | 44.5 | 47 ($500) | 68% / 75% | 4139 | money_delta->under (0-0 fit · 14-25 fwd*); follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); consensus_gap->under (0-0 fit · 6-9 fwd*); pin_value->under (0-0 fit · 20-24 fwd*); pin_move->over (0-0 fit · 32-37 fwd*) |
| Tue 17:30 | OKST@CLEM | total | under **SPLIT** | +0 | 3-2 | 51.5 (-115) | 49.5 | 51.5 ($500) | 49% / 50% | 9971 | money_delta->under (0-0 fit · 14-25 fwd*); follow_move->over (0-0 fit · 40-50 fwd*); sharp_gap->under (0-0 fit · 47-54 fwd*); money_moving->under (0-0 fit · 47-54 fwd*); pin_move->over (0-0 fit · 32-37 fwd*) |
| Wed 11:30 | LOU@AUB | total | over **SPLIT** | +0 | 4-3 | 49.5 (-110) | 53.5 | 50 ($500) | 69% / 75% | 6300 | follow_move->under (0-0 fit · 40-50 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_value->over (0-0 fit · 20-24 fwd*); pin_move->under (0-0 fit · 32-37 fwd*) |
| Wed 15:00 | PSU@UK | total | under **SPLIT** | +0 | 4-3 | 45.5 (-115) | 46.5 | 45 ($500) | 26% / 20% | 6366 | follow_move->under (0-0 fit · 40-50 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_value->under (0-0 fit · 20-24 fwd*); pin_move->under (0-0 fit · 32-37 fwd*) |
| Thu 12:00 | FLA@NEB | total | under **SPLIT** | +0 | 4-2 | 47.5 (-115) | 46.5 | 47 ($500) | 34% / 38% | 4765 | money_delta->under (0-0 fit · 14-25 fwd*); follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->under (0-0 fit · 47-54 fwd*); money_moving->under (0-0 fit · 47-54 fwd*); pin_value->under (0-0 fit · 20-24 fwd*) |
| Thu 14:00 | SMU@UCLA | total | over **SPLIT** | +0 | 4-3 | 48.5 (-120) | 50.5 |  | 71% / 72% | 2317 | money_delta->under (0-0 fit · 14-25 fwd*); follow_move->under (0-0 fit · 40-50 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); consensus_gap->over (0-0 fit · 6-9 fwd*) |
| Thu 19:30 | BAY@MIZ | total | under **SPLIT** | +0 | 3-3 | 42.5 (-110) | 45.5 | 42.5 ($500) | 13% / 10% | 3902 | follow_move->under (0-0 fit · 40-50 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_move->under (0-0 fit · 32-37 fwd*) |
| Fri 20:00 | TEX@WF | total | under **SPLIT** | +0 | 4-3 | 50.5 (-114) | 51.5 | 50.5 ($2,000) | 39% / 33% | 8688 | money_delta->under (0-0 fit · 14-25 fwd*); follow_move->under (0-0 fit · 40-50 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_move->under (0-0 fit · 32-37 fwd*) |
| Sat 15:30 | MEM@LT | total | over **SPLIT** | +0 | 4-2 | 55.5 (-106) | 58.5 | 56 ($500) | 51% / 65% | 7446 | follow_move->under (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_value->over (0-0 fit · 20-24 fwd*); pin_move->under (0-0 fit · 32-37 fwd*) |
| Thu 14:00 | SMU@UCLA | moneyline | away **SPLIT** | -2.2 | 3-2 | 198 (+198) | 155 |  | 5% / 13% | 2317 | follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*) |
| Sat 19:30 | ISU@LSU | moneyline | away **SPLIT** | -2.2 | 3-2 | 225 (+225) | 202 |  | 0% / 1% | 2524 | follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*) |
| Fri 20:00 | TEX@WF | moneyline | away **SPLIT** | -5 | 4-2 | -176 (-176) | -166 | -168 ($3,000) | 84% / 86% | 8688 | follow_move->away (0-0 fit · 60-38 fwd*); money_level->away (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->home (0-0 fit · 26-29 fwd*); pin_move->home (0-0 fit · 35-22 fwd*) |
| Fri 20:00 | TEX@WF | spread | away **SPLIT** | -5.3 | 3-3 | -3.5 (-105) | -3.5 | -3 ($5,000) | 21% / 35% | 8688 | money_delta->away (0-0 fit · 21-19 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*); pin_value->home (0-0 fit · 25-24 fwd*); pin_move->home (0-0 fit · 38-33 fwd*) |
| Thu 15:45 | USC@MISS | spread | away **SPLIT** | -7.6 | 3-2 | -1.5 (-106) | -2.5 |  | 36% / 40% | 3296 | money_delta->away (0-0 fit · 21-19 fwd*); follow_move->home (0-0 fit · 45-37 fwd*); money_level->home (0-0 fit · 54-44 fwd*); sharp_gap->away (0-0 fit · 53-48 fwd*); money_moving->away (0-0 fit · 53-48 fwd*) |
| Fri 16:00 | BYU@UGA | spread | home **SPLIT** | -8.3 | 4-2 | -17.5 (-105) | -17 |  | 34% / 35% | 10228 | follow_move->home (0-0 fit · 45-37 fwd*); rlm_quiet->home (0-0 fit · 8-7 fwd*); money_level->away (0-0 fit · 54-44 fwd*); sharp_gap->home (0-0 fit · 53-48 fwd*); money_moving->home (0-0 fit · 53-48 fwd*); consensus_gap->away (0-0 fit · 20-13 fwd*) |
| Tue 14:00 | ECU@SC | moneyline | away **SPLIT** | -9.4 | 4-3 | 480 (+480) | 440 | 463 ($500) | 1% / 28% | 4139 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*); pin_move->home (0-0 fit · 35-22 fwd*) |
| Wed 11:30 | LOU@AUB | moneyline | away **SPLIT** | -9.4 | 4-3 | 245 (+245) | 102 | 233 ($500) | 4% / 9% | 6300 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 60-38 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*); pin_move->home (0-0 fit · 35-22 fwd*) |
| Thu 12:00 | FLA@NEB | moneyline | home **SPLIT** | -9.4 | 7-2 | 126 (+126) | 128 | 125 ($500) **retraced +1.2** | 8% / 18% | 4765 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 60-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); rlm_quiet->home (0-0 fit · 8-16 fwd*); money_level->away (0-0 fit · 72-28 fwd*); sharp_gap->home (0-0 fit · 31-66 fwd*); money_moving->home (0-0 fit · 35-63 fwd*); consensus_gap->home (0-0 fit · 26-29 fwd*); pin_move->away (0-0 fit · 35-22 fwd*) |
| Mon 14:00 | ARMY@VT | total | under | +0 | 7-1 | 46.5 (-110) | 50.5 | 46 ($1,500) | 39% / 40% | 8951 | follow_move->under (0-0 fit · 40-50 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->under (0-0 fit · 47-54 fwd*); money_moving->under (0-0 fit · 47-54 fwd*); consensus_gap->under (0-0 fit · 6-9 fwd*); pin_value->under (0-0 fit · 20-24 fwd*); pin_move->under (0-0 fit · 32-37 fwd*) |
| Mon 17:00 | DUKE@ARI | total | over | +0 | 4-1 | 51.5 (-105) | 50.5 | 51 ($500) | 53% / 64% | 8456 | follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_value->under (0-0 fit · 20-24 fwd*) |
| Tue 21:00 | HOU@ORE | total | over | +0 | 6-0 | 59.5 (-114) | 55.5 | 60 ($500) | 51% / 64% | 8916 | follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_value->over (0-0 fit · 20-24 fwd*); pin_move->over (0-0 fit · 32-37 fwd*) |
| Wed 19:30 | MIA@UTAH | total | over | +0 | 3-1 | 59.5 (-110) | 59.5 |  | 54% / 76% | 7143 | money_delta->under (0-0 fit · 14-25 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*) |
| Thu 15:45 | USC@MISS | total | over | +0 | 5-0 | 63.5 (-115) | 57.5 |  | 47% / 75% | 3296 | money_delta->over (0-0 fit · 14-25 fwd*); follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*) |
| Fri 12:00 | IOWA@ND | total | over | +0 | 5-1 | 43.5 (-110) | 43.5 | 44 ($2,000) | 84% / 86% | 10950 | money_delta->under (0-0 fit · 14-25 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*); pin_value->over (0-0 fit · 20-24 fwd*); pin_move->over (0-0 fit · 32-37 fwd*) |
| Fri 16:00 | BYU@UGA | total | over | +0 | 4-0 | 49.5 (-120) | 48.5 |  | 70% / 87% | 10228 | follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*) |
| Sat 12:00 | OU@WIS | total | over | +0 | 4-0 | 37.5 (-110) | 36.5 | 37.5 ($500) | 90% / 94% | 4038 | follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*) |
| Sat 16:30 | OHIO@NDSU | total | over | +0 | 4-0 | 44.5 (-110) | 43.5 | 44.5 ($500) | 85% / 89% | 1691 | follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*) |
| Sat 19:30 | ISU@LSU | total | over | +0 | 4-0 | 52.5 (-104) | 51.5 |  | 55% / 66% | 2524 | follow_move->over (0-0 fit · 40-50 fwd*); money_level->over (0-0 fit · 55-47 fwd*); sharp_gap->over (0-0 fit · 47-54 fwd*); money_moving->over (0-0 fit · 47-54 fwd*) |
| Fri 16:00 | BYU@UGA | moneyline | away | -2.2 | 6-1 | 640 (+640) | 650 |  | 4% / 42% | 10228 | follow_move->away (0-0 fit · 60-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 72-28 fwd*); sharp_gap->away (0-0 fit · 31-66 fwd*); money_moving->away (0-0 fit · 35-63 fwd*); consensus_gap->away (0-0 fit · 26-29 fwd*) |

