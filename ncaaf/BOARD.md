# NCAAF board

Generated 2026-12-29 12:24 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | BAY@MIZ | spread | away | Pinnacle | 7 -> 3 | **+0.5** | 2.5 | 22% | 2.18 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | BAY@MIZ | moneyline | away | Pinnacle | 232 -> 130 | **+5.2** | 122 | 6% | 1.5 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | FLA@NEB | moneyline | home | Pinnacle | 119 -> 117 | **+0.6** | 120 | 11% | 1.82 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | IOWA@ND | moneyline | away | Pinnacle | 358 -> 307 | **+1.1** | 360 | 5% | 5.0 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | OU@WIS | spread | home | Pinnacle | 5 -> 3 | — | 2.5 | 27% | 2.59 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | OU@WIS | moneyline | home | Pinnacle | 184 -> 129 | — | 130 | 4% | 15.5 | 0-0 fit · 12-38 fwd |
| FanDuel moved vs public | BAY@MIZ | spread | away | FanDuel | 7.5 -> 2.5 | **+0.5** | 2.5 | 22% | 2.18 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | BAY@MIZ | moneyline | away | FanDuel | 275 -> 122 | **+5.2** | 122 | 6% | 1.5 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | BYU@UGA | moneyline | away | FanDuel | 650 -> 640 |  | 640 | 4% | 4.25 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | FLA@NEB | moneyline | home | FanDuel | 128 -> 120 | **+0.6** | 120 | 11% | 1.82 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | MIA@UTAH | moneyline | home | FanDuel | -100 -> -110 |  | -110 | 41% | 1.71 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | OHIO@NDSU | moneyline | away | FanDuel | 350 -> 310 | **+0.5** | 310 | 2% | 48.5 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | OKST@CLEM | spread | home | FanDuel | 1.5 -> -2.5 | — | -2.5 | 44% | 1.7 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | OU@WIS | spread | home | FanDuel | 5.5 -> 2.5 | — | 2.5 | 27% | 2.59 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | OU@WIS | moneyline | home | FanDuel | 205 -> 130 | — | 130 | 4% | 15.5 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | USC@MISS | total | over | FanDuel | 57.5 -> 66.5 |  | 66.5 | 41% | 1.66 | 0-0 fit · 19-44 fwd |

## A  weighted ROI >= +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 14:00 | ECU@SC | spread | home **SPLIT** | +20.9 | 5-3 | -13.5 (-120) | -12.5 | -14 ($5,000) | 65% / 58% | 11339 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->home (0-0 fit · 48-38 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->away (0-0 fit · 55-50 fwd*); money_moving->away (0-0 fit · 55-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->home (0-0 fit · 40-34 fwd*) |
| Wed 11:30 | LOU@AUB | spread | home | +20.9 | 7-0 | -10.5 (-115) | -1.5 | -11 ($2,000) | 61% / 92% | 9476 | follow_move->home (0-0 fit · 48-38 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->home (0-0 fit · 40-34 fwd*) |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 15:00 | PSU@UK | moneyline | home **SPLIT** | +11.6 | 4-2 | -205 (-205) | -156 | -204 ($1,000) | 89% / 87% | 9208 | follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 38-22 fwd*) |
| Sat 15:30 | MEM@LT | moneyline | away **SPLIT** | +11.6 | 3-3 | -410 (-410) | 132 | -394 ($1,000) | 97% / 95% | 8173 | follow_move->away (0-0 fit · 64-38 fwd*); money_level->away (0-0 fit · 76-28 fwd*); sharp_gap->home (0-0 fit · 32-68 fwd*); money_moving->home (0-0 fit · 36-65 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_move->away (0-0 fit · 38-22 fwd*) |
| Wed 19:30 | MIA@UTAH | spread | home | +14.1 | 4-1 | 1.5 (-120) | 1.5 |  | 54% / 60% | 13591 | money_delta->away (0-0 fit · 21-20 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*) |
| Tue 17:30 | OKST@CLEM | moneyline | home | +11.6 | 4-1 | -152 (-152) | -102 | -149 ($3,000) | 79% / 79% | 15681 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 38-22 fwd*) |
| Sat 12:00 | OU@WIS | moneyline | home | +11.6 | 9-0 | 130 (+130) | 205 | 129 ($1,000) | 4% / 62% | 4937 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 64-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->home (0-0 fit · 32-68 fwd*); money_moving->home (0-0 fit · 36-65 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 38-22 fwd*); pin_rlm->home (0-0 fit · 7-20 fwd*) |
| Tue 17:30 | OKST@CLEM | spread | home | +10.7 | 8-0 | -2.5 (-122) | 1.5 | -3 ($5,000) | 44% / 75% | 15681 | money_delta->home (0-0 fit · 21-20 fwd*); follow_move->home (0-0 fit · 48-38 fwd*); rlm_ratio->home (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->home (0-0 fit · 40-34 fwd*) |
| Wed 15:00 | PSU@UK | spread | home | +10.7 | 5-0 | -4.5 (-115) | -2.5 | -4.5 ($2,000) | 66% / 79% | 9208 | follow_move->home (0-0 fit · 48-38 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); pin_move->home (0-0 fit · 40-34 fwd*) |
| Sat 15:30 | MEM@LT | spread | away | +10.7 | 5-1 | -10.5 (-104) | 3.5 | -9.5 ($2,000) | 59% / 81% | 8173 | follow_move->away (0-0 fit · 48-38 fwd*); money_level->away (0-0 fit · 56-46 fwd*); sharp_gap->away (0-0 fit · 55-50 fwd*); money_moving->away (0-0 fit · 55-50 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->away (0-0 fit · 40-34 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 19:30 | ISU@LSU | spread | home **SPLIT** | +9.2 | 4-3 | -6.5 (-124) | -7.5 |  | 81% / 88% | 2892 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->away (0-0 fit · 48-38 fwd*); rlm_quiet->away (0-0 fit · 8-7 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*) |
| Fri 12:00 | IOWA@ND | spread | home **SPLIT** | +7.3 | 6-2 | -9.5 (-130) | -10.5 | -10 ($10,000) **retraced +1** | 42% / 60% | 17054 | money_delta->home (0-0 fit · 21-20 fwd*); follow_move->away (0-0 fit · 48-38 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->away (0-0 fit · 40-34 fwd*) |
| Thu 19:30 | BAY@MIZ | moneyline | away **SPLIT** | +4.6 | 7-2 | 122 (+122) | 275 | 130 ($1,000) **retraced +5.2** | 6% / 9% | 4771 | follow_move->away (0-0 fit · 64-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_move->away (0-0 fit · 38-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Fri 12:00 | IOWA@ND | moneyline | away **SPLIT** | +4.6 | 6-2 | 360 (+360) | 330 | 307 ($5,000) **retraced +1.1** | 5% / 25% | 17054 | follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_value->away (0-0 fit · 3-12 fwd*); pin_move->away (0-0 fit · 38-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Fri 20:00 | TEX@WF | moneyline | home **SPLIT** | +4.6 | 4-2 | 142 (+142) | 140 | 142 ($5,000) | 16% / 19% | 14681 | follow_move->away (0-0 fit · 64-38 fwd*); money_level->away (0-0 fit · 76-28 fwd*); sharp_gap->home (0-0 fit · 32-68 fwd*); money_moving->home (0-0 fit · 36-65 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 38-22 fwd*) |
| Sat 12:00 | OU@WIS | spread | home **SPLIT** | +0.5 | 7-2 | 2.5 (+104) | 5.5 | 3 ($2,000) | 27% / 70% | 4937 | follow_move->home (0-0 fit · 48-38 fwd*); rlm_ratio->home (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); consensus_gap->away (0-0 fit · 22-13 fwd*); pin_value->away (0-0 fit · 27-25 fwd*); pin_move->home (0-0 fit · 40-34 fwd*); pin_rlm->home (0-0 fit · 4-3 fwd*) |
| Thu 14:00 | SMU@UCLA | spread | home | +8.8 | 4-1 | -7.5 (-105) | -4.5 |  | 61% / 76% | 6043 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->home (0-0 fit · 48-38 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*) |
| Thu 15:45 | USC@MISS | spread | home | +8.8 | 4-0 | -1.5 (-115) | 2.5 |  | 63% / 93% | 5073 | follow_move->home (0-0 fit · 48-38 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*) |
| Thu 12:00 | FLA@NEB | spread | away | +3.9 | 3-0 | -2.5 (-114) | -2.5 | -2.5 ($2,000) | 72% / 85% | 6507 | money_level->away (0-0 fit · 56-46 fwd*); sharp_gap->away (0-0 fit · 55-50 fwd*); money_moving->away (0-0 fit · 55-50 fwd*) |
| Tue 21:00 | HOU@ORE | moneyline | home | +3.5 | 2-0 | -194 (-194) | -176 | -191 ($3,000) | 90% / 90% | 14358 | follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*) |
| Wed 19:30 | MIA@UTAH | moneyline | home | +3.5 | 6-1 | -110 (-110) | -100 |  | 41% / 70% | 13591 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 64-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->home (0-0 fit · 32-68 fwd*); money_moving->home (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Thu 15:45 | USC@MISS | moneyline | home | +3.5 | 4-1 | -130 (-130) | 116 |  | 51% / 77% | 5073 | follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->home (0-0 fit · 32-68 fwd*); money_moving->home (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Tue 21:00 | HOU@ORE | spread | away | +2.9 | 3-1 | 3.5 (-100) | 4.5 | 3.5 ($5,000) | 41% / 41% | 14358 | follow_move->away (0-0 fit · 48-38 fwd*); rlm_quiet->away (0-0 fit · 8-7 fwd*); money_level->home (0-0 fit · 56-46 fwd*); pin_move->away (0-0 fit · 40-34 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 14:00 | ECU@SC | total | over **SPLIT** | +0 | 5-3 | 47.5 (-105) | 44.5 | 47 ($2,000) | 59% / 64% | 11339 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*); consensus_gap->under (0-0 fit · 6-10 fwd*); pin_value->under (0-0 fit · 21-26 fwd*); pin_move->over (0-0 fit · 33-39 fwd*) |
| Tue 17:30 | OKST@CLEM | total | under **SPLIT** | +0 | 4-2 | 49.5 (-106) | 49.5 | 50.5 ($2,000) **retraced +1.5** | 48% / 58% | 15681 | money_delta->under (0-0 fit · 15-25 fwd*); money_level->under (0-0 fit · 56-50 fwd*); sharp_gap->under (0-0 fit · 48-57 fwd*); money_moving->under (0-0 fit · 48-57 fwd*); pin_value->over (0-0 fit · 21-26 fwd*); pin_move->over (0-0 fit · 33-39 fwd*) |
| Tue 21:00 | HOU@ORE | total | over **SPLIT** | +0 | 5-2 | 61.5 (-106) | 55.5 | 60 ($2,000) | 45% / 64% | 14358 | follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*); consensus_gap->under (0-0 fit · 6-10 fwd*); pin_value->under (0-0 fit · 21-26 fwd*); pin_move->over (0-0 fit · 33-39 fwd*) |
| Wed 11:30 | LOU@AUB | total | over **SPLIT** | +0 | 4-3 | 49.5 (-110) | 53.5 | 50 ($1,000) | 63% / 71% | 9476 | follow_move->under (0-0 fit · 40-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*); pin_value->over (0-0 fit · 21-26 fwd*); pin_move->under (0-0 fit · 33-39 fwd*) |
| Wed 15:00 | PSU@UK | total | under **SPLIT** | +0 | 6-2 | 44.5 (-105) | 46.5 | 45 ($1,000) | 33% / 37% | 9208 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->under (0-0 fit · 40-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->under (0-0 fit · 48-57 fwd*); money_moving->under (0-0 fit · 48-57 fwd*); pin_value->over (0-0 fit · 21-26 fwd*); pin_move->under (0-0 fit · 33-39 fwd*) |
| Thu 12:00 | FLA@NEB | total | under **SPLIT** | +0 | 2-2 | 47.5 (-115) | 46.5 | 47 ($1,000) | 40% / 40% | 6507 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); pin_value->under (0-0 fit · 21-26 fwd*) |
| Thu 14:00 | SMU@UCLA | total | under **SPLIT** | +0 | 3-3 | 48.5 (-100) | 50.5 |  | 38% / 36% | 6043 | money_delta->under (0-0 fit · 15-25 fwd*); follow_move->under (0-0 fit · 40-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*) |
| Thu 19:30 | BAY@MIZ | total | under **SPLIT** | +0 | 3-3 | 42.5 (-110) | 45.5 | 42.5 ($1,000) | 23% / 16% | 4771 | follow_move->under (0-0 fit · 40-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*); pin_move->under (0-0 fit · 33-39 fwd*) |
| Sat 15:30 | MEM@LT | total | over **SPLIT** | +0 | 5-2 | 55.5 (-106) | 58.5 | 56 ($1,000) | 45% / 59% | 8173 | money_delta->over (0-0 fit · 15-25 fwd*); follow_move->under (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*); pin_value->over (0-0 fit · 21-26 fwd*); pin_move->under (0-0 fit · 33-39 fwd*) |
| Thu 14:00 | SMU@UCLA | moneyline | away **SPLIT** | -3.5 | 3-2 | 235 (+235) | 155 |  | 5% / 12% | 6043 | follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Sat 19:30 | ISU@LSU | moneyline | away **SPLIT** | -3.5 | 4-2 | 225 (+225) | 202 |  | 1% / 10% | 2892 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Fri 20:00 | TEX@WF | spread | away **SPLIT** | -5.8 | 3-3 | -3.5 (-105) | -3.5 | -3 ($7,500) | 16% / 33% | 14681 | money_delta->away (0-0 fit · 21-20 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->away (0-0 fit · 55-50 fwd*); money_moving->away (0-0 fit · 55-50 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->home (0-0 fit · 40-34 fwd*) |
| Thu 19:30 | BAY@MIZ | spread | away **SPLIT** | -7.3 | 7-3 | 2.5 (-100) | 7.5 | 3 ($2,000) | 22% / 48% | 4771 | money_delta->away (0-0 fit · 21-20 fwd*); follow_move->away (0-0 fit · 48-38 fwd*); rlm_ratio->away (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->away (0-0 fit · 55-50 fwd*); money_moving->away (0-0 fit · 55-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->away (0-0 fit · 40-34 fwd*); pin_rlm->away (0-0 fit · 4-3 fwd*) |
| Fri 16:00 | BYU@UGA | spread | home **SPLIT** | -9.2 | 2-2 | -17.5 (-106) | -17 |  | 34% / 34% | 15585 | follow_move->home (0-0 fit · 48-38 fwd*); rlm_quiet->home (0-0 fit · 8-7 fwd*); money_level->away (0-0 fit · 56-46 fwd*); consensus_gap->away (0-0 fit · 22-13 fwd*) |
| Tue 14:00 | ECU@SC | moneyline | away **SPLIT** | -11.6 | 4-3 | 460 (+460) | 440 | 452 ($3,000) | 2% / 21% | 11339 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 38-22 fwd*) |
| Wed 11:30 | LOU@AUB | moneyline | away **SPLIT** | -11.6 | 4-3 | 340 (+340) | 102 | 316 ($1,000) | 4% / 5% | 9476 | follow_move->home (0-0 fit · 64-38 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_value->away (0-0 fit · 3-12 fwd*); pin_move->home (0-0 fit · 38-22 fwd*) |
| Wed 19:30 | MIA@UTAH | total | over | +0 | 4-0 | 60.5 (-108) | 59.5 |  | 46% / 72% | 13591 | follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*) |
| Thu 15:45 | USC@MISS | total | over | +0 | 5-0 | 66.5 (-105) | 57.5 |  | 41% / 68% | 5073 | follow_move->over (0-0 fit · 40-52 fwd*); rlm_ratio->over (0-0 fit · 3-17 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*) |
| Fri 12:00 | IOWA@ND | total | over | +0 | 5-1 | 43.5 (-110) | 43.5 | 44 ($3,000) | 69% / 79% | 17054 | money_delta->under (0-0 fit · 15-25 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*); pin_value->over (0-0 fit · 21-26 fwd*); pin_move->over (0-0 fit · 33-39 fwd*) |
| Fri 16:00 | BYU@UGA | total | over | +0 | 4-0 | 49.5 (-120) | 48.5 |  | 58% / 87% | 15585 | follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*) |
| Fri 20:00 | TEX@WF | total | under | +0 | 5-0 | 45.5 (-116) | 51.5 | 45.5 ($3,000) | 51% / 95% | 14681 | follow_move->under (0-0 fit · 40-52 fwd*); money_level->under (0-0 fit · 56-50 fwd*); sharp_gap->under (0-0 fit · 48-57 fwd*); money_moving->under (0-0 fit · 48-57 fwd*); pin_move->under (0-0 fit · 33-39 fwd*) |
| Sat 12:00 | OU@WIS | total | over | +0 | 4-0 | 37.5 (-110) | 36.5 | 37.5 ($1,000) | 84% / 90% | 4937 | follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*) |
| Sat 16:30 | OHIO@NDSU | total | over | +0 | 4-0 | 44.5 (-110) | 43.5 | 44.5 ($1,000) | 75% / 84% | 2095 | follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*) |
| Sat 19:30 | ISU@LSU | total | over | +0 | 4-0 | 52.5 (-104) | 51.5 |  | 49% / 56% | 2892 | follow_move->over (0-0 fit · 40-52 fwd*); money_level->over (0-0 fit · 56-50 fwd*); sharp_gap->over (0-0 fit · 48-57 fwd*); money_moving->over (0-0 fit · 48-57 fwd*) |
| Thu 12:00 | FLA@NEB | moneyline | home | -3.5 | 8-1 | 120 (+120) | 128 | 117 ($1,000) | 11% / 20% | 6507 | money_delta->home (0-0 fit · 11-28 fwd*); follow_move->home (0-0 fit · 64-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); rlm_quiet->home (0-0 fit · 8-16 fwd*); money_level->away (0-0 fit · 76-28 fwd*); sharp_gap->home (0-0 fit · 32-68 fwd*); money_moving->home (0-0 fit · 36-65 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_rlm->home (0-0 fit · 7-20 fwd*) |
| Fri 16:00 | BYU@UGA | moneyline | away | -3.5 | 6-1 | 640 (+640) | 650 |  | 4% / 17% | 15585 | follow_move->away (0-0 fit · 64-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Sat 16:30 | OHIO@NDSU | spread | home | -4.4 | 4-1 | -10.5 (-106) | -10.5 | -10.5 ($2,000) | 58% / 69% | 2095 | money_level->home (0-0 fit · 56-46 fwd*); sharp_gap->home (0-0 fit · 55-50 fwd*); money_moving->home (0-0 fit · 55-50 fwd*); consensus_gap->away (0-0 fit · 22-13 fwd*); pin_move->home (0-0 fit · 40-34 fwd*) |
| Sat 16:30 | OHIO@NDSU | moneyline | away | -4.6 | 6-1 | 310 (+310) | 350 | 325 ($1,000) | 2% / 97% | 2095 | money_delta->away (0-0 fit · 11-28 fwd*); follow_move->away (0-0 fit · 64-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); money_level->away (0-0 fit · 76-28 fwd*); sharp_gap->away (0-0 fit · 32-68 fwd*); money_moving->away (0-0 fit · 36-65 fwd*); pin_move->home (0-0 fit · 38-22 fwd*) |

