# CBB board

Generated 2026-12-17 10:37 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| FanDuel moved vs public | COPP@LIB | moneyline | away | FanDuel | 1700 -> 1600 |  | 1600 | 6% | 1.33 | 203-228 fit · 293-370 fwd |
| FanDuel moved vs public | GB@UND | moneyline | away | FanDuel | 126 -> -108 |  | -108 | 30% | 2.5 | 203-228 fit · 293-370 fwd |
| FanDuel moved vs public | IDST@UCD | total | under | FanDuel | 146.5 -> 145.5 | — | 145.5 | 14% | 1.29 | 203-228 fit · 293-370 fwd |
| FanDuel moved vs public | MAN@WAG | moneyline | away | FanDuel | 135 -> -104 |  | -104 | 29% | 1.69 | 203-228 fit · 293-370 fwd |
| FanDuel moved vs public | NICH@HCU | moneyline | away | FanDuel | 360 (other side moved) |  | 360 | 3% | 10.67 | 203-228 fit · 293-370 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 19:30 | MTU@UAB | total | over **SPLIT** | +4 | 2-2 | 148.5 (-115) | 148.5 |  | 84% / 83% | 338 | money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->under (328-345 fit · 484-479 fwd*); money_moving->under (323-353 fit · 485-484 fwd*); consensus_gap->over (107-102 fit · 122-99 fwd*) |
| Thu 20:30 | NICH@HCU | total | under **SPLIT** | +4 | 3-2 | 144.5 (-110) | 143.5 |  | 10% / 11% | 408 | follow_move->over (301-305 fit · 446-425 fwd*); money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->under (328-345 fit · 484-479 fwd*); money_moving->under (323-353 fit · 485-484 fwd*); consensus_gap->under (107-102 fit · 122-99 fwd*) |
| Thu 18:00 | ILST@MURR | spread | home | +0.1 | 5-0 | -8.5 (-120) | -8.5 | -9 ($1,000) | 64% / 80% | 701 | money_level->home (320-335 fit · 460-433 fwd*); sharp_gap->home (329-318 fit · 436-444 fwd*); money_moving->home (326-321 fit · 438-442 fwd*); consensus_gap->home (86-75 fit · 87-75 fwd*); pin_value->home (163-150 fit · 242-215 fwd*) |
| Thu 19:00 | MSM@NEB | spread | home | +0.1 | 4-1 | -33.5 (-118) | -34.5 |  | 55% / 82% | 277 | follow_move->away (250-266 fit · 365-346 fwd*); money_level->home (320-335 fit · 460-433 fwd*); sharp_gap->home (329-318 fit · 436-444 fwd*); money_moving->home (326-321 fit · 438-442 fwd*); consensus_gap->home (86-75 fit · 87-75 fwd*) |
| Thu 19:30 | MTU@UAB | spread | home | +0.1 | 3-1 | -4.5 (-120) | -4.5 |  | 37% / 38% | 338 | money_level->away (320-335 fit · 460-433 fwd*); sharp_gap->home (329-318 fit · 436-444 fwd*); money_moving->home (326-321 fit · 438-442 fwd*); consensus_gap->home (86-75 fit · 87-75 fwd*) |
| Thu 21:00 | IDST@UCD | spread | home | +0.1 | 2-1 | -4.5 (-120) | -5.5 | -5 ($1,000) | 0% / 0% | 383 | follow_move->away (250-266 fit · 365-346 fwd*); consensus_gap->home (86-75 fit · 87-75 fwd*); pin_value->home (163-150 fit · 242-215 fwd*) |
| Thu 21:30 | CLEV@ORST | spread | home | +0.1 | 2-1 | -21.5 (-120) | -23.5 | -22 ($1,000) | 0% / 0% | 434 | follow_move->away (250-266 fit · 365-346 fwd*); consensus_gap->home (86-75 fit · 87-75 fwd*); pin_value->home (163-150 fit · 242-215 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 19:00 | COPP@LIB | moneyline | away **SPLIT** | +0 | 6-2 | 1600 (+1600) | 1700 |  | 6% / 8% | 252 | money_delta->away (50-169 fit · 100-222 fwd*); follow_move->away (321-205 fit · 424-438 fwd*); rlm_ratio->away (39-80 fit · 77-191 fwd*); rlm_quiet->away (54-110 fit · 118-289 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->away (206-331 fit · 364-492 fwd*); money_moving->away (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 19:00 | MAN@WAG | total | over **SPLIT** | +0 | 2-2 | 137.5 (-110) | 136.5 |  | 90% / 78% | 504 | follow_move->over (301-305 fit · 446-425 fwd*); money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->under (328-345 fit · 484-479 fwd*); money_moving->under (323-353 fit · 485-484 fwd*) |
| Thu 19:30 | MTU@UAB | moneyline | home **SPLIT** | +0 | 3-2 | -205 (-205) | -188 |  | 93% / 90% | 338 | follow_move->home (321-205 fit · 424-438 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->away (206-331 fit · 364-492 fwd*); money_moving->away (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 20:00 | NCAT@HOW | moneyline | home **SPLIT** | +0 | 3-2 | -265 (-265) | -250 |  | 91% / 83% | 408 | follow_move->home (321-205 fit · 424-438 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->away (206-331 fit · 364-492 fwd*); money_moving->away (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 20:30 | NICH@HCU | moneyline | away **SPLIT** | +0 | 5-2 | 360 (+360) | 360 |  | 3% / 32% | 408 | follow_move->away (321-205 fit · 424-438 fwd*); rlm_ratio->away (39-80 fit · 77-191 fwd*); rlm_quiet->away (54-110 fit · 118-289 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->away (206-331 fit · 364-492 fwd*); money_moving->away (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 21:00 | IDST@UCD | moneyline | away **SPLIT** | +0 | 5-2 | 172 (+172) | 205 | 185 ($1,000) | 8% / 9% | 383 | money_delta->away (50-169 fit · 100-222 fwd*); follow_move->away (321-205 fit · 424-438 fwd*); rlm_quiet->away (54-110 fit · 118-289 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->away (206-331 fit · 364-492 fwd*); money_moving->away (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 21:30 | CLEV@ORST | moneyline | home **SPLIT** | +0 | 4-2 | -8000 (-8000) | -10000 |  | 93% / 100% | 434 | follow_move->away (321-205 fit · 424-438 fwd*); rlm_quiet->away (54-110 fit · 118-289 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->home (206-331 fit · 364-492 fwd*); money_moving->home (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 21:00 | IDST@UCD | total | under **SPLIT** | -1.4 | 5-3 | 145.5 (-105) | 146.5 | 146 ($500) | 14% / 18% | 383 | follow_move->under (301-305 fit · 446-425 fwd*); rlm_ratio->under (122-104 fit · 165-137 fwd*); rlm_quiet->under (88-108 fit · 193-188 fwd*); money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->under (328-345 fit · 484-479 fwd*); money_moving->under (323-353 fit · 485-484 fwd*); consensus_gap->over (107-102 fit · 122-99 fwd*); pin_value->over (181-161 fit · 281-242 fwd*) |
| Thu 18:00 | ILST@MURR | moneyline | home | +0 | 4-0 | -410 (-410) | -410 | -442 ($1,000) | 96% / 97% | 701 | money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->home (206-331 fit · 364-492 fwd*); money_moving->home (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 19:00 | MSM@NEB | total | over | +0 | 3-0 | 144.5 (-115) | 144.5 |  | 87% / 88% | 277 | money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->over (328-345 fit · 484-479 fwd*); money_moving->over (323-353 fit · 485-484 fwd*) |
| Thu 19:00 | HC@TXAM | spread | home | +0 | 3-0 | -41.5 (-110) | -41.5 |  | 52% / 78% | 277 | money_level->home (320-335 fit · 460-433 fwd*); sharp_gap->home (329-318 fit · 436-444 fwd*); money_moving->home (326-321 fit · 438-442 fwd*) |
| Thu 19:00 | HC@TXAM | total | over | +0 | 3-0 | 161.5 (-110) | 161.5 |  | 52% / 86% | 277 | money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->over (328-345 fit · 484-479 fwd*); money_moving->over (323-353 fit · 485-484 fwd*) |
| Thu 19:00 | COPP@LIB | total | over | +0 | 3-0 | 134.5 (-110) | 134.5 |  | 89% / 92% | 252 | money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->over (328-345 fit · 484-479 fwd*); money_moving->over (323-353 fit · 485-484 fwd*) |
| Thu 19:00 | MAN@WAG | spread | away | +0 | 1-0 | 0.5 (-104) | 2.5 |  | 0% / 0% | 504 | follow_move->away (250-266 fit · 365-346 fwd*) |
| Thu 19:00 | MAN@WAG | moneyline | away | +0 | 4-1 | -104 (-104) | 135 |  | 29% / 49% | 504 | follow_move->away (321-205 fit · 424-438 fwd*); rlm_ratio->away (39-80 fit · 77-191 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->away (206-331 fit · 364-492 fwd*); money_moving->away (214-321 fit · 372-483 fwd*) |
| Thu 20:00 | GRAM@DUKE | spread | home | +0 | 3-0 | -34.5 (-110) | -34.5 |  | 66% / 79% | 338 | money_level->home (320-335 fit · 460-433 fwd*); sharp_gap->home (329-318 fit · 436-444 fwd*); money_moving->home (326-321 fit · 438-442 fwd*) |
| Thu 20:00 | GRAM@DUKE | total | under | +0 | 2-1 | 147.5 (-115) | 150.5 |  | 11% / 11% | 338 | follow_move->under (301-305 fit · 446-425 fwd*); rlm_quiet->under (88-108 fit · 193-188 fwd*); money_level->over (358-329 fit · 492-518 fwd*) |
| Thu 20:00 | GB@UND | spread | away | +0 | 1-0 | 1.5 (-122) | 2.5 |  | 0% / 0% | 439 | follow_move->away (250-266 fit · 365-346 fwd*) |
| Thu 20:00 | GB@UND | total | under | +0 | 2-1 | 148.5 (-105) | 148.5 |  | 14% / 20% | 439 | money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->under (328-345 fit · 484-479 fwd*); money_moving->under (323-353 fit · 485-484 fwd*) |
| Thu 20:00 | GB@UND | moneyline | away | +0 | 5-1 | -108 (-108) | 126 |  | 30% / 75% | 439 | follow_move->away (321-205 fit · 424-438 fwd*); rlm_ratio->away (39-80 fit · 77-191 fwd*); money_level->away (423-160 fit · 645-288 fwd*); sharp_gap->away (206-331 fit · 364-492 fwd*); money_moving->away (214-321 fit · 372-483 fwd*); consensus_gap->home (141-279 fit · 256-202 fwd*) |
| Thu 20:00 | NCAT@HOW | spread | home | +0 | 1-0 | -6.5 (-110) | -5.5 |  | 0% / 0% | 408 | follow_move->home (250-266 fit · 365-346 fwd*) |
| Thu 20:00 | NCAT@HOW | total | under | +0 | 4-1 | 145.5 (-110) | 146.5 |  | 13% / 14% | 408 | follow_move->under (301-305 fit · 446-425 fwd*); rlm_quiet->under (88-108 fit · 193-188 fwd*); money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->under (328-345 fit · 484-479 fwd*); money_moving->under (323-353 fit · 485-484 fwd*) |
| Thu 21:00 | COOK@IOWA | spread | home | +0 | 4-0 | -27.5 (-110) | -25.5 |  | 48% / 83% | 348 | follow_move->home (250-266 fit · 365-346 fwd*); money_level->home (320-335 fit · 460-433 fwd*); sharp_gap->home (329-318 fit · 436-444 fwd*); money_moving->home (326-321 fit · 438-442 fwd*) |
| Thu 21:00 | COOK@IOWA | total | over | +0 | 1-0 | 140.5 (-115) | 140.5 |  | 91% / 91% | 348 | money_level->over (358-329 fit · 492-518 fwd*) |
| Thu 21:00 | COOK@IOWA | moneyline | home | +0 | 4-1 | -30000 (-30000) | -10000 |  | 96% / 100% | 348 | follow_move->home (321-205 fit · 424-438 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->home (206-331 fit · 364-492 fwd*); money_moving->home (214-321 fit · 372-483 fwd*); consensus_gap->away (141-279 fit · 256-202 fwd*) |
| Thu 21:00 | JKST@OKLA | spread | away | +0 | 4-1 | 27.5 (-114) | 28.5 |  | 42% / 44% | 313 | follow_move->away (250-266 fit · 365-346 fwd*); rlm_quiet->away (47-47 fit · 88-82 fwd*); money_level->home (320-335 fit · 460-433 fwd*); sharp_gap->away (329-318 fit · 436-444 fwd*); money_moving->away (326-321 fit · 438-442 fwd*) |
| Thu 21:00 | JKST@OKLA | total | over | +0 | 2-0 | 144.5 (-110) | 142.5 |  | 92% / 92% | 313 | follow_move->over (301-305 fit · 446-425 fwd*); money_level->over (358-329 fit · 492-518 fwd*) |
| Thu 21:00 | JKST@OKLA | moneyline | home | +0 | 4-1 | -30000 (-30000) | -10000 |  | 94% / 100% | 313 | follow_move->home (321-205 fit · 424-438 fwd*); money_level->home (423-160 fit · 645-288 fwd*); sharp_gap->home (206-331 fit · 364-492 fwd*); money_moving->home (214-321 fit · 372-483 fwd*); consensus_gap->away (141-279 fit · 256-202 fwd*) |
| Thu 19:00 | COPP@LIB | spread | away | -0.1 | 1-1 | 20.5 (-110) | 21.5 |  | 0% / 0% | 252 | follow_move->away (250-266 fit · 365-346 fwd*); consensus_gap->home (86-75 fit · 87-75 fwd*) |
| Thu 20:30 | NICH@HCU | spread | home | -0.1 | 1-1 | -9.5 (-110) | -8.5 |  | 0% / 0% | 408 | follow_move->home (250-266 fit · 365-346 fwd*); consensus_gap->away (86-75 fit · 87-75 fwd*) |
| Thu 18:00 | ILST@MURR | total | over | -1.8 | 5-1 | 152.5 (-110) | 148.5 | 152 ($500) | 86% / 88% | 701 | follow_move->over (301-305 fit · 446-425 fwd*); money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->over (328-345 fit · 484-479 fwd*); money_moving->over (323-353 fit · 485-484 fwd*); pin_value->under (181-161 fit · 281-242 fwd*); pin_move->over (202-195 fit · 298-299 fwd*) |
| Thu 21:30 | CLEV@ORST | total | over | -4 | 5-1 | 158.5 (-105) | 156.5 | 158.5 ($500) | 86% / 91% | 434 | follow_move->over (301-305 fit · 446-425 fwd*); money_level->over (358-329 fit · 492-518 fwd*); sharp_gap->over (328-345 fit · 484-479 fwd*); money_moving->over (323-353 fit · 485-484 fwd*); consensus_gap->under (107-102 fit · 122-99 fwd*); pin_move->over (202-195 fit · 298-299 fwd*) |

