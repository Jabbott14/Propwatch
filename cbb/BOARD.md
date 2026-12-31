# CBB board

Generated 2026-12-31 02:26 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | ECU@MEM | moneyline | away | Pinnacle | 1033 -> 1024 | — | 1100 | 2% | 2.0 | 141-167 fit · 272-355 fwd |
| FanDuel moved vs public | CONN@BUT | moneyline | home | FanDuel | 298 -> 290 |  | 290 | 2% | 7.5 | 203-228 fit · 380-511 fwd |
| FanDuel moved vs public | ECU@MEM | moneyline | away | FanDuel | 1400 -> 1100 | — | 1100 | 2% | 2.0 | 203-228 fit · 380-511 fwd |
| FanDuel moved vs public | USM@GAST | moneyline | away | FanDuel | 310 -> 255 |  | 255 | 1% | 65.0 | 203-228 fit · 380-511 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 21:30 | ECU@MEM | spread | home **SPLIT** | +0.2 | 5-2 | -16.5 (-120) | -19.5 | -17.5 ($3,000) **retraced +1** | 49% / 54% | 2216 | money_delta->home (125-128 fit · 208-204 fwd*); follow_move->away (250-266 fit · 500-480 fwd*); money_level->home (320-335 fit · 657-607 fwd*); sharp_gap->home (329-318 fit · 618-625 fwd*); money_moving->home (326-321 fit · 622-621 fwd*); pin_value->home (163-150 fit · 333-288 fwd*); pin_move->away (195-216 fit · 407-385 fwd*) |
| Thu 13:00 | MONM@STON | total | over | +3.1 | 4-0 | 135.5 (-115) | 135.5 |  | 89% / 92% | 111 | money_level->over (358-329 fit · 686-709 fwd*); sharp_gap->over (328-345 fit · 658-673 fwd*); money_moving->over (323-353 fit · 655-684 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 14:00 | NCAT@ELON | total | over | +3.1 | 1-0 | 146.5 (-110) | 146.5 |  | 0% / 0% | 70 | consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 16:00 | NE@COFC | total | over | +3.1 | 1-0 | 162.5 (-115) | 162.5 |  | 0% / 0% | 50 | consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 16:00 | CSN@SAC | total | over | +3.1 | 2-0 | 167.5 (-115) | 166.5 |  | 0% / 0% | 95 | follow_move->over (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 13:00 | TROY@APP | moneyline | home **SPLIT** | +0 | 3-2 | -480 (-480) | -550 |  | 99% / 100% | 146 | follow_move->away (321-205 fit · 582-591 fwd*); rlm_quiet->away (54-110 fit · 155-397 fwd*); money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*) |
| Thu 14:00 | ULM@ODU | moneyline | away **SPLIT** | +0 | 3-2 | 1000 (+1000) | 920 |  | 1% / 5% | 95 | follow_move->home (321-205 fit · 582-591 fwd*); money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); money_moving->away (214-321 fit · 515-655 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 14:00 | CAMP@UNCW | moneyline | home **SPLIT** | +0 | 4-2 | -350 (-350) | -465 |  | 99% / 100% | 121 | follow_move->away (321-205 fit · 582-591 fwd*); rlm_quiet->away (54-110 fit · 155-397 fwd*); money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 15:00 | UL@GASO | total | over **SPLIT** | +0 | 3-2 | 139.5 (-112) | 141.5 |  | 81% / 83% | 252 | follow_move->under (301-305 fit · 619-580 fwd*); rlm_quiet->under (88-108 fit · 256-248 fwd*); money_level->over (358-329 fit · 686-709 fwd*); sharp_gap->over (328-345 fit · 658-673 fwd*); money_moving->over (323-353 fit · 655-684 fwd*) |
| Thu 16:00 | USA@MRSH | moneyline | away **SPLIT** | +0 | 3-2 | 320 (+320) | 330 |  | 0% / 1% | 85 | follow_move->away (321-205 fit · 582-591 fwd*); money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); money_moving->away (214-321 fit · 515-655 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 16:30 | SEMO@EIU | moneyline | home **SPLIT** | +0 | 3-2 | 158 (+158) | 165 |  | 5% / 3% | 85 | follow_move->home (321-205 fit · 582-591 fwd*); rlm_quiet->home (54-110 fit · 155-397 fwd*); money_level->away (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 17:00 | SUU@EWU | moneyline | home **SPLIT** | +0 | 4-2 | -265 (-265) | -281 |  | 98% / 99% | 60 | follow_move->away (321-205 fit · 582-591 fwd*); rlm_quiet->away (54-110 fit · 155-397 fwd*); money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 18:00 | UCI@LBSU | moneyline | away **SPLIT** | +0 | 2-2 | -500 (-500) | -444 |  | 99% / 97% | 116 | follow_move->away (321-205 fit · 582-591 fwd*); money_level->away (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*) |
| Wed 21:30 | ECU@MEM | total | under **SPLIT** | -4.6 | 5-3 | 156.5 (-105) | 158.5 | 157 ($1,500) | 39% / 46% | 2216 | money_delta->under (147-135 fit · 270-241 fwd*); follow_move->under (301-305 fit · 619-580 fwd*); money_level->over (358-329 fit · 686-709 fwd*); sharp_gap->under (328-345 fit · 658-673 fwd*); money_moving->under (323-353 fit · 655-684 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*); pin_value->over (181-161 fit · 388-328 fwd*); pin_move->under (202-195 fit · 428-396 fwd*) |
| Wed 21:30 | ECU@MEM | moneyline | away | +0 | 8-1 | 1100 (+1100) | 1400 | 1024 ($3,000) | 2% / 4% | 2216 | follow_move->away (321-205 fit · 582-591 fwd*); rlm_ratio->away (39-80 fit · 99-258 fwd*); rlm_quiet->away (54-110 fit · 155-397 fwd*); money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); money_moving->away (214-321 fit · 515-655 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*); pin_value->away (18-55 fit · 28-70 fwd*); pin_rlm->away (39-77 fit · 76-206 fwd*) |
| Thu 13:00 | TROY@APP | total | under | +0 | 3-0 | 136.5 (-110) | 136.5 |  | 12% / 54% | 146 | money_level->under (358-329 fit · 686-709 fwd*); sharp_gap->under (328-345 fit · 658-673 fwd*); money_moving->under (323-353 fit · 655-684 fwd*) |
| Thu 13:00 | MONM@STON | moneyline | home | +0 | 3-1 | -385 (-385) | -385 |  | 99% / 100% | 111 | money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 13:00 | USM@GAST | spread | away | +0 | 1-0 | 7.5 (-110) | 8.5 |  | 0% / 0% | 95 | follow_move->away (250-266 fit · 500-480 fwd*) |
| Thu 13:00 | USM@GAST | total | over | +0 | 4-0 | 149.5 (-115) | 148.5 |  | 67% / 76% | 95 | follow_move->over (301-305 fit · 619-580 fwd*); money_level->over (358-329 fit · 686-709 fwd*); sharp_gap->over (328-345 fit · 658-673 fwd*); money_moving->over (323-353 fit · 655-684 fwd*) |
| Thu 13:00 | USM@GAST | moneyline | away | +0 | 6-0 | 255 (+255) | 310 |  | 1% / 65% | 95 | money_delta->away (50-169 fit · 133-300 fwd*); follow_move->away (321-205 fit · 582-591 fwd*); rlm_ratio->away (39-80 fit · 99-258 fwd*); money_level->away (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); money_moving->away (214-321 fit · 515-655 fwd*) |
| Thu 14:00 | ULM@ODU | spread | away | +0 | 1-0 | 15.5 (-110) | 15.5 |  | 0% / 0% | 95 | consensus_gap->away (86-75 fit · 118-105 fwd*) |
| Thu 14:00 | ULM@ODU | total | over | +0 | 4-0 | 140.5 (-115) | 139.5 |  | 77% / 83% | 95 | follow_move->over (301-305 fit · 619-580 fwd*); money_level->over (358-329 fit · 686-709 fwd*); sharp_gap->over (328-345 fit · 658-673 fwd*); money_moving->over (323-353 fit · 655-684 fwd*) |
| Thu 14:00 | CAMP@UNCW | spread | away | +0 | 1-0 | 8.5 (-115) | 9.5 |  | 0% / 0% | 121 | follow_move->away (250-266 fit · 500-480 fwd*) |
| Thu 14:00 | NCAT@ELON | moneyline | away | +0 | 3-1 | 270 (+270) | 270 |  | 1% / 2% | 70 | money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); money_moving->away (214-321 fit · 515-655 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 14:00 | DREX@WM | spread | home | +0 | 1-1 | -9.5 (-104) | -8.5 |  | 0% / 0% | 80 | follow_move->home (250-266 fit · 500-480 fwd*); consensus_gap->away (86-75 fit · 118-105 fwd*) |
| Thu 14:00 | DREX@WM | moneyline | home | +0 | 3-0 | -450 (-450) | -385 |  | 99% / 99% | 80 | follow_move->home (321-205 fit · 582-591 fwd*); money_level->home (423-160 fit · 889-376 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 14:00 | ARST@JMU | moneyline | away | +0 | 3-1 | 136 (+136) | 136 |  | 7% / 70% | 136 | money_level->away (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); money_moving->away (214-321 fit · 515-655 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 15:00 | UL@GASO | moneyline | home | +0 | 1-0 | -122 (-122) | -122 |  | 0% / 0% | 252 | consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 15:00 | LT@CCAR | total | over | +0 | 3-0 | 135.5 (-108) | 135.5 |  | 91% / 94% | 80 | money_level->over (358-329 fit · 686-709 fwd*); sharp_gap->over (328-345 fit · 658-673 fwd*); money_moving->over (323-353 fit · 655-684 fwd*) |
| Thu 15:00 | LT@CCAR | moneyline | away | +0 | 1-0 | -111 (-111) | -111 |  | 0% / 0% | 80 | consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 15:00 | UWG@LIP | spread | away | +0 | 1-1 | 5.5 (-102) | 6.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 500-480 fwd*); consensus_gap->home (86-75 fit · 118-105 fwd*) |
| Thu 15:00 | UWG@LIP | moneyline | away | +0 | 1-0 | 205 (+205) | 225 |  | 0% / 0% |  | follow_move->away (321-205 fit · 582-591 fwd*) |
| Thu 15:30 | MOSU@SHSU | moneyline | home | +0 | 3-0 | -2000 (-2000) | -2000 |  | 99% / 100% | 75 | money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*) |
| Thu 16:00 | NE@COFC | moneyline | home | +0 | 2-1 | -320 (-320) | -345 |  | 100% / 100% | 50 | follow_move->away (321-205 fit · 582-591 fwd*); money_level->home (423-160 fit · 889-376 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 16:00 | USA@MRSH | spread | away | +0 | 1-0 | 8.5 (-102) | 9 |  | 0% / 0% | 85 | follow_move->away (250-266 fit · 500-480 fwd*) |
| Thu 16:00 | USA@MRSH | total | under | +0 | 1-0 | 145.5 (-110) | 147 |  | 0% / 0% | 85 | follow_move->under (301-305 fit · 619-580 fwd*) |
| Thu 16:00 | NAU@WEB | spread | home | +0 | 1-0 | 3.5 (-120) | 3.5 |  | 0% / 0% | 75 | consensus_gap->home (86-75 fit · 118-105 fwd*) |
| Thu 16:00 | NAU@WEB | total | under | +0 | 1-0 | 154.5 (-110) | 155.5 |  | 0% / 0% | 75 | follow_move->under (301-305 fit · 619-580 fwd*) |
| Thu 16:00 | NAU@WEB | moneyline | away | +0 | 3-1 | -152 (-152) | -152 |  | 87% / 93% | 75 | money_level->away (423-160 fit · 889-376 fwd*); sharp_gap->away (206-331 fit · 510-665 fwd*); money_moving->away (214-321 fit · 515-655 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 16:00 | CSB@UVU | spread | away | +0 | 1-0 | 5.5 (-105) | 6 |  | 0% / 0% | 111 | follow_move->away (250-266 fit · 500-480 fwd*) |
| Thu 16:00 | CSB@UVU | moneyline | home | +0 | 3-0 | -240 (-240) | -240 |  | 98% / 100% | 111 | money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*) |
| Thu 16:00 | PRST@MTST | spread | home | +0 | 1-0 | -6.5 (-110) | -6.5 |  | 0% / 0% | 50 | consensus_gap->home (86-75 fit · 118-105 fwd*) |
| Thu 16:00 | PRST@MTST | total | over | +0 | 1-0 | 149.5 (-115) | 148.5 |  | 0% / 0% | 50 | follow_move->over (301-305 fit · 619-580 fwd*) |
| Thu 16:00 | PRST@MTST | moneyline | home | +0 | 4-1 | -285 (-285) | -275 |  | 98% / 99% | 50 | follow_move->home (321-205 fit · 582-591 fwd*); money_level->home (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 16:00 | CSN@SAC | moneyline | home | +0 | 1-1 | -102 (-102) | 104 |  | 0% / 0% | 95 | follow_move->home (321-205 fit · 582-591 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 16:00 | FIU@NMSU | spread | away | +0 | 1-0 | 3.5 (-110) | 4 |  | 0% / 0% | 85 | follow_move->away (250-266 fit · 500-480 fwd*) |
| Thu 16:00 | FIU@NMSU | total | over | +0 | 1-0 | 156.5 (-115) | 153.5 |  | 0% / 0% | 85 | follow_move->over (301-305 fit · 619-580 fwd*) |
| Thu 16:00 | FIU@NMSU | moneyline | away | +0 | 3-1 | 136 (+136) | 142 |  | 7% / 7% | 85 | follow_move->away (321-205 fit · 582-591 fwd*); rlm_quiet->away (54-110 fit · 155-397 fwd*); money_level->home (423-160 fit · 889-376 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 16:00 | UNF@AC | moneyline | away | +0 | 1-0 | 190 (+190) | 195 |  | 0% / 0% |  | follow_move->away (321-205 fit · 582-591 fwd*) |
| Thu 17:00 | MARQ@CREI | spread | home | +0 | 1-0 | -1.5 (-110) | 2 |  | 0% / 0% | 227 | follow_move->home (250-266 fit · 500-480 fwd*) |
| Thu 17:00 | MARQ@CREI | total | over | +0 | 1-0 | 148.5 (-110) | 146.5 |  | 0% / 0% | 227 | follow_move->over (301-305 fit · 619-580 fwd*) |
| Thu 17:00 | MARQ@CREI | moneyline | home | +0 | 2-0 | -122 (-122) | 107 |  | 0% / 0% | 227 | follow_move->home (321-205 fit · 582-591 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 17:00 | UCSD@CSF | moneyline | away | +0 | 1-1 | 184 (+184) | 185 |  | 0% / 0% | 90 | follow_move->away (321-205 fit · 582-591 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 17:00 | CP@UCRV | total | under | +0 | 1-0 | 161.5 (-110) | 162.5 |  | 0% / 0% | 65 | follow_move->under (301-305 fit · 619-580 fwd*) |
| Thu 17:00 | CP@UCRV | moneyline | away | +0 | 1-1 | -108 (-108) | 102 |  | 0% / 0% | 65 | follow_move->away (321-205 fit · 582-591 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 17:00 | MTU@JVST | spread | home | +0 | 1-0 | -1.5 (-105) | 1.5 |  | 0% / 0% | 257 | follow_move->home (250-266 fit · 500-480 fwd*) |
| Thu 17:00 | MTU@JVST | moneyline | home | +0 | 1-1 | -118 (-118) | -113 |  | 0% / 0% | 257 | follow_move->home (321-205 fit · 582-591 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 18:00 | UNCO@MONT | moneyline | away | +0 | 1-1 | 176 (+176) | 178 |  | 0% / 0% | 75 | follow_move->away (321-205 fit · 582-591 fwd*); consensus_gap->home (141-279 fit · 344-283 fwd*) |
| Thu 18:00 | WKU@KENN | moneyline | home | +0 | 1-1 | 102 (+102) | 114 |  | 0% / 0% | 85 | follow_move->home (321-205 fit · 582-591 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 18:00 | UCI@LBSU | spread | away | +0 | 1-0 | -10.5 (-102) | -9.5 |  | 0% / 0% | 116 | follow_move->away (250-266 fit · 500-480 fwd*) |
| Thu 18:00 | CHAR@FAU | total | over | +0 | 1-0 | 151.5 (-106) | 150.5 |  | 0% / 0% | 292 | follow_move->over (301-305 fit · 619-580 fwd*) |
| Thu 18:00 | CHAR@FAU | moneyline | home | +0 | 1-1 | 114 (+114) | 121 |  | 0% / 0% | 292 | follow_move->home (321-205 fit · 582-591 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 19:00 | CONN@BUT | moneyline | home | +0 | 6-1 | 290 (+290) | 298 |  | 2% / 15% | 464 | money_delta->home (50-169 fit · 133-300 fwd*); follow_move->home (321-205 fit · 582-591 fwd*); rlm_ratio->home (39-80 fit · 99-258 fwd*); rlm_quiet->home (54-110 fit · 155-397 fwd*); money_level->away (423-160 fit · 889-376 fwd*); sharp_gap->home (206-331 fit · 510-665 fwd*); money_moving->home (214-321 fit · 515-655 fwd*) |
| Thu 20:00 | UNT@WICH | total | under | +0 | 1-0 | 145.5 (-110) | 146.5 |  | 0% / 0% | 95 | follow_move->under (301-305 fit · 619-580 fwd*) |
| Thu 20:00 | UNT@WICH | moneyline | home | +0 | 1-1 | -520 (-520) | -520 |  | 99% / 99% | 95 | money_level->home (423-160 fit · 889-376 fwd*); consensus_gap->away (141-279 fit · 344-283 fwd*) |
| Thu 20:00 | COR@GONZ | spread | away | +0 | 1-0 | 32.5 (-110) | 33.5 |  | 0% / 0% | 80 | follow_move->away (250-266 fit · 500-480 fwd*) |
| Thu 20:30 | TNST@USI | moneyline | away | +0 | 1-0 | -345 (-345) | -309 |  | 0% / 0% | 80 | follow_move->away (321-205 fit · 582-591 fwd*) |
| Thu 21:00 | UTU@IDHO | moneyline | home | +0 | 1-0 | -275 (-275) | -260 |  | 0% / 0% | 45 | follow_move->home (321-205 fit · 582-591 fwd*) |
| Thu 21:00 | UCSB@CBU | spread | away | +0 | 1-1 | -9.5 (-102) | -7.5 |  | 0% / 0% | 75 | follow_move->away (250-266 fit · 500-480 fwd*); consensus_gap->home (86-75 fit · 118-105 fwd*) |
| Thu 21:00 | UCSB@CBU | moneyline | away | +0 | 1-0 | -410 (-410) | -345 |  | 0% / 0% | 75 | follow_move->away (321-205 fit · 582-591 fwd*) |
| Thu 15:00 | UWG@LIP | total | under | -3.1 | 1-1 | 163.5 (-105) | 164.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 17:00 | UCSD@CSF | total | under | -3.1 | 1-1 | 164.5 (-105) | 165.5 |  | 0% / 0% | 90 | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 17:00 | SUU@EWU | total | under | -3.1 | 1-1 | 151.5 (-110) | 152.5 |  | 0% / 0% | 60 | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 18:00 | UNCO@MONT | total | over | -3.1 | 1-1 | 144.5 (-110) | 143.5 |  | 0% / 0% | 75 | follow_move->over (301-305 fit · 619-580 fwd*); consensus_gap->under (107-102 fit · 171-142 fwd*) |
| Thu 18:00 | WKU@KENN | total | under | -3.1 | 1-1 | 160.5 (-105) | 162.5 |  | 0% / 0% | 85 | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 19:00 | CONN@BUT | total | under | -3.1 | 1-1 | 145.5 (-105) | 148.5 |  | 0% / 0% | 464 | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 20:00 | COR@GONZ | total | under | -3.1 | 1-1 | 166.5 (-105) | 168.5 |  | 0% / 0% | 80 | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 21:00 | UTU@IDHO | total | under | -3.1 | 1-1 | 154.5 (-110) | 155.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |
| Thu 21:00 | UCSB@CBU | total | under | -3.1 | 1-1 | 140.5 (-105) | 141.5 |  | 0% / 0% | 75 | follow_move->under (301-305 fit · 619-580 fwd*); consensus_gap->over (107-102 fit · 171-142 fwd*) |

