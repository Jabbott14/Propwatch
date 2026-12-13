# CBB board

Generated 2026-12-13 01:46 UTC. Upcoming games with a FanDuel line. Every game is listed;
nothing is cut.

**FEED WARNING: Action Network has carried NO FanDuel (book 69) CBB rows since 2026-12-11T0457Z; newest snapshot 2026-12-13T0143Z. Games below use FanDuel's own lobby line + AN's consensus split (cbb/fdref.py).**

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
| PINNACLE moved vs public | GONZ@CREI | spread | home | Pinnacle | 1.5 -> -1.5 | — | -1.5 | 38% | 1.21 | 141-167 fit · 179-234 fwd |
| PINNACLE moved vs public | SUU@SJSU | spread | away | Pinnacle | 14.5 -> 12.5 | — | 12.5 | 38% | 1.63 | 141-167 fit · 179-234 fwd |
| PINNACLE moved vs public | UND@CSN | moneyline | away | Pinnacle | 453 -> 434 | — | 430 | 2% | 9.5 | 141-167 fit · 179-234 fwd |
| FanDuel moved vs public | AC@UTAH | moneyline | away | FanDuel | 550 (other side moved) |  | 550 | 2% | 27.5 | 203-228 fit · 259-343 fwd |
| FanDuel moved vs public | ECU@APP | moneyline | away | FanDuel | 200 -> 198 |  | 198 | 7% | 12.43 | 203-228 fit · 259-343 fwd |
| FanDuel moved vs public | GONZ@CREI | spread | home | FanDuel | 1.5 -> -1.5 | — | -1.5 | 38% | 1.21 | 203-228 fit · 259-343 fwd |
| FanDuel moved vs public | MURR@SCU | total | over | FanDuel | 165.5 -> 167.5 |  | 167.5 | 42% | 1.64 | 203-228 fit · 259-343 fwd |
| FanDuel moved vs public | SELA@HAW | moneyline | away | FanDuel | 550 -> 530 |  | 530 | 1% | 36.0 | 203-228 fit · 259-343 fwd |
| FanDuel moved vs public | SUU@SJSU | spread | away | FanDuel | 15.5 -> 12.5 | — | 12.5 | 38% | 1.63 | 203-228 fit · 259-343 fwd |
| FanDuel moved vs public | WIN@USU | total | over | FanDuel | 171.5 -> 172.5 | **+1.5** | 172.5 | 19% | 4.05 | 203-228 fit · 259-343 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 21:00 | SUU@SJSU | moneyline | away **SPLIT** | +6.9 | 3-3 | 590 (+590) | 850 | 678 ($3,000) | 2% / 2% | 1332 | follow_move->away (321-205 fit · 369-402 fwd*); rlm_quiet->away (54-110 fit · 107-261 fwd*); money_level->home (423-160 fit · 567-266 fwd*); money_moving->home (214-321 fit · 321-439 fwd*); consensus_gap->home (141-279 fit · 233-179 fwd*); pin_move->away (104-106 fit · 180-185 fwd*) |
| Sat 22:00 | GONZ@CREI | moneyline | home **SPLIT** | +6.9 | 3-3 | -113 (-113) | 119 | -112 ($3,000) **retraced +2.5** | 43% / 24% | 8517 | follow_move->home (321-205 fit · 369-402 fwd*); rlm_quiet->home (54-110 fit · 107-261 fwd*); money_level->away (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*); pin_move->home (104-106 fit · 180-185 fwd*) |
| Sat 21:00 | SUU@SJSU | spread | away | +8.6 | 7-0 | 12.5 (-110) | 15.5 | 12.5 ($3,000) | 38% / 62% | 1332 | follow_move->away (250-266 fit · 315-307 fwd*); rlm_ratio->away (42-44 fit · 41-36 fwd*); money_level->away (320-335 fit · 396-374 fwd*); sharp_gap->away (329-318 fit · 382-383 fwd*); money_moving->away (326-321 fit · 382-383 fwd*); pin_move->away (195-216 fit · 254-246 fwd*); pin_rlm->away (25-24 fit · 33-24 fwd*) |
| Sat 22:00 | GONZ@CREI | spread | home | +8.6 | 5-1 | -1.5 (+100) | 1.5 | -1.5 ($3,000) | 38% / 46% | 8517 | follow_move->home (250-266 fit · 315-307 fwd*); rlm_ratio->home (42-44 fit · 41-36 fwd*); money_level->away (320-335 fit · 396-374 fwd*); sharp_gap->home (329-318 fit · 382-383 fwd*); pin_move->home (195-216 fit · 254-246 fwd*); pin_rlm->home (25-24 fit · 33-24 fwd*) |
| Sat 22:00 | WIN@USU | total | over | +3.1 | 5-0 | 172.5 (-115) | 171.5 | 173 ($500) **retraced +1.5** | 19% / 77% | 1580 | follow_move->over (301-305 fit · 386-382 fwd*); rlm_ratio->over (122-104 fit · 146-125 fwd*); money_level->over (358-329 fit · 434-459 fwd*); sharp_gap->over (328-345 fit · 425-426 fwd*); pin_value->over (181-161 fit · 237-219 fwd*) |
| Sun 00:00 | MURR@SCU | total | over | +3.1 | 4-1 | 167.5 (-115) | 165.5 |  | 42% / 69% | 2897 | follow_move->over (301-305 fit · 386-382 fwd*); rlm_ratio->over (122-104 fit · 146-125 fwd*); money_level->over (358-329 fit · 434-459 fwd*); sharp_gap->over (328-345 fit · 425-426 fwd*); money_moving->under (323-353 fit · 430-428 fwd*) |
| Sun 13:00 | ECU@APP | total | over | +3 | 1-0 | 138.5 (-110) | 138.5 |  | 0% / 0% | 50 | consensus_gap->over (107-102 fit · 106-88 fwd*) |
| Sun 17:00 | PEPP@SAC | total | over | +3 | 1-0 | 152.5 (-110) | 152.5 |  | 0% / 0% | 60 | consensus_gap->over (107-102 fit · 106-88 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 21:00 | SUU@SJSU | total | under **SPLIT** | +0 | 4-2 | 150.5 (-105) | 152.5 | 151 ($1,500) **retraced +2** | 58% / 54% | 1332 | follow_move->under (301-305 fit · 386-382 fwd*); money_level->under (358-329 fit · 434-459 fwd*); sharp_gap->over (328-345 fit · 425-426 fwd*); money_moving->under (323-353 fit · 430-428 fwd*); pin_value->over (181-161 fit · 237-219 fwd*); pin_move->under (202-195 fit · 257-267 fwd*) |
| Sat 21:00 | CARK@COLO | moneyline | away **SPLIT** | +0 | 5-2 | 610 (+610) | 525 | 525 ($3,000) | 2% / 10% | 1580 | money_delta->away (50-169 fit · 93-201 fwd*); follow_move->home (321-205 fit · 369-402 fwd*); money_level->home (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*); consensus_gap->away (141-279 fit · 233-179 fwd*); pin_value->away (18-55 fit · 23-48 fwd*) |
| Sat 22:00 | UND@CSN | spread | home **SPLIT** | +0 | 3-2 | -10.5 (-110) | -9.5 | -10.5 ($3,000) | 35% / 40% | 1201 | follow_move->home (250-266 fit · 315-307 fwd*); rlm_quiet->home (47-47 fit · 76-73 fwd*); money_level->away (320-335 fit · 396-374 fwd*); sharp_gap->home (329-318 fit · 382-383 fwd*); money_moving->away (326-321 fit · 382-383 fwd*) |
| Sat 22:00 | UND@CSN | moneyline | away **SPLIT** | +0 | 4-2 | 430 (+430) | 375 | 434 ($3,000) | 2% / 19% | 1201 | money_delta->away (50-169 fit · 93-201 fwd*); follow_move->home (321-205 fit · 369-402 fwd*); money_level->home (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*); pin_rlm->away (39-77 fit · 56-135 fwd*) |
| Sun 00:00 | MURR@SCU | spread | away **SPLIT** | +0 | 2-2 | -4.5 (-110) | -3.5 |  | 38% / 36% | 2897 | follow_move->away (250-266 fit · 315-307 fwd*); rlm_quiet->away (47-47 fit · 76-73 fwd*); money_level->home (320-335 fit · 396-374 fwd*); sharp_gap->home (329-318 fit · 382-383 fwd*) |
| Sun 00:00 | SELA@HAW | moneyline | away **SPLIT** | +0 | 4-2 | 530 (+530) | 550 |  | 1% / 36% | 833 | follow_move->away (321-205 fit · 369-402 fwd*); rlm_ratio->away (39-80 fit · 72-182 fwd*); rlm_quiet->away (54-110 fit · 107-261 fwd*); money_level->home (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->home (214-321 fit · 321-439 fwd*) |
| Sun 14:00 | USC@TTU | moneyline | home **SPLIT** | +0 | 2-2 | -194 (-194) | -189 |  | 87% / 53% | 126 | follow_move->home (321-205 fit · 369-402 fwd*); money_level->home (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*) |
| Sat 21:00 | CARK@COLO | total | over **SPLIT** | -3 | 4-3 | 149.5 (-115) | 147.5 | 150 ($1,500) | 61% / 57% | 1580 | follow_move->over (301-305 fit · 386-382 fwd*); money_level->over (358-329 fit · 434-459 fwd*); sharp_gap->under (328-345 fit · 425-426 fwd*); money_moving->under (323-353 fit · 430-428 fwd*); consensus_gap->under (107-102 fit · 106-88 fwd*); pin_value->over (181-161 fit · 237-219 fwd*); pin_move->over (202-195 fit · 257-267 fwd*) |
| Sat 21:00 | CARK@COLO | spread | home | +0 | 4-1 | -12.5 (-110) | -11.5 | -12.5 ($3,000) | 70% / 82% | 1580 | follow_move->home (250-266 fit · 315-307 fwd*); money_level->home (320-335 fit · 396-374 fwd*); sharp_gap->home (329-318 fit · 382-383 fwd*); money_moving->away (326-321 fit · 382-383 fwd*); pin_move->home (195-216 fit · 254-246 fwd*) |
| Sat 22:00 | UND@CSN | total | over | +0 | 2-1 | 164.5 (-115) | 164.5 | 165.5 ($1,500) | 38% / 43% | 1201 | money_level->under (358-329 fit · 434-459 fwd*); sharp_gap->over (328-345 fit · 425-426 fwd*); pin_value->over (181-161 fit · 237-219 fwd*) |
| Sat 22:00 | WIN@USU | spread | home | +0 | 6-0 | -32.5 (-110) | -31.5 | -33 ($1,000) | 62% / 76% | 1580 | follow_move->home (250-266 fit · 315-307 fwd*); money_level->home (320-335 fit · 396-374 fwd*); sharp_gap->home (329-318 fit · 382-383 fwd*); money_moving->home (326-321 fit · 382-383 fwd*); pin_value->home (163-150 fit · 217-193 fwd*); pin_move->home (195-216 fit · 254-246 fwd*) |
| Sat 22:00 | WIN@USU | moneyline | home | +0 | 4-0 | -100000 (-100000) | -10000 |  | 97% / 100% | 1580 | follow_move->home (321-205 fit · 369-402 fwd*); money_level->home (423-160 fit · 567-266 fwd*); sharp_gap->home (206-331 fit · 314-449 fwd*); money_moving->home (214-321 fit · 321-439 fwd*) |
| Sat 22:00 | SHSU@NEV | spread | home | +0 | 2-0 | -13.5 (-120) | -13.5 |  | 62% / 69% | 1529 | money_level->home (320-335 fit · 396-374 fwd*); sharp_gap->home (329-318 fit · 382-383 fwd*) |
| Sat 22:00 | SHSU@NEV | total | under | +0 | 3-0 | 152.5 (-110) | 152.5 |  | 77% / 90% | 1529 | money_level->under (358-329 fit · 434-459 fwd*); sharp_gap->under (328-345 fit · 425-426 fwd*); money_moving->under (323-353 fit · 430-428 fwd*) |
| Sat 22:00 | SHSU@NEV | moneyline | home | +0 | 3-1 | -1250 (-1250) | -1100 |  | 98% / 97% | 1529 | follow_move->home (321-205 fit · 369-402 fwd*); money_level->home (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->home (214-321 fit · 321-439 fwd*) |
| Sat 22:00 | GONZ@CREI | total | over | +0 | 5-1 | 160.5 (-115) | 159.5 | 161 ($1,500) | 46% / 66% | 8517 | follow_move->over (301-305 fit · 386-382 fwd*); money_level->over (358-329 fit · 434-459 fwd*); sharp_gap->over (328-345 fit · 425-426 fwd*); money_moving->under (323-353 fit · 430-428 fwd*); pin_value->over (181-161 fit · 237-219 fwd*); pin_move->over (202-195 fit · 257-267 fwd*) |
| Sun 00:00 | MURR@SCU | moneyline | away | +0 | 3-1 | -194 (-194) | -175 |  | 88% / 70% | 2897 | follow_move->away (321-205 fit · 369-402 fwd*); money_level->away (423-160 fit · 567-266 fwd*); sharp_gap->home (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*) |
| Sun 00:00 | SELA@HAW | total | under | +0 | 2-1 | 136.5 (-110) | 136.5 |  | 20% / 38% | 833 | money_level->over (358-329 fit · 434-459 fwd*); sharp_gap->under (328-345 fit · 425-426 fwd*); money_moving->under (323-353 fit · 430-428 fwd*) |
| Sun 12:00 | WCU@UVA | total | under | +0 | 1-0 | 148.5 (-105) | 149.5 |  | 0% / 0% | 65 | follow_move->under (301-305 fit · 386-382 fwd*) |
| Sun 12:00 | WCU@UVA | moneyline | home | +0 | 1-0 | -30000 (-30000) | -10000 |  | 0% / 0% | 65 | follow_move->home (321-205 fit · 369-402 fwd*) |
| Sun 13:00 | ECU@APP | moneyline | away | +0 | 5-0 | 198 (+198) | 200 |  | 7% / 87% | 50 | follow_move->away (321-205 fit · 369-402 fwd*); rlm_ratio->away (39-80 fit · 72-182 fwd*); money_level->away (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*) |
| Sun 14:00 | USC@TTU | spread | home | +0 | 2-0 | -4.5 (-112) | -3.5 |  | 0% / 0% | 126 | follow_move->home (250-266 fit · 315-307 fwd*); consensus_gap->home (86-75 fit · 79-72 fwd*) |
| Sun 15:00 | AC@UTAH | moneyline | away | +0 | 5-0 | 550 (+550) | 550 |  | 2% / 55% | 60 | follow_move->away (321-205 fit · 369-402 fwd*); rlm_ratio->away (39-80 fit · 72-182 fwd*); money_level->away (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*) |
| Sun 15:30 | LSU@HOU | moneyline | away | +0 | 4-1 | 520 (+520) | 498 |  | 7% / 62% | 95 | money_delta->away (50-169 fit · 93-201 fwd*); follow_move->home (321-205 fit · 369-402 fwd*); money_level->away (423-160 fit · 567-266 fwd*); sharp_gap->away (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*) |
| Sun 16:00 | EWU@PORT | spread | away | +0 | 1-0 | 3.5 (-102) | 4.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 315-307 fwd*) |
| Sun 16:00 | EWU@PORT | total | over | +0 | 1-0 | 155.5 (-110) | 153.5 |  | 0% / 0% | 50 | follow_move->over (301-305 fit · 386-382 fwd*) |
| Sun 16:00 | EWU@PORT | moneyline | away | +0 | 1-0 | 142 (+142) | 170 |  | 0% / 0% | 50 | follow_move->away (321-205 fit · 369-402 fwd*) |
| Sun 16:30 | TXST@UNT | spread | away | +0 | 1-0 | -2.5 (-110) | -1.5 |  | 0% / 0% | 60 | follow_move->away (250-266 fit · 315-307 fwd*) |
| Sun 16:30 | TXST@UNT | total | over | +0 | 1-0 | 134.5 (-110) | 133.5 |  | 0% / 0% | 60 | follow_move->over (301-305 fit · 386-382 fwd*) |
| Sun 16:30 | TXST@UNT | moneyline | home | +0 | 1-1 | 114 (+114) | 120 |  | 0% / 0% | 60 | follow_move->home (321-205 fit · 369-402 fwd*); consensus_gap->away (141-279 fit · 233-179 fwd*) |
| Sun 17:00 | PEPP@SAC | moneyline | home | +0 | 1-0 | 142 (+142) | 145 |  | 0% / 0% | 60 | follow_move->home (321-205 fit · 369-402 fwd*) |
| Sun 17:00 | NDSU@ILST | total | over | +0 | 1-0 | 147.5 (-115) | 146.5 |  | 0% / 0% | 50 | follow_move->over (301-305 fit · 386-382 fwd*) |
| Sun 17:00 | UTA@ARK | spread | away | +0 | 1-1 | 22.5 (-102) | 23.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 315-307 fwd*); consensus_gap->home (86-75 fit · 79-72 fwd*) |
| Sun 17:00 | UTA@ARK | moneyline | away | +0 | 1-0 | 2000 (+2000) | 2000 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 369-402 fwd*) |
| Sun 18:00 | WIU@IOWA | spread | away | +0 | 1-0 | 32.5 (-104) | 33.5 |  | 0% / 0% | 35 | follow_move->away (250-266 fit · 315-307 fwd*) |
| Sun 18:00 | WIU@IOWA | total | under | +0 | 1-0 | 131.5 (-110) | 132.5 |  | 0% / 0% | 35 | follow_move->under (301-305 fit · 386-382 fwd*) |
| Sun 19:00 | MCN@LMU | moneyline | home | +0 | 1-1 | 114 (+114) | 115 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 369-402 fwd*); consensus_gap->away (141-279 fit · 233-179 fwd*) |
| Sun 20:00 | UCLA@WASH | spread | away | +0 | 1-0 | -9.5 (-102) | -7.5 |  | 0% / 0% | 70 | follow_move->away (250-266 fit · 315-307 fwd*) |
| Sun 20:00 | UCLA@WASH | moneyline | away | +0 | 3-1 | -430 (-430) | -383 |  | 93% / 52% | 70 | follow_move->away (321-205 fit · 369-402 fwd*); money_level->away (423-160 fit · 567-266 fwd*); sharp_gap->home (206-331 fit · 314-449 fwd*); money_moving->away (214-321 fit · 321-439 fwd*) |
| Sun 15:00 | AC@UTAH | total | over | -3 | 1-1 | 140.5 (-110) | 139.5 |  | 0% / 0% | 60 | follow_move->over (301-305 fit · 386-382 fwd*); consensus_gap->under (107-102 fit · 106-88 fwd*) |
| Sun 17:00 | UTA@ARK | total | under | -3 | 1-1 | 155.5 (-110) | 156.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 386-382 fwd*); consensus_gap->over (107-102 fit · 106-88 fwd*) |

