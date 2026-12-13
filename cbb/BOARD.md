# CBB board

Generated 2026-12-13 13:55 UTC. Upcoming games with a FanDuel line. Every game is listed;
nothing is cut.

**FEED WARNING: Action Network has carried NO FanDuel (book 69) CBB rows since 2026-12-11T0457Z; newest snapshot 2026-12-13T1325Z. Games below use FanDuel's own lobby line + AN's consensus split (cbb/fdref.py).**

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
| PINNACLE moved vs public | ECU@APP | moneyline | away | Pinnacle | 200 -> 186 | — | 172 | 9% | 2.22 | 141-167 fit · 181-235 fwd |
| PINNACLE moved vs public | PEPP@SAC | moneyline | home | Pinnacle | 153 -> 149 | — | 142 | 12% | 3.33 | 141-167 fit · 181-235 fwd |
| FanDuel moved vs public | AC@UTAH | moneyline | away | FanDuel | 550 -> 530 | — | 530 | 2% | 2.5 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | CCSU@L-MD | total | under | FanDuel | 131.5 -> 129.5 |  | 129.5 | 9% | 3.78 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | COPP@WVU | total | under | FanDuel | 137.5 -> 134.5 |  | 134.5 | 7% | 1.43 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | ECU@APP | moneyline | away | FanDuel | 200 -> 172 | — | 172 | 9% | 2.22 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | LSU@HOU | moneyline | away | FanDuel | 498 -> 430 |  | 430 | 3% | 21.0 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | MCN@LMU | total | under | FanDuel | 146.5 -> 144.5 |  | 144.5 | 7% | 2.29 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | NE@UVM | moneyline | away | FanDuel | 145 -> 134 |  | 134 | 9% | 5.56 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | PEPP@SAC | moneyline | home | FanDuel | 145 -> 142 | — | 142 | 12% | 3.33 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | RAD@VT | total | under | FanDuel | 145.5 -> 144.5 |  | 144.5 | 5% | 1.8 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | WCU@UVA | total | under | FanDuel | 149.5 -> 148.5 | — | 148.5 | 15% | 2.4 | 203-228 fit · 262-345 fwd |
| FanDuel moved vs public | WIU@IOWA | total | under | FanDuel | 132.5 -> 131.5 | — | 131.5 | 18% | 2.78 | 203-228 fit · 262-345 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 18:00 | NCCU@ISU | total | under **SPLIT** | +7.9 | 2-2 | 137.5 (-110) | 136.5 |  | 18% / 18% | 136 | money_delta->under (147-135 fit · 180-148 fwd*); follow_move->over (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*); consensus_gap->under (107-102 fit · 106-88 fwd*) |
| Sun 13:00 | ECU@APP | moneyline | away **SPLIT** | +6.8 | 7-2 | 172 (+172) | 200 | 186 ($3,000) | 9% / 20% | 398 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_ratio->away (39-80 fit · 72-183 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->away (206-331 fit · 316-453 fwd*); money_moving->away (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*); pin_move->away (104-106 fit · 181-186 fwd*); pin_rlm->away (39-77 fit · 56-136 fwd*) |
| Sun 15:00 | AC@UTAH | total | under **SPLIT** | +4.9 | 4-2 | 140.5 (-110) | 139.5 | 140 ($750) | 10% / 27% | 292 | money_delta->under (147-135 fit · 180-148 fwd*); follow_move->over (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*); pin_value->under (181-161 fit · 239-222 fwd*) |
| Sun 12:00 | WCU@UVA | total | under **SPLIT** | +3 | 5-2 | 148.5 (-105) | 149.5 | 149 ($1,500) | 15% / 36% | 520 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_ratio->under (122-104 fit · 147-126 fwd*); rlm_quiet->under (88-108 fit · 175-177 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*); pin_value->over (181-161 fit · 239-222 fwd*) |
| Sun 16:30 | TXST@UNT | moneyline | away | +6.8 | 6-0 | -160 (-160) | -145 | -170 ($1,500) | 83% / 97% | 509 | follow_move->away (321-205 fit · 374-405 fwd*); money_level->away (423-160 fit · 572-269 fwd*); sharp_gap->away (206-331 fit · 316-453 fwd*); money_moving->away (214-321 fit · 326-442 fwd*); consensus_gap->away (141-279 fit · 233-182 fwd*); pin_move->away (104-106 fit · 181-186 fwd*) |
| Sun 20:00 | UCLA@WASH | total | under | +4.9 | 3-1 | 145.5 (-105) | 145.5 | 145.5 ($750) | 47% / 48% | 595 | money_delta->under (147-135 fit · 180-148 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*) |
| Sun 13:00 | ECU@APP | total | over | +3 | 3-0 | 138.5 (-110) | 138.5 | 139 ($1,500) | 92% / 92% | 398 | money_level->over (358-329 fit · 437-464 fwd*); consensus_gap->over (107-102 fit · 106-88 fwd*); pin_value->over (181-161 fit · 239-222 fwd*) |
| Sun 13:00 | RAD@VT | total | under | +3 | 5-1 | 144.5 (-110) | 145.5 |  | 5% / 9% | 212 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_ratio->under (122-104 fit · 147-126 fwd*); rlm_quiet->under (88-108 fit · 175-177 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*) |
| Sun 15:00 | COPP@WVU | total | under | +3 | 5-1 | 134.5 (-105) | 137.5 |  | 7% / 10% | 232 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_ratio->under (122-104 fit · 147-126 fwd*); rlm_quiet->under (88-108 fit · 175-177 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*) |
| Sun 16:00 | NE@UVM | total | under | +3 | 3-1 | 148.5 (-110) | 148.5 |  | 21% / 48% | 262 | money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*); consensus_gap->under (107-102 fit · 106-88 fwd*) |
| Sun 17:00 | UTA@ARK | total | over | +3 | 4-1 | 155.5 (-110) | 156.5 |  | 46% / 61% | 206 | follow_move->under (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*); consensus_gap->over (107-102 fit · 106-88 fwd*) |
| Sun 17:00 | CCSU@L-MD | total | under | +3 | 5-1 | 129.5 (-110) | 131.5 |  | 9% / 34% | 186 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_ratio->under (122-104 fit · 147-126 fwd*); rlm_quiet->under (88-108 fit · 175-177 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 12:00 | WCU@UVA | spread | away **SPLIT** | +0 | 3-3 | 27.5 (-110) | 28.5 | 27.5 ($3,000) | 41% / 18% | 520 | follow_move->away (250-266 fit · 318-310 fwd*); rlm_quiet->away (47-47 fit · 76-74 fwd*); money_level->home (320-335 fit · 401-377 fwd*); sharp_gap->home (329-318 fit · 387-386 fwd*); money_moving->home (326-321 fit · 388-385 fwd*); pin_move->away (195-216 fit · 257-247 fwd*) |
| Sun 12:00 | ALCN@FGCU | spread | away **SPLIT** | +0 | 3-2 | 20.5 (-110) | 18.5 |  | 62% / 68% | 227 | follow_move->home (250-266 fit · 318-310 fwd*); rlm_quiet->home (47-47 fit · 76-74 fwd*); money_level->away (320-335 fit · 401-377 fwd*); sharp_gap->away (329-318 fit · 387-386 fwd*); money_moving->away (326-321 fit · 388-385 fwd*) |
| Sun 13:00 | NAVY@UWF | moneyline | home **SPLIT** | +0 | 4-2 | -200 (-200) | -220 |  | 91% / 97% | 237 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 14:00 | USC@TTU | total | over **SPLIT** | +0 | 3-2 | 144.5 (-115) | 145.5 |  | 88% / 90% | 1055 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_quiet->under (88-108 fit · 175-177 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*) |
| Sun 14:00 | AMER@UMES | moneyline | away **SPLIT** | +0 | 2-2 | -1250 (-1250) | -1100 |  | 96% / 93% | 176 | follow_move->away (321-205 fit · 374-405 fwd*); money_level->away (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*) |
| Sun 14:00 | AAMU@UGA | total | over **SPLIT** | +0 | 3-2 | 151.5 (-110) | 152.5 |  | 83% / 89% | 227 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_quiet->under (88-108 fit · 175-177 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*) |
| Sun 15:00 | AC@UTAH | moneyline | away **SPLIT** | +0 | 5-2 | 530 (+530) | 550 | 585 ($1,500) | 2% / 5% | 292 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_ratio->away (39-80 fit · 72-183 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->away (206-331 fit · 316-453 fwd*); money_moving->away (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 15:00 | LSUNO@GRAM | moneyline | away **SPLIT** | +0 | 3-3 | 168 (+168) | 200 |  | 9% / 6% | 222 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->away (141-279 fit · 233-182 fwd*) |
| Sun 16:00 | LIP@EKY | moneyline | home **SPLIT** | +0 | 3-2 | -111 (-111) | -125 |  | 79% / 88% | 156 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*) |
| Sun 16:30 | TXST@UNT | total | over **SPLIT** | +0 | 2-2 | 133.5 (-110) | 133.5 | 134.5 ($750) | 82% / 63% | 509 | money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*); pin_value->over (181-161 fit · 239-222 fwd*) |
| Sun 17:00 | PEPP@SAC | moneyline | home **SPLIT** | +0 | 6-2 | 142 (+142) | 145 | 149 ($1,500) | 12% / 40% | 272 | follow_move->home (321-205 fit · 374-405 fwd*); rlm_ratio->home (39-80 fit · 72-183 fwd*); rlm_quiet->home (54-110 fit · 108-263 fwd*); money_level->away (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->away (141-279 fit · 233-182 fwd*); pin_rlm->home (39-77 fit · 56-136 fwd*) |
| Sun 17:00 | UTA@ARK | moneyline | home **SPLIT** | +0 | 4-2 | -8000 (-8000) | -10000 |  | 96% / 99% | 206 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 17:00 | LMC@FAIR | moneyline | home **SPLIT** | +0 | 3-2 | -275 (-275) | -325 |  | 96% / 99% | 146 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*) |
| Sun 18:00 | WIU@IOWA | total | under **SPLIT** | +0 | 4-2 | 131.5 (-110) | 132.5 | 132 ($750) | 18% / 50% | 191 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_ratio->under (122-104 fit · 147-126 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*); consensus_gap->over (107-102 fit · 106-88 fwd*); pin_value->over (181-161 fit · 239-222 fwd*) |
| Sun 19:00 | MCN@LMU | total | under **SPLIT** | +0 | 5-2 | 144.5 (-108) | 146.5 |  | 7% / 16% | 297 | follow_move->under (301-305 fit · 387-387 fwd*); rlm_ratio->under (122-104 fit · 147-126 fwd*); rlm_quiet->under (88-108 fit · 175-177 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*); consensus_gap->over (107-102 fit · 106-88 fwd*) |
| Sun 16:00 | EWU@PORT | moneyline | home **SPLIT** | -6.8 | 4-3 | -162 (-162) | -215 | -164 ($1,500) | 92% / 98% | 267 | follow_move->away (321-205 fit · 374-405 fwd*); rlm_quiet->away (54-110 fit · 108-263 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*); pin_move->away (104-106 fit · 181-186 fwd*) |
| Sun 16:00 | ALST@AUB | total | over **SPLIT** | -7.9 | 4-2 | 144.5 (-110) | 143.5 |  | 79% / 87% | 186 | money_delta->under (147-135 fit · 180-148 fwd*); follow_move->over (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*); consensus_gap->under (107-102 fit · 106-88 fwd*) |
| Sun 12:00 | WCU@UVA | moneyline | home | +0 | 4-0 | -30000 (-30000) | -10000 |  | 95% / 100% | 520 | follow_move->home (321-205 fit · 374-405 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*) |
| Sun 12:00 | ALCN@FGCU | total | under | +0 | 2-1 | 152.5 (-105) | 152.5 |  | 18% / 22% | 227 | money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*) |
| Sun 12:00 | ALCN@FGCU | moneyline | home | +0 | 4-0 | -4000 (-4000) | -2500 |  | 95% / 99% | 232 | follow_move->home (321-205 fit · 374-405 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*) |
| Sun 13:00 | RAD@VT | spread | away | +0 | 4-0 | 19.5 (-110) | 20.5 |  | 46% / 68% | 212 | follow_move->away (250-266 fit · 318-310 fwd*); money_level->away (320-335 fit · 401-377 fwd*); sharp_gap->away (329-318 fit · 387-386 fwd*); money_moving->away (326-321 fit · 388-385 fwd*) |
| Sun 13:00 | RAD@VT | moneyline | home | +0 | 5-0 | -3500 (-3500) | -3000 |  | 95% / 100% | 212 | follow_move->home (321-205 fit · 374-405 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 13:00 | NAVY@UWF | spread | away | +0 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 222 | follow_move->away (250-266 fit · 318-310 fwd*) |
| Sun 14:00 | USC@TTU | spread | home | +0 | 5-1 | -6.5 (-104) | -3.5 |  | 49% / 63% | 1055 | money_delta->home (125-128 fit · 115-117 fwd*); follow_move->home (250-266 fit · 318-310 fwd*); money_level->home (320-335 fit · 401-377 fwd*); sharp_gap->home (329-318 fit · 387-386 fwd*); money_moving->home (326-321 fit · 388-385 fwd*); consensus_gap->away (86-75 fit · 80-72 fwd*) |
| Sun 14:00 | USC@TTU | moneyline | home | +0 | 4-1 | -245 (-245) | -189 |  | 92% / 87% | 1055 | follow_move->home (321-205 fit · 374-405 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->away (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 14:00 | AMER@UMES | total | over | +0 | 3-0 | 130.5 (-110) | 130.5 |  | 94% / 96% | 176 | money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*) |
| Sun 14:00 | AAMU@UGA | spread | home | +0 | 4-0 | -29.5 (-110) | -26.5 |  | 46% / 57% | 227 | follow_move->home (250-266 fit · 318-310 fwd*); money_level->home (320-335 fit · 401-377 fwd*); sharp_gap->home (329-318 fit · 387-386 fwd*); money_moving->home (326-321 fit · 388-385 fwd*) |
| Sun 14:00 | AAMU@UGA | moneyline | home | +0 | 4-0 | -50000 (-50000) | -10000 |  | 96% / 100% | 227 | follow_move->home (321-205 fit · 374-405 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*) |
| Sun 15:00 | AC@UTAH | spread | home | +0 | 1-0 | -11.5 (-115) | -11.5 | -12 ($1,500) | 0% / 0% | 292 | pin_value->home (163-150 fit · 219-193 fwd*) |
| Sun 15:00 | COPP@WVU | moneyline | home | +0 | 4-0 | -100000 (-100000) | -10000 |  | 97% / 100% | 232 | follow_move->home (321-205 fit · 374-405 fwd*); money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*) |
| Sun 15:00 | LSUNO@GRAM | spread | away | +0 | 1-0 | 4.5 (-102) | 6.5 |  | 0% / 0% | 222 | follow_move->away (250-266 fit · 318-310 fwd*) |
| Sun 15:00 | LSUNO@GRAM | total | over | +0 | 3-0 | 147.5 (-110) | 147.5 |  | 78% / 81% | 222 | money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*) |
| Sun 15:30 | LSU@HOU | spread | home | +0 | 4-1 | -10.5 (-110) | -11.5 |  | 36% / 51% | 1161 | money_delta->home (125-128 fit · 115-117 fwd*); follow_move->away (250-266 fit · 318-310 fwd*); money_level->home (320-335 fit · 401-377 fwd*); sharp_gap->home (329-318 fit · 387-386 fwd*); money_moving->home (326-321 fit · 388-385 fwd*) |
| Sun 15:30 | LSU@HOU | total | over | +0 | 2-0 | 145.5 (-110) | 144.5 |  | 88% / 88% | 1120 | follow_move->over (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*) |
| Sun 15:30 | LSU@HOU | moneyline | away | +0 | 6-1 | 430 (+430) | 498 |  | 3% / 63% | 1120 | money_delta->away (50-169 fit · 94-203 fwd*); follow_move->away (321-205 fit · 374-405 fwd*); rlm_ratio->away (39-80 fit · 72-183 fwd*); money_level->away (423-160 fit · 572-269 fwd*); sharp_gap->away (206-331 fit · 316-453 fwd*); money_moving->away (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 16:00 | EWU@PORT | spread | away | +0 | 1-1 | 3.5 (-110) | 4.5 | 4 ($1,500) | 0% / 0% | 267 | follow_move->away (250-266 fit · 318-310 fwd*); pin_value->home (163-150 fit · 219-193 fwd*) |
| Sun 16:00 | EWU@PORT | total | over | +0 | 4-0 | 155.5 (-110) | 153.5 | 155.5 ($750) | 57% / 59% | 252 | follow_move->over (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*) |
| Sun 16:00 | NE@UVM | moneyline | away | +0 | 5-1 | 134 (+134) | 145 |  | 9% / 50% | 247 | money_delta->away (50-169 fit · 94-203 fwd*); follow_move->away (321-205 fit · 374-405 fwd*); rlm_ratio->away (39-80 fit · 72-183 fwd*); sharp_gap->away (206-331 fit · 316-453 fwd*); money_moving->away (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 16:00 | ALST@AUB | spread | home | +0 | 1-0 | -36.5 (-110) | -34.5 |  | 0% / 0% | 181 | follow_move->home (250-266 fit · 318-310 fwd*) |
| Sun 16:00 | LIP@EKY | total | over | +0 | 4-0 | 157.5 (-110) | 156.5 |  | 63% / 65% | 156 | follow_move->over (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*) |
| Sun 16:30 | TXST@UNT | spread | away | +0 | 3-0 | -3.5 (-110) | -1.5 | -4 ($1,500) | 0% / 0% | 509 | follow_move->away (250-266 fit · 318-310 fwd*); pin_value->away (163-150 fit · 219-193 fwd*); pin_move->away (195-216 fit · 257-247 fwd*) |
| Sun 17:00 | PEPP@SAC | spread | home | +0 | 1-0 | 4.5 (-120) | 4.5 | 4.5 ($1,500) | 0% / 0% | 272 | consensus_gap->home (86-75 fit · 80-72 fwd*) |
| Sun 17:00 | PEPP@SAC | total | over | +0 | 1-1 | 153.5 (-110) | 152.5 | 153 ($750) | 0% / 0% | 272 | follow_move->over (301-305 fit · 387-387 fwd*); pin_value->under (181-161 fit · 239-222 fwd*) |
| Sun 17:00 | NDSU@ILST | spread | home | +0 | 2-0 | -11.5 (-120) | -11.5 | -12 ($1,500) | 0% / 0% | 242 | consensus_gap->home (86-75 fit · 80-72 fwd*); pin_value->home (163-150 fit · 219-193 fwd*) |
| Sun 17:00 | NDSU@ILST | moneyline | home | +0 | 4-0 | -800 (-800) | -800 | -829 ($1,500) | 98% / 99% | 242 | money_level->home (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->home (214-321 fit · 326-442 fwd*); consensus_gap->home (141-279 fit · 233-182 fwd*) |
| Sun 17:00 | UTA@ARK | spread | home | +0 | 1-0 | -23.5 (-110) | -23.5 |  | 0% / 0% | 206 | consensus_gap->home (86-75 fit · 80-72 fwd*) |
| Sun 17:00 | LMC@FAIR | spread | away | +0 | 1-0 | 6.5 (-110) | 7.5 |  | 0% / 0% | 146 | follow_move->away (250-266 fit · 318-310 fwd*) |
| Sun 17:00 | LMC@FAIR | total | under | +0 | 2-1 | 140.5 (-110) | 140.5 |  | 12% / 13% | 146 | money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->under (328-345 fit · 430-429 fwd*); money_moving->under (323-353 fit · 434-432 fwd*) |
| Sun 17:00 | CCSU@L-MD | moneyline | away | +0 | 1-0 | -120 (-120) | -118 |  | 0% / 0% | 181 | follow_move->away (321-205 fit · 374-405 fwd*) |
| Sun 18:00 | WIU@IOWA | spread | home | +0 | 3-1 | -32.5 (-118) | -33.5 | -33 ($1,500) | 0% / 0% | 191 | follow_move->away (250-266 fit · 318-310 fwd*); consensus_gap->home (86-75 fit · 80-72 fwd*); pin_value->home (163-150 fit · 219-193 fwd*); pin_move->home (195-216 fit · 257-247 fwd*) |
| Sun 19:00 | MCN@LMU | spread | away | +0 | 1-0 | -3.5 (-110) | -2.5 |  | 0% / 0% | 287 | follow_move->away (250-266 fit · 318-310 fwd*) |
| Sun 19:00 | MCN@LMU | moneyline | away | +0 | 4-0 | -160 (-160) | -140 |  | 76% / 97% | 297 | follow_move->away (321-205 fit · 374-405 fwd*); money_level->away (423-160 fit · 572-269 fwd*); sharp_gap->away (206-331 fit · 316-453 fwd*); money_moving->away (214-321 fit · 326-442 fwd*) |
| Sun 20:00 | UCLA@WASH | spread | away | +0 | 1-0 | -9.5 (-102) | -7.5 | -9.5 ($1,500) | 0% / 0% | 595 | follow_move->away (250-266 fit · 318-310 fwd*) |
| Sun 20:00 | UCLA@WASH | moneyline | away | +0 | 4-1 | -430 (-430) | -383 | -493 ($1,500) | 96% / 87% | 595 | follow_move->away (321-205 fit · 374-405 fwd*); money_level->away (423-160 fit · 572-269 fwd*); sharp_gap->home (206-331 fit · 316-453 fwd*); money_moving->away (214-321 fit · 326-442 fwd*); consensus_gap->away (141-279 fit · 233-182 fwd*) |
| Sun 13:00 | NAVY@UWF | total | over | -3 | 3-1 | 134.5 (-110) | 134.5 |  | 95% / 96% | 237 | money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*); consensus_gap->under (107-102 fit · 106-88 fwd*) |
| Sun 17:00 | NDSU@ILST | total | over | -4.9 | 4-1 | 147.5 (-115) | 146.5 | 147.5 ($750) | 65% / 78% | 242 | money_delta->under (147-135 fit · 180-148 fwd*); follow_move->over (301-305 fit · 387-387 fwd*); money_level->over (358-329 fit · 437-464 fwd*); sharp_gap->over (328-345 fit · 430-429 fwd*); money_moving->over (323-353 fit · 434-432 fwd*) |

