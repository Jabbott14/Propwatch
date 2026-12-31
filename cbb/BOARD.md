# CBB board

Generated 2026-12-31 00:08 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | DUKE@GT | total | under | Pinnacle | 155 -> 150 | — | 150.5 | 15% | 3.8 | 141-167 fit · 271-353 fwd |
| PINNACLE moved vs public | ECU@MEM | moneyline | away | Pinnacle | 1033 -> 1028 | — | 1100 | 1% | 3.0 | 141-167 fit · 271-353 fwd |
| PINNACLE moved vs public | LOU@VT | moneyline | home | Pinnacle | 100 -> -103 | **+0.7** | -102 | 34% | 1.62 | 141-167 fit · 271-353 fwd |
| FanDuel moved vs public | DUKE@GT | total | under | FanDuel | 155.5 -> 150.5 | — | 150.5 | 15% | 3.8 | 203-228 fit · 376-508 fwd |
| FanDuel moved vs public | ECU@MEM | moneyline | away | FanDuel | 1400 -> 1100 | — | 1100 | 1% | 3.0 | 203-228 fit · 376-508 fwd |
| FanDuel moved vs public | LINW@SIUE | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 13% | 1.77 | 203-228 fit · 376-508 fwd |
| FanDuel moved vs public | LINW@SIUE | total | under | FanDuel | 139.5 -> 138.5 | — | 138.5 | 15% | 1.93 | 203-228 fit · 376-508 fwd |
| FanDuel moved vs public | TULN@UAB | moneyline | away | FanDuel | 183 -> 142 |  | 142 | 6% | 1.5 | 203-228 fit · 376-508 fwd |
| FanDuel moved vs public | USM@GAST | moneyline | away | FanDuel | 310 -> 255 |  | 255 | 1% | 83.0 | 203-228 fit · 376-508 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 19:30 | DUKE@GT | total | under | +14.2 | 9-0 | 150.5 (-115) | 155.5 | 150 ($1,500) | 15% / 57% | 3160 | money_delta->under (147-135 fit · 265-232 fwd*); follow_move->under (301-305 fit · 608-575 fwd*); rlm_ratio->under (122-104 fit · 208-185 fwd*); money_level->under (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*); pin_value->under (181-161 fit · 386-322 fwd*); pin_move->under (202-195 fit · 425-389 fwd*); pin_rlm->under (77-66 fit · 137-106 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 20:00 | CSU@WIS | moneyline | home **SPLIT** | +4.4 | 3-2 | -650 (-650) | -465 | -620 ($3,000) | 98% / 96% | 2266 | follow_move->home (321-205 fit · 570-584 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*); pin_move->home (104-106 fit · 248-272 fwd*) |
| Wed 20:00 | LOU@VT | total | over **SPLIT** | +3.3 | 4-3 | 145.5 (-115) | 147.5 | 146.5 ($1,500) | 76% / 83% | 4033 | follow_move->under (301-305 fit · 608-575 fwd*); rlm_quiet->under (88-108 fit · 255-248 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->over (328-345 fit · 648-664 fwd*); money_moving->over (323-353 fit · 645-675 fwd*); pin_value->over (181-161 fit · 386-322 fwd*); pin_move->under (202-195 fit · 425-389 fwd*) |
| Wed 21:30 | ECU@MEM | total | under **SPLIT** | +3.3 | 4-3 | 157.5 (-110) | 158.5 | 157 ($1,500) | 41% / 33% | 1666 | follow_move->under (301-305 fit · 608-575 fwd*); rlm_quiet->under (88-108 fit · 255-248 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->over (328-345 fit · 648-664 fwd*); money_moving->over (323-353 fit · 645-675 fwd*); pin_value->under (181-161 fit · 386-322 fwd*); pin_move->under (202-195 fit · 425-389 fwd*) |
| Wed 20:00 | VCU@SBON | total | under **SPLIT** | +2.1 | 3-2 | 145.5 (-105) | 144.5 |  | 21% / 35% | 2140 | money_delta->under (147-135 fit · 265-232 fwd*); follow_move->over (301-305 fit · 608-575 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*) |
| Wed 21:00 | LINW@SIUE | total | under **SPLIT** | +1.4 | 5-2 | 138.5 (-105) | 139.5 | 138.5 ($1,500) | 15% / 29% | 817 | follow_move->under (301-305 fit · 608-575 fwd*); rlm_ratio->under (122-104 fit · 208-185 fwd*); rlm_quiet->under (88-108 fit · 255-248 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*); pin_move->over (202-195 fit · 425-389 fwd*) |
| Wed 20:00 | USF@TLSA | total | over **SPLIT** | +1.2 | 4-3 | 158.5 (-110) | 156.5 | 159 ($1,500) | 68% / 57% | 1514 | money_delta->under (147-135 fit · 265-232 fwd*); follow_move->over (301-305 fit · 608-575 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*); pin_value->over (181-161 fit · 386-322 fwd*); pin_move->over (202-195 fit · 425-389 fwd*) |
| Wed 20:00 | USF@TLSA | spread | away **SPLIT** | +0.3 | 4-2 | 4.5 (-110) | 3.5 | 4 ($3,000) | 36% / 40% | 1514 | money_delta->away (125-128 fit · 201-202 fwd*); follow_move->home (250-266 fit · 492-477 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->away (329-318 fit · 607-617 fwd*); money_moving->away (326-321 fit · 611-613 fwd*); pin_value->away (163-150 fit · 330-285 fwd*) |
| Wed 21:30 | ECU@MEM | spread | home **SPLIT** | +0.3 | 4-3 | -16.5 (-120) | -19.5 | -17.5 ($3,000) **retraced +1** | 42% / 47% | 1666 | money_delta->home (125-128 fit · 201-202 fwd*); follow_move->away (250-266 fit · 492-477 fwd*); money_level->away (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*); pin_value->home (163-150 fit · 330-285 fwd*); pin_move->away (195-216 fit · 401-383 fwd*) |
| Wed 20:00 | XAV@GTWN | moneyline | home | +4.4 | 6-1 | 104 (+104) | 114 | 102 ($3,000) | 32% / 38% | 3115 | money_delta->home (50-169 fit · 130-297 fwd*); follow_move->home (321-205 fit · 570-584 fwd*); rlm_quiet->home (54-110 fit · 153-392 fwd*); money_level->away (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*); pin_move->home (104-106 fit · 248-272 fwd*) |
| Thu 15:00 | UL@GASO | total | under | +3.1 | 1-0 | 141.5 (-108) | 141.5 |  | 0% / 0% |  | consensus_gap->under (107-102 fit · 169-140 fwd*) |
| Wed 20:00 | XAV@GTWN | total | under | +2.1 | 5-0 | 158.5 (-110) | 162.5 | 158.5 ($1,500) **retraced +1** | 48% / 70% | 3115 | money_delta->under (147-135 fit · 265-232 fwd*); follow_move->under (301-305 fit · 608-575 fwd*); money_level->under (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*) |
| Wed 20:00 | LOU@VT | spread | home | +0.3 | 5-0 | 1.5 (-110) | 1.5 | 1 ($3,000) | 66% / 89% | 4033 | money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*); pin_value->home (163-150 fit · 330-285 fwd*); pin_move->home (195-216 fit · 401-383 fwd*) |
| Wed 20:00 | CSU@WIS | spread | home | +0.3 | 6-0 | -10.5 (-120) | -9.5 | -11.5 ($3,000) | 52% / 57% | 2377 | follow_move->home (250-266 fit · 492-477 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*); pin_value->home (163-150 fit · 330-285 fwd*); pin_move->home (195-216 fit · 401-383 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 19:30 | DUKE@GT | spread | away **SPLIT** | +0 | 3-2 | -20.5 (-114) | -19.5 | -20.5 ($3,000) | 52% / 51% | 3024 | follow_move->away (250-266 fit · 492-477 fwd*); money_level->away (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*); pin_move->away (195-216 fit · 401-383 fwd*) |
| Wed 19:30 | TULN@UAB | spread | home **SPLIT** | +0 | 3-2 | -3.5 (-120) | -5.5 |  | 64% / 70% | 1640 | follow_move->away (250-266 fit · 492-477 fwd*); rlm_quiet->away (47-47 fit · 123-124 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*) |
| Wed 20:00 | VCU@SBON | spread | home **SPLIT** | +0 | 2-2 | 6.5 (-115) | 7.5 |  | 64% / 59% | 2140 | follow_move->home (250-266 fit · 492-477 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->away (329-318 fit · 607-617 fwd*); money_moving->away (326-321 fit · 611-613 fwd*) |
| Wed 20:00 | VCU@SBON | moneyline | away **SPLIT** | +0 | 3-2 | -250 (-250) | -300 |  | 94% / 96% | 2140 | follow_move->home (321-205 fit · 570-584 fwd*); rlm_quiet->home (54-110 fit · 153-392 fwd*); money_level->away (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*) |
| Wed 20:00 | GW@L-IL | spread | away **SPLIT** | +0 | 3-3 | -4.5 (-102) | -3.5 |  | 33% / 21% | 1857 | money_delta->away (125-128 fit · 201-202 fwd*); follow_move->away (250-266 fit · 492-477 fwd*); rlm_quiet->away (47-47 fit · 123-124 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*) |
| Wed 20:00 | GW@L-IL | total | over **SPLIT** | +0 | 3-2 | 141.5 (-110) | 142.5 |  | 90% / 93% | 1857 | follow_move->under (301-305 fit · 608-575 fwd*); rlm_quiet->under (88-108 fit · 255-248 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->over (328-345 fit · 648-664 fwd*); money_moving->over (323-353 fit · 645-675 fwd*) |
| Wed 20:00 | STET@UALR | moneyline | away **SPLIT** | +0 | 3-2 | 270 (+270) | 245 |  | 2% / 19% | 1721 | money_delta->away (50-169 fit · 130-297 fwd*); follow_move->home (321-205 fit · 570-584 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*) |
| Thu 14:00 | CAMP@UNCW | moneyline | home **SPLIT** | +0 | 4-2 | -430 (-430) | -465 |  | 99% / 100% | 55 | follow_move->away (321-205 fit · 570-584 fwd*); rlm_quiet->away (54-110 fit · 153-392 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*); consensus_gap->home (141-279 fit · 338-281 fwd*) |
| Thu 19:00 | CONN@BUT | moneyline | home **SPLIT** | +0 | 3-2 | 310 (+310) | 298 |  | 1% / 21% | 126 | money_delta->home (50-169 fit · 130-297 fwd*); follow_move->away (321-205 fit · 570-584 fwd*); money_level->away (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*) |
| Wed 21:00 | LINW@SIUE | spread | away **SPLIT** | -0.3 | 5-2 | 5.5 (-102) | 6.5 | 6 ($3,000) | 13% / 23% | 817 | follow_move->away (250-266 fit · 492-477 fwd*); rlm_ratio->away (42-44 fit · 71-67 fwd*); rlm_quiet->away (47-47 fit · 123-124 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->away (329-318 fit · 607-617 fwd*); money_moving->away (326-321 fit · 611-613 fwd*); pin_value->home (163-150 fit · 330-285 fwd*) |
| Wed 21:00 | MORE@UTM | spread | away **SPLIT** | -0.3 | 4-4 | 9.5 (-102) | 11.5 | 10 ($3,000) | 16% / 13% | 1585 | money_delta->away (125-128 fit · 201-202 fwd*); follow_move->away (250-266 fit · 492-477 fwd*); rlm_quiet->away (47-47 fit · 123-124 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*); pin_value->home (163-150 fit · 330-285 fwd*); pin_move->away (195-216 fit · 401-383 fwd*) |
| Wed 20:00 | CSU@WIS | total | under **SPLIT** | -1.2 | 3-2 | 148.5 (-110) | 148.5 | 149 ($1,500) **retraced +1** | 29% / 37% | 2377 | money_delta->under (147-135 fit · 265-232 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*); pin_value->over (181-161 fit · 386-322 fwd*) |
| Wed 21:00 | MORE@UTM | moneyline | home **SPLIT** | -4.4 | 4-3 | -520 (-520) | -710 | -567 ($3,000) | 97% / 98% | 1585 | follow_move->away (321-205 fit · 570-584 fwd*); rlm_quiet->away (54-110 fit · 153-392 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*); consensus_gap->home (141-279 fit · 338-281 fwd*); pin_move->away (104-106 fit · 248-272 fwd*) |
| Wed 19:30 | DUKE@GT | moneyline | away | +0 | 4-1 | -4500 (-4500) | -4000 |  | 97% / 98% | 2923 | follow_move->away (321-205 fit · 570-584 fwd*); money_level->away (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*); consensus_gap->home (141-279 fit · 338-281 fwd*) |
| Wed 19:30 | TULN@UAB | moneyline | away | +0 | 5-1 | 142 (+142) | 183 |  | 6% / 9% | 1676 | follow_move->away (321-205 fit · 570-584 fwd*); rlm_ratio->away (39-80 fit · 97-256 fwd*); rlm_quiet->away (54-110 fit · 153-392 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*) |
| Wed 20:00 | LOU@VT | moneyline | home | +0 | 5-0 | -102 (-102) | -102 | -103 ($3,000) | 34% / 55% | 4033 | money_delta->home (50-169 fit · 130-297 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*); pin_rlm->home (39-77 fit · 75-206 fwd*) |
| Wed 20:00 | XAV@GTWN | spread | home | +0 | 5-1 | 1.5 (-110) | 2.5 | 1.5 ($3,000) | 68% / 71% | 3115 | money_delta->away (125-128 fit · 201-202 fwd*); follow_move->home (250-266 fit · 492-477 fwd*); money_level->home (320-335 fit · 645-600 fwd*); sharp_gap->home (329-318 fit · 607-617 fwd*); money_moving->home (326-321 fit · 611-613 fwd*); pin_move->home (195-216 fit · 401-383 fwd*) |
| Wed 20:00 | GW@L-IL | moneyline | away | +0 | 4-0 | -176 (-176) | -160 |  | 92% / 97% | 1857 | follow_move->away (321-205 fit · 570-584 fwd*); money_level->away (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*) |
| Wed 20:00 | USF@TLSA | moneyline | home | +0 | 4-0 | -188 (-188) | -176 | -188 ($3,000) | 92% / 96% | 1514 | follow_move->home (321-205 fit · 570-584 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*) |
| Wed 20:00 | STET@UALR | spread | away | +0 | 3-0 | 7.5 (-105) | 7.5 |  | 41% / 62% | 1701 | money_level->away (320-335 fit · 645-600 fwd*); sharp_gap->away (329-318 fit · 607-617 fwd*); money_moving->away (326-321 fit · 611-613 fwd*) |
| Wed 20:00 | STET@UALR | total | under | +0 | 3-1 | 158.5 (-114) | 157.5 |  | 52% / 61% | 1721 | follow_move->over (301-305 fit · 608-575 fwd*); money_level->under (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*) |
| Wed 21:00 | LINW@SIUE | moneyline | home | +0 | 2-0 | -245 (-245) | -229 | -257 ($3,000) | 97% / 97% | 817 | follow_move->home (321-205 fit · 570-584 fwd*); money_level->home (423-160 fit · 876-370 fwd*) |
| Wed 21:00 | MORE@UTM | total | over | +0 | 3-1 | 141.5 (-110) | 141.5 | 141.5 ($1,500) | 93% / 96% | 1585 | money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->over (328-345 fit · 648-664 fwd*); money_moving->over (323-353 fit · 645-675 fwd*); pin_move->under (202-195 fit · 425-389 fwd*) |
| Wed 21:30 | ECU@MEM | moneyline | away | +0 | 7-1 | 1100 (+1100) | 1400 | 1028 ($3,000) | 1% / 3% | 1549 | follow_move->away (321-205 fit · 570-584 fwd*); rlm_ratio->away (39-80 fit · 97-256 fwd*); rlm_quiet->away (54-110 fit · 153-392 fwd*); money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*); pin_value->away (18-55 fit · 27-68 fwd*); pin_rlm->away (39-77 fit · 75-206 fwd*) |
| Thu 13:00 | TROY@APP | spread | away | +0 | 1-0 | 9.5 (-110) | 9.5 |  | 0% / 0% | 35 | consensus_gap->away (86-75 fit · 117-105 fwd*) |
| Thu 13:00 | TROY@APP | total | under | +0 | 3-0 | 136.5 (-110) | 136.5 |  | 11% / 54% | 65 | money_level->under (358-329 fit · 676-700 fwd*); sharp_gap->under (328-345 fit · 648-664 fwd*); money_moving->under (323-353 fit · 645-675 fwd*) |
| Thu 13:00 | TROY@APP | moneyline | away | +0 | 1-0 | 365 (+365) | 420 |  | 0% / 0% | 35 | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 13:00 | MONM@STON | moneyline | home | +0 | 3-0 | -385 (-385) | -385 |  | 99% / 100% |  | money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*) |
| Thu 13:00 | USM@GAST | spread | away | +0 | 1-0 | 7.5 (-110) | 8.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 13:00 | USM@GAST | total | over | +0 | 1-0 | 149.5 (-115) | 148.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 608-575 fwd*) |
| Thu 13:00 | USM@GAST | moneyline | away | +0 | 6-0 | 255 (+255) | 310 |  | 1% / 83% | 60 | money_delta->away (50-169 fit · 130-297 fwd*); follow_move->away (321-205 fit · 570-584 fwd*); rlm_ratio->away (39-80 fit · 97-256 fwd*); money_level->away (423-160 fit · 876-370 fwd*); sharp_gap->away (206-331 fit · 501-655 fwd*); money_moving->away (214-321 fit · 506-645 fwd*) |
| Thu 14:00 | ULM@ODU | moneyline | home | +0 | 1-0 | -1800 (-1800) | -1800 |  | 100% / 100% | 50 | money_level->home (423-160 fit · 876-370 fwd*) |
| Thu 14:00 | CAMP@UNCW | spread | away | +0 | 1-0 | 8.5 (-102) | 9.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 14:00 | DREX@WM | spread | home | +0 | 1-0 | -9.5 (-104) | -8.5 |  | 0% / 0% |  | follow_move->home (250-266 fit · 492-477 fwd*) |
| Thu 14:00 | DREX@WM | moneyline | home | +0 | 2-0 | -450 (-450) | -385 |  | 100% / 100% |  | follow_move->home (321-205 fit · 570-584 fwd*); money_level->home (423-160 fit · 876-370 fwd*) |
| Thu 15:00 | UL@GASO | moneyline | away | +0 | 1-0 | 102 (+102) | 102 |  | 0% / 0% |  | consensus_gap->away (141-279 fit · 338-281 fwd*) |
| Thu 15:30 | MOSU@SHSU | moneyline | away | +0 | 1-0 | 1000 (+1000) | 1000 |  | 0% / 0% |  | consensus_gap->away (141-279 fit · 338-281 fwd*) |
| Thu 16:00 | NE@COFC | moneyline | away | +0 | 1-1 | 255 (+255) | 275 |  | 0% / 0% |  | follow_move->away (321-205 fit · 570-584 fwd*); money_level->home (423-160 fit · 876-370 fwd*) |
| Thu 16:00 | USA@MRSH | spread | away | +0 | 1-0 | 8.5 (-102) | 9 |  | 0% / 0% | 40 | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 16:00 | USA@MRSH | total | under | +0 | 1-0 | 145.5 (-110) | 147 |  | 0% / 0% | 40 | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 16:00 | USA@MRSH | moneyline | away | +0 | 1-0 | 320 (+320) | 330 |  | 0% / 0% | 40 | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 16:00 | NAU@WEB | total | under | +0 | 1-0 | 154.5 (-110) | 155.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 16:00 | CSB@UVU | spread | away | +0 | 1-0 | 5.5 (-105) | 6 |  | 0% / 0% | 65 | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 16:00 | CSB@UVU | moneyline | home | +0 | 3-0 | -240 (-240) | -240 |  | 98% / 100% | 70 | money_level->home (423-160 fit · 876-370 fwd*); sharp_gap->home (206-331 fit · 501-655 fwd*); money_moving->home (214-321 fit · 506-645 fwd*) |
| Thu 16:00 | PRST@MTST | total | over | +0 | 1-0 | 149.5 (-115) | 148.5 |  | 0% / 0% |  | follow_move->over (301-305 fit · 608-575 fwd*) |
| Thu 16:00 | PRST@MTST | moneyline | home | +0 | 2-0 | -285 (-285) | -275 |  | 98% / 98% | 35 | follow_move->home (321-205 fit · 570-584 fwd*); money_level->home (423-160 fit · 876-370 fwd*) |
| Thu 16:00 | CSN@SAC | total | over | +0 | 1-0 | 167.5 (-115) | 166.5 |  | 0% / 0% | 40 | follow_move->over (301-305 fit · 608-575 fwd*) |
| Thu 16:00 | CSN@SAC | moneyline | home | +0 | 1-0 | -102 (-102) | 104 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 570-584 fwd*) |
| Thu 16:00 | FIU@NMSU | spread | away | +0 | 1-0 | 3.5 (-110) | 4 |  | 0% / 0% |  | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 16:00 | FIU@NMSU | total | over | +0 | 1-0 | 154.5 (-115) | 153.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 608-575 fwd*) |
| Thu 16:00 | FIU@NMSU | moneyline | away | +0 | 1-0 | 134 (+134) | 142 |  | 0% / 0% |  | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 17:00 | MARQ@CREI | spread | home | +0 | 1-0 | -1.5 (-110) | 2 |  | 0% / 0% | 90 | follow_move->home (250-266 fit · 492-477 fwd*) |
| Thu 17:00 | MARQ@CREI | total | over | +0 | 1-0 | 148.5 (-110) | 146.5 |  | 0% / 0% | 90 | follow_move->over (301-305 fit · 608-575 fwd*) |
| Thu 17:00 | MARQ@CREI | moneyline | home | +0 | 1-0 | -122 (-122) | 107 |  | 0% / 0% | 90 | follow_move->home (321-205 fit · 570-584 fwd*) |
| Thu 17:00 | UCSD@CSF | total | under | +0 | 1-0 | 164.5 (-105) | 165.5 |  | 0% / 0% | 35 | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 17:00 | UCSD@CSF | moneyline | away | +0 | 1-0 | 184 (+184) | 185 |  | 0% / 0% | 35 | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 17:00 | SUU@EWU | total | under | +0 | 1-0 | 151.5 (-110) | 152.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 17:00 | SUU@EWU | moneyline | away | +0 | 1-0 | 215 (+215) | 227 |  | 0% / 0% |  | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 17:00 | CP@UCRV | total | under | +0 | 1-0 | 161.5 (-110) | 162.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 17:00 | CP@UCRV | moneyline | away | +0 | 1-0 | -108 (-108) | 102 |  | 0% / 0% |  | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 17:00 | MTU@JVST | spread | home | +0 | 1-0 | -1.5 (-105) | 1.5 |  | 0% / 0% |  | follow_move->home (250-266 fit · 492-477 fwd*) |
| Thu 17:00 | MTU@JVST | total | under | +0 | 1-0 | 138.5 (-110) | 139.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 17:00 | MTU@JVST | moneyline | home | +0 | 1-0 | -115 (-115) | -113 |  | 0% / 0% |  | follow_move->home (321-205 fit · 570-584 fwd*) |
| Thu 18:00 | UNCO@MONT | total | over | +0 | 1-0 | 144.5 (-110) | 143.5 |  | 0% / 0% |  | follow_move->over (301-305 fit · 608-575 fwd*) |
| Thu 18:00 | UNCO@MONT | moneyline | away | +0 | 1-0 | 176 (+176) | 178 |  | 0% / 0% |  | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 18:00 | WKU@KENN | total | under | +0 | 1-0 | 160.5 (-105) | 162.5 |  | 0% / 0% | 40 | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 18:00 | WKU@KENN | moneyline | home | +0 | 1-0 | 102 (+102) | 114 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 570-584 fwd*) |
| Thu 18:00 | UCI@LBSU | spread | away | +0 | 1-0 | -10.5 (-102) | -9.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 18:00 | UCI@LBSU | moneyline | away | +0 | 1-0 | -500 (-500) | -444 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 18:00 | CHAR@FAU | total | over | +0 | 1-0 | 151.5 (-106) | 150.5 |  | 0% / 0% | 40 | follow_move->over (301-305 fit · 608-575 fwd*) |
| Thu 18:00 | CHAR@FAU | moneyline | home | +0 | 1-0 | 120 (+120) | 121 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 570-584 fwd*) |
| Thu 19:00 | CONN@BUT | total | under | +0 | 1-0 | 146.5 (-110) | 148.5 |  | 0% / 0% | 90 | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 20:00 | UNT@WICH | total | under | +0 | 1-0 | 145.5 (-110) | 146.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 20:00 | UNT@WICH | moneyline | away | +0 | 1-0 | 390 (+390) | 390 |  | 0% / 0% | 45 | consensus_gap->away (141-279 fit · 338-281 fwd*) |
| Thu 20:00 | COR@GONZ | spread | away | +0 | 1-0 | 32.5 (-110) | 33.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 20:00 | COR@GONZ | total | under | +0 | 1-0 | 166.5 (-105) | 168.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 20:30 | TNST@USI | moneyline | away | +0 | 1-0 | -345 (-345) | -309 |  | 0% / 0% | 40 | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 21:00 | UTU@IDHO | spread | away | +0 | 1-0 | 5.5 (-102) | 6.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 21:00 | UTU@IDHO | total | under | +0 | 1-0 | 154.5 (-110) | 155.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 21:00 | UTU@IDHO | moneyline | away | +0 | 1-0 | 202 (+202) | 211 |  | 0% / 0% |  | follow_move->away (321-205 fit · 570-584 fwd*) |
| Thu 21:00 | UCSB@CBU | spread | away | +0 | 1-0 | -8.5 (-110) | -7.5 |  | 0% / 0% | 35 | follow_move->away (250-266 fit · 492-477 fwd*) |
| Thu 21:00 | UCSB@CBU | total | under | +0 | 1-0 | 140.5 (-105) | 141.5 |  | 0% / 0% | 35 | follow_move->under (301-305 fit · 608-575 fwd*) |
| Thu 21:00 | UCSB@CBU | moneyline | away | +0 | 1-0 | -385 (-385) | -345 |  | 0% / 0% | 35 | follow_move->away (321-205 fit · 570-584 fwd*) |
| Wed 19:30 | TULN@UAB | total | over | -2.1 | 3-1 | 150.5 (-110) | 150.5 |  | 66% / 68% | 1676 | money_delta->under (147-135 fit · 265-232 fwd*); money_level->over (358-329 fit · 676-700 fwd*); sharp_gap->over (328-345 fit · 648-664 fwd*); money_moving->over (323-353 fit · 645-675 fwd*) |

