# NCAAF board

Generated 2026-12-29 23:46 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | BAY@MIZ | spread | away | Pinnacle | 7 -> 3 | **+0.5** | 2.5 | 21% | 2.14 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | BAY@MIZ | moneyline | away | Pinnacle | 232 -> 125 | **+4.1** | 125 | 6% | 1.83 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | FLA@NEB | moneyline | home | Pinnacle | 119 -> 113 | — | 114 | 11% | 1.73 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | IOWA@ND | moneyline | away | Pinnacle | 358 -> 307 | **+1.1** | 340 | 5% | 5.0 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | OU@WIS | spread | home | Pinnacle | 5 -> 2.5 | — | 2.5 | 25% | 2.64 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | OU@WIS | moneyline | home | Pinnacle | 184 -> 120 | — | 116 | 5% | 12.0 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | PSU@UK | spread | away | Pinnacle | 3.5 -> 1.5 | — | 2.5 | 34% | 1.29 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | PSU@UK | moneyline | away | Pinnacle | 150 -> 104 | — | 108 | 11% | 3.27 | 0-0 fit · 12-38 fwd |
| PINNACLE moved vs public | TEX@WF | moneyline | home | Pinnacle | 155 -> 142 | — | 138 | 15% | 1.2 | 0-0 fit · 12-38 fwd |
| FanDuel moved vs public | BAY@MIZ | spread | away | FanDuel | 7.5 -> 2.5 | **+0.5** | 2.5 | 21% | 2.14 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | BAY@MIZ | moneyline | away | FanDuel | 275 -> 125 | **+4.1** | 125 | 6% | 1.83 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | BYU@UGA | moneyline | away | FanDuel | 650 -> 660 |  | 660 | 4% | 4.25 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | FLA@NEB | moneyline | home | FanDuel | 128 -> 114 | — | 114 | 11% | 1.73 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | MIA@UTAH | moneyline | home | FanDuel | -100 -> -110 |  | -110 | 42% | 1.67 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | OHIO@NDSU | moneyline | away | FanDuel | 350 -> 300 | **+1.1** | 300 | 2% | 48.0 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | OU@WIS | spread | home | FanDuel | 5.5 -> 2.5 | — | 2.5 | 25% | 2.64 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | OU@WIS | moneyline | home | FanDuel | 205 -> 116 | — | 116 | 5% | 12.0 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | PSU@UK | moneyline | away | FanDuel | 130 -> 108 | — | 108 | 11% | 3.27 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | TEX@WF | moneyline | home | FanDuel | 140 -> 138 | — | 138 | 15% | 1.2 | 0-0 fit · 19-44 fwd |
| FanDuel moved vs public | USC@MISS | total | over | FanDuel | 57.5 -> 67.5 |  | 67.5 | 42% | 1.88 | 0-0 fit · 19-44 fwd |

## A  weighted ROI >= +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 21:00 | HOU@ORE | spread | home | +20.5 | 7-0 | -5.5 (-116) | -4.5 | -6 ($10,000) | 56% / 68% | 34664 | follow_move->home (0-0 fit · 48-39 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->home (0-0 fit · 40-35 fwd*) |
| Wed 11:30 | LOU@AUB | spread | home | +20.5 | 6-0 | -13.5 (-122) | -1.5 | -13.5 ($3,000) | 62% / 92% | 11470 | follow_move->home (0-0 fit · 48-39 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_move->home (0-0 fit · 40-35 fwd*) |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 15:30 | MEM@LT | moneyline | away **SPLIT** | +11.8 | 3-3 | -400 (-400) | 132 | -409 ($1,250) | 97% / 95% | 9011 | follow_move->away (0-0 fit · 65-38 fwd*); money_level->away (0-0 fit · 77-28 fwd*); sharp_gap->home (0-0 fit · 32-69 fwd*); money_moving->home (0-0 fit · 36-66 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*); pin_move->away (0-0 fit · 39-22 fwd*) |
| Fri 12:00 | IOWA@ND | spread | home **SPLIT** | +10.9 | 6-2 | -9.5 (-124) | -10.5 | -10 ($10,000) **retraced +1** | 45% / 60% | 19720 | money_delta->home (0-0 fit · 22-20 fwd*); follow_move->away (0-0 fit · 48-39 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->away (0-0 fit · 40-35 fwd*) |
| Sat 12:00 | OU@WIS | moneyline | home | +11.8 | 7-1 | 116 (+116) | 205 | 120 ($1,250) | 5% / 60% | 5649 | follow_move->home (0-0 fit · 65-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->home (0-0 fit · 32-69 fwd*); money_moving->home (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 39-22 fwd*); pin_rlm->home (0-0 fit · 7-20 fwd*) |
| Sat 12:00 | OU@WIS | spread | home | +10.3 | 7-0 | 2.5 (-110) | 5.5 | 2.5 ($2,500) | 25% / 66% | 5649 | follow_move->home (0-0 fit · 48-39 fwd*); rlm_ratio->home (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*); pin_move->home (0-0 fit · 40-35 fwd*); pin_rlm->home (0-0 fit · 4-3 fwd*) |
| Sat 15:30 | MEM@LT | spread | away | +10.3 | 5-1 | -10.5 (-104) | 3.5 | -10 ($2,500) | 61% / 87% | 9011 | follow_move->away (0-0 fit · 48-39 fwd*); money_level->away (0-0 fit · 57-46 fwd*); sharp_gap->away (0-0 fit · 56-50 fwd*); money_moving->away (0-0 fit · 56-50 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->away (0-0 fit · 40-35 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 12:00 | IOWA@ND | moneyline | away **SPLIT** | +4.6 | 6-2 | 340 (+340) | 330 | 307 ($5,000) **retraced +1.1** | 5% / 25% | 19720 | follow_move->home (0-0 fit · 65-38 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_value->away (0-0 fit · 3-12 fwd*); pin_move->away (0-0 fit · 39-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Fri 20:00 | TEX@WF | moneyline | home **SPLIT** | +4.6 | 7-2 | 138 (+138) | 140 | 142 ($5,000) | 15% / 18% | 16706 | follow_move->home (0-0 fit · 65-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); rlm_quiet->home (0-0 fit · 8-16 fwd*); money_level->away (0-0 fit · 77-28 fwd*); sharp_gap->home (0-0 fit · 32-69 fwd*); money_moving->home (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 39-22 fwd*); pin_rlm->home (0-0 fit · 7-20 fwd*) |
| Fri 16:00 | BYU@UGA | spread | away **SPLIT** | +1.5 | 3-2 | 17.5 (-112) | 17 |  | 63% / 64% | 17862 | follow_move->home (0-0 fit · 48-39 fwd*); rlm_quiet->home (0-0 fit · 8-7 fwd*); money_level->away (0-0 fit · 57-46 fwd*); sharp_gap->away (0-0 fit · 56-50 fwd*); money_moving->away (0-0 fit · 56-50 fwd*) |
| Thu 14:00 | SMU@UCLA | spread | home | +9.5 | 4-1 | -7.5 (-114) | -4.5 |  | 62% / 71% | 7769 | money_delta->away (0-0 fit · 22-20 fwd*); follow_move->home (0-0 fit · 48-39 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*) |
| Thu 15:45 | USC@MISS | spread | home | +9.5 | 4-0 | -3.5 (-105) | 2.5 |  | 65% / 91% | 6876 | follow_move->home (0-0 fit · 48-39 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*) |
| Wed 19:30 | MIA@UTAH | spread | home | +5.5 | 3-1 | 1.5 (-120) | 1.5 |  | 51% / 58% | 19038 | money_delta->away (0-0 fit · 22-20 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*) |
| Thu 12:00 | FLA@NEB | spread | away | +5.5 | 3-0 | -2.5 (-114) | -2.5 | -2.5 ($2,000) | 71% / 84% | 7638 | money_level->away (0-0 fit · 57-46 fwd*); sharp_gap->away (0-0 fit · 56-50 fwd*); money_moving->away (0-0 fit · 56-50 fwd*) |
| Wed 15:00 | PSU@UK | moneyline | away | +4.6 | 7-1 | 108 (+108) | 130 | 104 ($2,000) | 11% / 36% | 12096 | follow_move->away (0-0 fit · 65-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); pin_move->away (0-0 fit · 39-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Thu 12:00 | FLA@NEB | moneyline | home | +4.6 | 8-1 | 114 (+114) | 128 | 113 ($1,000) | 11% / 19% | 7638 | money_delta->home (0-0 fit · 11-29 fwd*); follow_move->home (0-0 fit · 65-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); rlm_quiet->home (0-0 fit · 8-16 fwd*); money_level->away (0-0 fit · 77-28 fwd*); sharp_gap->home (0-0 fit · 32-69 fwd*); money_moving->home (0-0 fit · 36-66 fwd*); pin_move->home (0-0 fit · 39-22 fwd*); pin_rlm->home (0-0 fit · 7-20 fwd*) |
| Thu 19:30 | BAY@MIZ | moneyline | away | +4.6 | 8-1 | 125 (+125) | 275 | 125 ($1,250) **retraced +4.1** | 6% / 11% | 5775 | follow_move->away (0-0 fit · 65-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_move->away (0-0 fit · 39-22 fwd*); pin_rlm->away (0-0 fit · 7-20 fwd*) |
| Wed 19:30 | MIA@UTAH | moneyline | home | +3.6 | 6-0 | -110 (-110) | -100 |  | 42% / 70% | 19038 | money_delta->home (0-0 fit · 11-29 fwd*); follow_move->home (0-0 fit · 65-38 fwd*); rlm_ratio->home (0-0 fit · 10-18 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->home (0-0 fit · 32-69 fwd*); money_moving->home (0-0 fit · 36-66 fwd*) |
| Thu 15:45 | USC@MISS | moneyline | home | +3.6 | 4-1 | -170 (-170) | 116 |  | 56% / 90% | 6876 | follow_move->home (0-0 fit · 65-38 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->home (0-0 fit · 32-69 fwd*); money_moving->home (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Sat 16:30 | OHIO@NDSU | moneyline | away | +3.6 | 6-1 | 300 (+300) | 350 | 315 ($1,250) **retraced +1.1** | 2% / 96% | 2549 | money_delta->away (0-0 fit · 11-29 fwd*); follow_move->away (0-0 fit · 65-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); money_level->away (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 12:00 | FLA@NEB | total | over **SPLIT** | +0 | 4-2 | 47.5 (-110) | 46.5 | 47 ($1,000) | 59% / 60% | 7638 | money_delta->under (0-0 fit · 15-26 fwd*); follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); pin_value->under (0-0 fit · 21-27 fwd*) |
| Thu 14:00 | SMU@UCLA | total | under **SPLIT** | +0 | 4-3 | 49.5 (-115) | 50.5 |  | 38% / 37% | 7769 | money_delta->under (0-0 fit · 15-26 fwd*); follow_move->under (0-0 fit · 41-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); consensus_gap->under (0-0 fit · 6-10 fwd*) |
| Thu 19:30 | BAY@MIZ | total | under **SPLIT** | +0 | 5-3 | 43.5 (-114) | 45.5 | 42.5 ($1,250) | 24% / 17% | 5775 | follow_move->under (0-0 fit · 41-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); consensus_gap->under (0-0 fit · 6-10 fwd*); pin_value->under (0-0 fit · 21-27 fwd*); pin_move->under (0-0 fit · 34-39 fwd*) |
| Fri 12:00 | IOWA@ND | total | over **SPLIT** | +0 | 5-2 | 44.5 (-104) | 43.5 | 44 ($3,000) | 68% / 79% | 19720 | money_delta->under (0-0 fit · 15-26 fwd*); follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); pin_value->under (0-0 fit · 21-27 fwd*); pin_move->over (0-0 fit · 34-39 fwd*) |
| Sat 15:30 | MEM@LT | total | over **SPLIT** | +0 | 5-2 | 55.5 (-114) | 58.5 | 56 ($1,250) | 45% / 67% | 9011 | money_delta->over (0-0 fit · 15-26 fwd*); follow_move->under (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); pin_value->over (0-0 fit · 21-27 fwd*); pin_move->under (0-0 fit · 34-39 fwd*) |
| Sat 19:30 | ISU@LSU | spread | away **SPLIT** | -1.5 | 3-3 | 6.5 (-106) | 7.5 |  | 19% / 12% | 3438 | money_delta->away (0-0 fit · 22-20 fwd*); follow_move->away (0-0 fit · 48-39 fwd*); rlm_quiet->away (0-0 fit · 8-7 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*) |
| Thu 14:00 | SMU@UCLA | moneyline | away **SPLIT** | -3.6 | 3-2 | 250 (+250) | 155 |  | 5% / 11% | 7769 | follow_move->home (0-0 fit · 65-38 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Sat 19:30 | ISU@LSU | moneyline | away **SPLIT** | -3.6 | 3-3 | 202 (+202) | 202 |  | 1% / 9% | 3438 | money_delta->away (0-0 fit · 11-29 fwd*); follow_move->home (0-0 fit · 65-38 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->home (0-0 fit · 27-30 fwd*) |
| Fri 20:00 | TEX@WF | spread | away **SPLIT** | -4.3 | 3-3 | -3.5 (-104) | -3.5 | -3 ($7,500) | 21% / 44% | 16706 | money_delta->away (0-0 fit · 22-20 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->away (0-0 fit · 56-50 fwd*); money_moving->away (0-0 fit · 56-50 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->home (0-0 fit · 40-35 fwd*) |
| Thu 19:30 | BAY@MIZ | spread | away **SPLIT** | -8.9 | 7-3 | 2.5 (-100) | 7.5 | 3 ($2,500) | 21% / 45% | 5775 | money_delta->away (0-0 fit · 22-20 fwd*); follow_move->away (0-0 fit · 48-39 fwd*); rlm_ratio->away (0-0 fit · 6-9 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->away (0-0 fit · 56-50 fwd*); money_moving->away (0-0 fit · 56-50 fwd*); consensus_gap->home (0-0 fit · 22-13 fwd*); pin_value->home (0-0 fit · 27-25 fwd*); pin_move->away (0-0 fit · 40-35 fwd*); pin_rlm->away (0-0 fit · 4-3 fwd*) |
| Tue 21:00 | HOU@ORE | moneyline | away **SPLIT** | -11.8 | 4-3 | 198 (+198) | 142 | 197 ($5,000) | 12% / 18% | 34664 | money_delta->away (0-0 fit · 11-29 fwd*); follow_move->home (0-0 fit · 65-38 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_move->home (0-0 fit · 39-22 fwd*) |
| Wed 11:30 | LOU@AUB | moneyline | away **SPLIT** | -11.8 | 5-3 | 420 (+420) | 102 | 361 ($2,000) | 4% / 10% | 11470 | money_delta->away (0-0 fit · 11-29 fwd*); follow_move->home (0-0 fit · 65-38 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*); pin_value->away (0-0 fit · 3-12 fwd*); pin_move->home (0-0 fit · 39-22 fwd*) |
| Tue 21:00 | HOU@ORE | total | over | +0 | 6-0 | 59.5 (-105) | 55.5 | 60 ($3,000) | 50% / 73% | 34664 | follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); pin_value->over (0-0 fit · 21-27 fwd*); pin_move->over (0-0 fit · 34-39 fwd*) |
| Wed 11:30 | LOU@AUB | total | under | +0 | 7-1 | 50.5 (-105) | 53.5 | 50 ($1,000) | 37% / 42% | 11470 | money_delta->under (0-0 fit · 15-26 fwd*); follow_move->under (0-0 fit · 41-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->under (0-0 fit · 49-57 fwd*); money_moving->under (0-0 fit · 49-57 fwd*); pin_value->under (0-0 fit · 21-27 fwd*); pin_move->under (0-0 fit · 34-39 fwd*) |
| Wed 15:00 | PSU@UK | total | under | +0 | 6-1 | 43.5 (-115) | 46.5 | 43.5 ($1,000) | 33% / 37% | 12096 | money_delta->under (0-0 fit · 15-26 fwd*); follow_move->under (0-0 fit · 41-52 fwd*); rlm_quiet->under (0-0 fit · 13-14 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->under (0-0 fit · 49-57 fwd*); money_moving->under (0-0 fit · 49-57 fwd*); pin_move->under (0-0 fit · 34-39 fwd*) |
| Wed 19:30 | MIA@UTAH | total | over | +0 | 5-0 | 62.5 (-110) | 59.5 |  | 46% / 75% | 19038 | follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); consensus_gap->over (0-0 fit · 6-10 fwd*) |
| Thu 15:45 | USC@MISS | total | over | +0 | 6-1 | 67.5 (-110) | 57.5 |  | 42% / 79% | 6876 | money_delta->over (0-0 fit · 15-26 fwd*); follow_move->over (0-0 fit · 41-52 fwd*); rlm_ratio->over (0-0 fit · 3-17 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); consensus_gap->under (0-0 fit · 6-10 fwd*) |
| Fri 16:00 | BYU@UGA | total | over | +0 | 4-0 | 49.5 (-116) | 48.5 |  | 59% / 88% | 17862 | follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*) |
| Fri 20:00 | TEX@WF | total | under | +0 | 5-1 | 43.5 (-110) | 51.5 | 44.5 ($3,000) | 50% / 91% | 16706 | follow_move->under (0-0 fit · 41-52 fwd*); money_level->under (0-0 fit · 57-50 fwd*); sharp_gap->under (0-0 fit · 49-57 fwd*); money_moving->under (0-0 fit · 49-57 fwd*); pin_value->over (0-0 fit · 21-27 fwd*); pin_move->under (0-0 fit · 34-39 fwd*) |
| Sat 12:00 | OU@WIS | total | over | +0 | 5-0 | 38.5 (-106) | 36.5 | 38.5 ($1,250) | 83% / 90% | 5649 | follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*); pin_move->over (0-0 fit · 34-39 fwd*) |
| Sat 16:30 | OHIO@NDSU | total | over | +0 | 4-0 | 44.5 (-116) | 43.5 | 44.5 ($1,250) | 75% / 85% | 2549 | follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*) |
| Sat 19:30 | ISU@LSU | total | over | +0 | 4-0 | 52.5 (-114) | 51.5 |  | 48% / 57% | 3438 | follow_move->over (0-0 fit · 41-52 fwd*); money_level->over (0-0 fit · 57-50 fwd*); sharp_gap->over (0-0 fit · 49-57 fwd*); money_moving->over (0-0 fit · 49-57 fwd*) |
| Wed 15:00 | PSU@UK | spread | away | -2.7 | 6-1 | 2.5 (-115) | 2.5 | 1.5 ($3,000) | 34% / 44% | 12096 | money_delta->away (0-0 fit · 22-20 fwd*); money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->away (0-0 fit · 56-50 fwd*); money_moving->away (0-0 fit · 56-50 fwd*); pin_value->away (0-0 fit · 27-25 fwd*); pin_move->away (0-0 fit · 40-35 fwd*); pin_rlm->away (0-0 fit · 4-3 fwd*) |
| Fri 16:00 | BYU@UGA | moneyline | away | -3.6 | 6-1 | 660 (+660) | 650 |  | 4% / 17% | 17862 | follow_move->away (0-0 fit · 65-38 fwd*); rlm_ratio->away (0-0 fit · 10-18 fwd*); rlm_quiet->away (0-0 fit · 8-16 fwd*); money_level->home (0-0 fit · 77-28 fwd*); sharp_gap->away (0-0 fit · 32-69 fwd*); money_moving->away (0-0 fit · 36-66 fwd*); consensus_gap->away (0-0 fit · 27-30 fwd*) |
| Sat 16:30 | OHIO@NDSU | spread | home | -3.9 | 4-1 | -10.5 (-106) | -10.5 | -10.5 ($2,500) | 61% / 77% | 2549 | money_level->home (0-0 fit · 57-46 fwd*); sharp_gap->home (0-0 fit · 56-50 fwd*); money_moving->home (0-0 fit · 56-50 fwd*); consensus_gap->away (0-0 fit · 22-13 fwd*); pin_move->home (0-0 fit · 40-35 fwd*) |

