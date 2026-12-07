# CBB board

Generated 2026-12-07 23:20 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | ALST@OKLA | total | under | Pinnacle | 141.5 -> 140 | — | 139.5 | 11% | 1.55 | 141-167 fit · 160-210 fwd |
| PINNACLE moved vs public | ETAM@LAM | moneyline | away | Pinnacle | 526 -> 471 | — | 440 | 6% | 2.17 | 141-167 fit · 160-210 fwd |
| PINNACLE moved vs public | FGCU@LMU | moneyline | away | Pinnacle | 272 -> 252 | — | 250 | 4% | 20.5 | 141-167 fit · 160-210 fwd |
| PINNACLE moved vs public | IND@IOWA | moneyline | away | Pinnacle | 133 -> 107 | **+1.2** | 104 | 37% | 1.7 | 141-167 fit · 160-210 fwd |
| PINNACLE moved vs public | MHU@COPP | total | under | Pinnacle | 129.5 -> 128.5 | — | 127.5 | 13% | 2.23 | 141-167 fit · 160-210 fwd |
| PINNACLE moved vs public | MHU@COPP | moneyline | home | Pinnacle | 127 -> 105 | — | -102 | 21% | 1.29 | 141-167 fit · 160-210 fwd |
| FanDuel moved vs public | ETAM@LAM | moneyline | away | FanDuel | 575 -> 440 | — | 440 | 6% | 2.17 | 203-228 fit · 234-304 fwd |
| FanDuel moved vs public | FGCU@LMU | moneyline | away | FanDuel | 350 -> 250 | — | 250 | 4% | 20.5 | 203-228 fit · 234-304 fwd |
| FanDuel moved vs public | IND@IOWA | moneyline | away | FanDuel | 126 -> 104 | **+1.2** | 104 | 37% | 1.7 | 203-228 fit · 234-304 fwd |
| FanDuel moved vs public | MHU@COPP | total | under | FanDuel | 132.5 -> 127.5 | — | 127.5 | 13% | 2.23 | 203-228 fit · 234-304 fwd |
| FanDuel moved vs public | MHU@COPP | moneyline | home | FanDuel | 155 -> -102 | — | -102 | 21% | 1.29 | 203-228 fit · 234-304 fwd |
| FanDuel moved vs public | NCCU@VCU | total | under | FanDuel | 142.5 -> 141.5 |  | 141.5 | 16% | 1.31 | 203-228 fit · 234-304 fwd |
| FanDuel moved vs public | WM@MISS | moneyline | away | FanDuel | 2100 -> 2000 |  | 2000 | 4% | 3.25 | 203-228 fit · 234-304 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 19:00 | ETAM@LAM | moneyline | away **SPLIT** | +7.3 | 8-2 | 440 (+440) | 575 | 471 ($1,000) | 6% / 13% | 2130 | money_delta->away (50-169 fit · 84-178 fwd*); follow_move->away (321-205 fit · 329-352 fwd*); rlm_ratio->away (39-80 fit · 69-162 fwd*); rlm_quiet->away (54-110 fit · 102-227 fwd*); money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*); pin_move->away (104-106 fit · 164-167 fwd*); pin_rlm->away (39-77 fit · 52-124 fwd*) |
| Mon 19:00 | MHU@COPP | moneyline | home **SPLIT** | +7.3 | 8-2 | -102 (-102) | 155 | 105 ($1,000) | 21% / 27% | 3564 | money_delta->home (50-169 fit · 84-178 fwd*); follow_move->home (321-205 fit · 329-352 fwd*); rlm_ratio->home (39-80 fit · 69-162 fwd*); rlm_quiet->home (54-110 fit · 102-227 fwd*); money_level->away (423-160 fit · 493-243 fwd*); sharp_gap->home (206-331 fit · 276-402 fwd*); money_moving->home (214-321 fit · 284-392 fwd*); consensus_gap->away (141-279 fit · 205-155 fwd*); pin_move->home (104-106 fit · 164-167 fwd*); pin_rlm->home (39-77 fit · 52-124 fwd*) |
| Mon 19:00 | MHU@COPP | total | under **SPLIT** | +6.3 | 7-2 | 127.5 (-105) | 132.5 | 128.5 ($500) | 13% / 29% | 3564 | follow_move->under (301-305 fit · 340-342 fwd*); rlm_ratio->under (122-104 fit · 131-112 fwd*); rlm_quiet->under (88-108 fit · 157-165 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->under (328-345 fit · 375-369 fwd*); money_moving->under (323-353 fit · 380-371 fwd*); pin_value->over (181-161 fit · 215-188 fwd*); pin_move->under (202-195 fit · 228-234 fwd*); pin_rlm->under (77-66 fit · 81-67 fwd*) |
| Mon 19:00 | AAMU@MSST | total | over **SPLIT** | +5.8 | 3-2 | 144.5 (-115) | 146.5 | 145 ($500) | 83% / 83% | 1585 | follow_move->under (301-305 fit · 340-342 fwd*); rlm_quiet->under (88-108 fit · 157-165 fwd*); money_level->over (358-329 fit · 382-401 fwd*); consensus_gap->over (107-102 fit · 93-74 fwd*); pin_value->over (181-161 fit · 215-188 fwd*) |
| Mon 19:00 | FDU@FOR | total | over **SPLIT** | +1.2 | 3-2 | 140.5 (-115) | 140.5 | 141 ($500) | 87% / 82% | 1751 | money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->under (328-345 fit · 375-369 fwd*); money_moving->under (323-353 fit · 380-371 fwd*); pin_value->over (181-161 fit · 215-188 fwd*); pin_move->over (202-195 fit · 228-234 fwd*) |
| Mon 19:00 | FDU@FOR | spread | home **SPLIT** | +0.9 | 4-3 | -16.5 (-115) | -14.5 | -17 ($1,000) | 33% / 31% | 1751 | follow_move->home (250-266 fit · 280-267 fwd*); rlm_quiet->home (47-47 fit · 66-60 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*); pin_value->home (163-150 fit · 191-166 fwd*); pin_move->home (195-216 fit · 228-212 fwd*) |
| Mon 19:00 | NJIT@HALL | spread | away **SPLIT** | +0.9 | 3-3 | 24.5 (-115) | 25.5 | 24.5 ($1,000) | 28% / 23% | 2478 | follow_move->away (250-266 fit · 280-267 fwd*); rlm_quiet->away (47-47 fit · 66-60 fwd*); money_level->home (320-335 fit · 339-324 fwd*); sharp_gap->home (329-318 fit · 322-335 fwd*); money_moving->home (326-321 fit · 322-335 fwd*); pin_move->away (195-216 fit · 228-212 fwd*) |
| Mon 19:00 | IND@IOWA | moneyline | away | +7.3 | 7-0 | 104 (+104) | 126 | 107 ($3,000) **retraced +1.2** | 37% / 63% | 11187 | follow_move->away (321-205 fit · 329-352 fwd*); rlm_ratio->away (39-80 fit · 69-162 fwd*); money_level->away (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*); pin_move->away (104-106 fit · 164-167 fwd*); pin_rlm->away (39-77 fit · 52-124 fwd*) |
| Mon 19:00 | PENN@LAF | moneyline | away | +7.3 | 5-0 | -205 (-205) | -150 | -201 ($1,000) | 87% / 93% | 3029 | follow_move->away (321-205 fit · 329-352 fwd*); money_level->away (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*); pin_move->away (104-106 fit · 164-167 fwd*) |
| Mon 19:30 | FGCU@LMU | moneyline | away | +7.3 | 8-1 | 250 (+250) | 350 | 252 ($1,000) | 4% / 82% | 2458 | money_delta->away (50-169 fit · 84-178 fwd*); follow_move->away (321-205 fit · 329-352 fwd*); rlm_ratio->away (39-80 fit · 69-162 fwd*); money_level->away (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*); pin_move->away (104-106 fit · 164-167 fwd*); pin_rlm->away (39-77 fit · 52-124 fwd*) |
| Mon 20:00 | WM@MISS | total | under | +5.3 | 4-1 | 157.5 (-110) | 156.5 |  | 19% / 61% | 3104 | money_delta->under (147-135 fit · 155-126 fwd*); follow_move->over (301-305 fit · 340-342 fwd*); money_level->under (358-329 fit · 382-401 fwd*); sharp_gap->under (328-345 fit · 375-369 fwd*); money_moving->under (323-353 fit · 380-371 fwd*) |
| Tue 18:30 | HOU@ALA | total | under | +4.6 | 2-0 | 155.5 (-110) | 156.5 |  | 0% / 0% | 227 | follow_move->under (301-305 fit · 340-342 fwd*); consensus_gap->under (107-102 fit · 93-74 fwd*) |
| Tue 19:00 | HOF@CLMB | total | over | +4.6 | 1-0 | 134.5 (-115) | 134.5 |  | 0% / 0% | 50 | consensus_gap->over (107-102 fit · 93-74 fwd*) |
| Tue 19:00 | ILL@MINN | total | over | +4.6 | 2-0 | 157.5 (-115) | 154.5 |  | 0% / 0% | 318 | follow_move->over (301-305 fit · 340-342 fwd*); consensus_gap->over (107-102 fit · 93-74 fwd*) |
| Tue 21:00 | NDSU@IDHO | total | over | +4.6 | 1-0 | 149.5 (-115) | 149.5 |  | 0% / 0% | 45 | consensus_gap->over (107-102 fit · 93-74 fwd*) |
| Mon 19:00 | NCCU@VCU | total | under | +3.1 | 5-1 | 141.5 (-108) | 142.5 |  | 16% / 21% | 1756 | follow_move->under (301-305 fit · 340-342 fwd*); rlm_ratio->under (122-104 fit · 131-112 fwd*); rlm_quiet->under (88-108 fit · 157-165 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->under (328-345 fit · 375-369 fwd*); money_moving->under (323-353 fit · 380-371 fwd*) |
| Mon 19:30 | FGCU@LMU | total | over | +1.2 | 6-0 | 146.5 (-115) | 144.5 | 147 ($500) | 90% / 93% | 2458 | follow_move->over (301-305 fit · 340-342 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->over (328-345 fit · 375-369 fwd*); money_moving->over (323-353 fit · 380-371 fwd*); pin_value->over (181-161 fit · 215-188 fwd*); pin_move->over (202-195 fit · 228-234 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 19:00 | IND@IOWA | spread | away **SPLIT** | +0 | 3-2 | 1.5 (-105) | 3.5 | 2 ($3,000) | 62% / 62% | 11187 | money_delta->home (125-128 fit · 91-93 fwd*); follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); pin_value->home (163-150 fit · 191-166 fwd*); pin_move->away (195-216 fit · 228-212 fwd*) |
| Mon 19:00 | FDU@FOR | moneyline | home **SPLIT** | +0 | 2-2 | -2500 (-2500) | -1200 |  | 93% / 73% | 1751 | follow_move->home (321-205 fit · 329-352 fwd*); money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*) |
| Mon 19:00 | AAMU@MSST | spread | home **SPLIT** | +0 | 4-2 | -25.5 (-118) | -25.5 | -26 ($1,000) | 41% / 43% | 1585 | money_delta->home (125-128 fit · 91-93 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->home (329-318 fit · 322-335 fwd*); money_moving->home (326-321 fit · 322-335 fwd*); pin_value->home (163-150 fit · 191-166 fwd*); pin_move->away (195-216 fit · 228-212 fwd*) |
| Mon 19:00 | NJIT@HALL | total | over **SPLIT** | +0 | 2-2 | 136.5 (-110) | 135.5 | 136.5 ($500) | 89% / 85% | 2478 | follow_move->over (301-305 fit · 340-342 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->under (328-345 fit · 375-369 fwd*); money_moving->under (323-353 fit · 380-371 fwd*) |
| Mon 19:00 | NJIT@HALL | moneyline | home **SPLIT** | +0 | 4-2 | -8000 (-8000) | -10000 |  | 91% / 100% | 2478 | follow_move->away (321-205 fit · 329-352 fwd*); rlm_quiet->away (54-110 fit · 102-227 fwd*); money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->home (206-331 fit · 276-402 fwd*); money_moving->home (214-321 fit · 284-392 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Mon 19:00 | ETAM@LAM | total | under **SPLIT** | +0 | 3-3 | 151.5 (-110) | 153.5 | 151.5 ($500) | 19% / 17% | 2130 | follow_move->under (301-305 fit · 340-342 fwd*); rlm_quiet->under (88-108 fit · 157-165 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->over (328-345 fit · 375-369 fwd*); money_moving->over (323-353 fit · 380-371 fwd*); pin_move->under (202-195 fit · 228-234 fwd*) |
| Mon 19:00 | MHU@COPP | spread | away **SPLIT** | +0 | 4-2 | -1.5 (-110) | -4.5 | -2 ($1,000) | 50% / 75% | 3281 | follow_move->home (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*); pin_value->away (163-150 fit · 191-166 fwd*); pin_move->home (195-216 fit · 228-212 fwd*) |
| Mon 19:30 | AMCC@LSUNO | total | over **SPLIT** | +0 | 3-2 | 146.5 (-115) | 148.5 |  | 93% / 95% | 1686 | follow_move->under (301-305 fit · 340-342 fwd*); rlm_quiet->under (88-108 fit · 157-165 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->over (328-345 fit · 375-369 fwd*); money_moving->over (323-353 fit · 380-371 fwd*) |
| Mon 19:30 | IW@MCNS | moneyline | away **SPLIT** | +0 | 3-3 | 1160 (+1160) | 1300 |  | 3% / 2% | 1388 | follow_move->away (321-205 fit · 329-352 fwd*); rlm_quiet->away (54-110 fit · 102-227 fwd*); money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->home (206-331 fit · 276-402 fwd*); money_moving->home (214-321 fit · 284-392 fwd*); consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Mon 20:00 | WM@MISS | moneyline | away **SPLIT** | +0 | 6-2 | 2000 (+2000) | 2100 |  | 4% / 13% | 3104 | money_delta->away (50-169 fit · 84-178 fwd*); follow_move->away (321-205 fit · 329-352 fwd*); rlm_ratio->away (39-80 fit · 69-162 fwd*); rlm_quiet->away (54-110 fit · 102-227 fwd*); money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 20:00 | NEB@PSU | moneyline | home **SPLIT** | +0 | 3-2 | 275 (+275) | 270 |  | 4% / 11% | 90 | follow_move->away (321-205 fit · 329-352 fwd*); money_level->away (423-160 fit · 493-243 fwd*); sharp_gap->home (206-331 fit · 276-402 fwd*); money_moving->home (214-321 fit · 284-392 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Mon 20:00 | WM@MISS | spread | home **SPLIT** | -0.9 | 3-2 | -21.5 (-110) | -24.5 |  | 63% / 75% | 3104 | follow_move->away (250-266 fit · 280-267 fwd*); rlm_quiet->away (47-47 fit · 66-60 fwd*); money_level->home (320-335 fit · 339-324 fwd*); sharp_gap->home (329-318 fit · 322-335 fwd*); money_moving->home (326-321 fit · 322-335 fwd*) |
| Mon 21:00 | ALST@OKLA | total | under **SPLIT** | -1.4 | 4-3 | 139.5 (-105) | 139.5 | 140 ($500) | 11% / 17% | 1913 | money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->under (328-345 fit · 375-369 fwd*); money_moving->under (323-353 fit · 380-371 fwd*); consensus_gap->over (107-102 fit · 93-74 fwd*); pin_value->over (181-161 fit · 215-188 fwd*); pin_move->under (202-195 fit · 228-234 fwd*); pin_rlm->under (77-66 fit · 81-67 fwd*) |
| Mon 19:00 | IND@IOWA | total | over | +0 | 3-1 | 139.5 (-114) | 139.5 | 139.5 ($1,500) **retraced +2** | 90% / 97% | 11187 | money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->over (328-345 fit · 375-369 fwd*); money_moving->over (323-353 fit · 380-371 fwd*); pin_move->under (202-195 fit · 228-234 fwd*) |
| Mon 19:00 | NCCU@VCU | spread | away | +0 | 4-0 | 30.5 (-115) | 32.5 |  | 65% / 69% | 1756 | follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*) |
| Mon 19:00 | AAMU@MSST | moneyline | home | +0 | 4-1 | -20000 (-20000) | -10000 |  | 91% / 100% | 1585 | follow_move->home (321-205 fit · 329-352 fwd*); money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->home (206-331 fit · 276-402 fwd*); money_moving->home (214-321 fit · 284-392 fwd*); consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Mon 19:00 | HCU@SELA | spread | away | +0 | 4-0 | -1.5 (-104) | 1.5 |  | 57% / 72% | 2534 | follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*) |
| Mon 19:00 | HCU@SELA | total | over | +0 | 3-0 | 139.5 (-115) | 139.5 |  | 83% / 85% | 2534 | money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->over (328-345 fit · 375-369 fwd*); money_moving->over (323-353 fit · 380-371 fwd*) |
| Mon 19:00 | HCU@SELA | moneyline | home | +0 | 4-1 | -106 (-106) | -110 |  | 25% / 87% | 2534 | money_delta->home (50-169 fit · 84-178 fwd*); follow_move->away (321-205 fit · 329-352 fwd*); money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->home (206-331 fit · 276-402 fwd*); money_moving->home (214-321 fit · 284-392 fwd*) |
| Mon 19:00 | PENN@LAF | spread | away | +0 | 4-0 | -4.5 (-118) | -2.5 | -4.5 ($1,000) **retraced +1** | 50% / 66% | 3029 | follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*) |
| Mon 19:00 | PENN@LAF | total | over | +0 | 5-0 | 151.5 (-115) | 150.5 | 151.5 ($500) | 83% / 87% | 3029 | follow_move->over (301-305 fit · 340-342 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->over (328-345 fit · 375-369 fwd*); money_moving->over (323-353 fit · 380-371 fwd*); pin_move->over (202-195 fit · 228-234 fwd*) |
| Mon 19:00 | ETAM@LAM | spread | away | +0 | 3-0 | 10.5 (-105) | 12.5 | 10.5 ($1,000) | 58% / 58% | 2130 | follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); pin_move->away (195-216 fit · 228-212 fwd*) |
| Mon 19:30 | FGCU@LMU | spread | away | +0 | 6-1 | 7.5 (-110) | 9.5 | 7 ($1,000) | 58% / 78% | 2458 | money_delta->home (125-128 fit · 91-93 fwd*); follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*); pin_value->away (163-150 fit · 191-166 fwd*); pin_move->away (195-216 fit · 228-212 fwd*) |
| Mon 19:30 | AMCC@LSUNO | spread | away | +0 | 4-1 | -4.5 (-102) | -2.5 |  | 59% / 72% | 1686 | follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*); consensus_gap->home (86-75 fit · 69-62 fwd*) |
| Mon 19:30 | AMCC@LSUNO | moneyline | away | +0 | 5-0 | -176 (-176) | -140 |  | 86% / 87% | 1686 | follow_move->away (321-205 fit · 329-352 fwd*); money_level->away (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*); consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Mon 19:30 | IW@MCNS | spread | home | +0 | 4-1 | -17.5 (-105) | -19.5 | -17.5 ($1,000) | 49% / 53% | 1388 | money_delta->home (125-128 fit · 91-93 fwd*); follow_move->away (250-266 fit · 280-267 fwd*); money_level->home (320-335 fit · 339-324 fwd*); sharp_gap->home (329-318 fit · 322-335 fwd*); money_moving->home (326-321 fit · 322-335 fwd*) |
| Mon 19:30 | IW@MCNS | total | over | +0 | 5-0 | 143.5 (-110) | 141.5 | 143.5 ($500) **retraced +2** | 87% / 94% | 1388 | follow_move->over (301-305 fit · 340-342 fwd*); money_level->over (358-329 fit · 382-401 fwd*); sharp_gap->over (328-345 fit · 375-369 fwd*); money_moving->over (323-353 fit · 380-371 fwd*); pin_move->over (202-195 fit · 228-234 fwd*) |
| Mon 21:00 | ALST@OKLA | spread | away | +0 | 5-1 | 24.5 (-102) | 25.5 | 25 ($1,000) **retraced +1** | 58% / 60% | 1913 | follow_move->away (250-266 fit · 280-267 fwd*); money_level->away (320-335 fit · 339-324 fwd*); sharp_gap->away (329-318 fit · 322-335 fwd*); money_moving->away (326-321 fit · 322-335 fwd*); pin_value->home (163-150 fit · 191-166 fwd*); pin_move->away (195-216 fit · 228-212 fwd*) |
| Mon 21:00 | ALST@OKLA | moneyline | home | +0 | 3-1 | -20000 (-20000) | -20000 |  | 97% / 100% | 1913 | money_level->home (423-160 fit · 493-243 fwd*); sharp_gap->home (206-331 fit · 276-402 fwd*); money_moving->home (214-321 fit · 284-392 fwd*); consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Tue 18:30 | HOU@ALA | spread | home | +0 | 1-0 | 10.5 (-102) | 11.5 |  | 0% / 0% | 227 | follow_move->home (250-266 fit · 280-267 fwd*) |
| Tue 18:30 | HOU@ALA | moneyline | home | +0 | 2-0 | 470 (+470) | 570 |  | 0% / 0% | 227 | follow_move->home (321-205 fit · 329-352 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 18:30 | DEN@UMKC | spread | home | +0 | 1-0 | -1.5 (-115) | -1.5 |  | 0% / 0% | 55 | consensus_gap->home (86-75 fit · 69-62 fwd*) |
| Tue 18:30 | DEN@UMKC | moneyline | home | +0 | 1-0 | -128 (-128) | -128 |  | 0% / 0% | 55 | consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 19:00 | BEL@UAB | spread | away | +0 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 55 | follow_move->away (250-266 fit · 280-267 fwd*) |
| Tue 19:00 | BEL@UAB | moneyline | home | +0 | 1-0 | -215 (-215) | -215 |  | 0% / 0% | 55 | consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 19:00 | HOF@CLMB | spread | away | +0 | 1-0 | 6.5 (-102) | 7.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 280-267 fwd*) |
| Tue 19:00 | HOF@CLMB | moneyline | away | +0 | 1-0 | 235 (+235) | 250 |  | 0% / 0% | 50 | follow_move->away (321-205 fit · 329-352 fwd*) |
| Tue 19:00 | EVAN@BALL | moneyline | home | +0 | 1-0 | -142 (-142) | -132 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 329-352 fwd*) |
| Tue 19:00 | FAIR@PROV | moneyline | home | +0 | 1-0 | -8000 (-8000) | -8000 |  | 0% / 0% | 40 | consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 19:00 | ILL@MINN | spread | away | +0 | 1-0 | -11.5 (-110) | -10.5 |  | 0% / 0% | 287 | follow_move->away (250-266 fit · 280-267 fwd*) |
| Tue 19:00 | ILL@MINN | moneyline | away | +0 | 4-1 | -720 (-720) | -670 |  | 99% / 100% | 318 | follow_move->away (321-205 fit · 329-352 fwd*); money_level->away (423-160 fit · 493-243 fwd*); sharp_gap->away (206-331 fit · 276-402 fwd*); money_moving->away (214-321 fit · 284-392 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 19:30 | NEOM@TTU | spread | away | +0 | 1-0 | 32.5 (-104) | 33.5 |  | 0% / 0% | 70 | follow_move->away (250-266 fit · 280-267 fwd*) |
| Tue 20:00 | GB@BRAD | total | under | +0 | 1-0 | 132.5 (-110) | 134.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 340-342 fwd*) |
| Tue 20:00 | GB@BRAD | moneyline | home | +0 | 1-0 | -115 (-115) | -113 |  | 0% / 0% | 45 | follow_move->home (321-205 fit · 329-352 fwd*) |
| Tue 20:00 | UTSA@SMU | spread | home | +0 | 1-0 | -19.5 (-110) | -19.5 |  | 0% / 0% |  | consensus_gap->home (86-75 fit · 69-62 fwd*) |
| Tue 20:00 | UTSA@SMU | moneyline | away | +0 | 1-0 | 1400 (+1400) | 1400 |  | 0% / 0% |  | consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Tue 20:00 | NEB@PSU | spread | home | +0 | 1-0 | 8.5 (-120) | 8.5 |  | 0% / 0% | 90 | consensus_gap->home (86-75 fit · 69-62 fwd*) |
| Tue 20:00 | NEB@PSU | total | over | +0 | 1-0 | 152.5 (-110) | 150.5 |  | 0% / 0% | 90 | follow_move->over (301-305 fit · 340-342 fwd*) |
| Tue 21:00 | SDAK@MONT | spread | away | +0 | 1-0 | 4.5 (-114) | 5.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 280-267 fwd*) |
| Tue 21:00 | SDAK@MONT | total | over | +0 | 1-0 | 145.5 (-115) | 144.5 |  | 0% / 0% | 50 | follow_move->over (301-305 fit · 340-342 fwd*) |
| Tue 21:00 | SDAK@MONT | moneyline | away | +0 | 1-1 | 150 (+150) | 164 |  | 0% / 0% | 50 | follow_move->away (321-205 fit · 329-352 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 21:00 | IUIN@KSU | moneyline | home | +0 | 1-1 | -1700 (-1700) | -1450 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 329-352 fwd*); consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Tue 21:00 | UGA@DUKE | spread | home | +0 | 1-0 | -12.5 (-105) | -11.5 |  | 0% / 0% | 116 | follow_move->home (250-266 fit · 280-267 fwd*) |
| Tue 21:00 | NDSU@IDHO | moneyline | away | +0 | 1-1 | -108 (-108) | -104 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 329-352 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 21:00 | PUR@WIS | spread | home | +0 | 1-0 | -2.5 (-110) | -1.5 |  | 0% / 0% | 75 | follow_move->home (250-266 fit · 280-267 fwd*) |
| Tue 21:00 | PUR@WIS | moneyline | home | +0 | 2-0 | -140 (-140) | -134 |  | 0% / 0% | 75 | follow_move->home (321-205 fit · 329-352 fwd*); consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 21:00 | OAK@ARK | spread | away | +0 | 1-0 | 25.5 (-110) | 26.5 |  | 0% / 0% | 60 | follow_move->away (250-266 fit · 280-267 fwd*) |
| Tue 21:00 | OAK@ARK | moneyline | away | +0 | 1-0 | 2400 (+2400) | 2400 |  | 0% / 0% | 60 | consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Tue 21:30 | USC@USD | total | over | +0 | 1-0 | 148.5 (-110) | 147.5 |  | 0% / 0% | 85 | follow_move->over (301-305 fit · 340-342 fwd*) |
| Tue 21:30 | USC@USD | moneyline | away | +0 | 1-0 | -580 (-580) | -550 |  | 0% / 0% | 85 | follow_move->away (321-205 fit · 329-352 fwd*) |
| Tue 22:00 | LBSU@SJSU | spread | home | +0 | 1-0 | -8.5 (-120) | -8.5 |  | 0% / 0% | 40 | consensus_gap->home (86-75 fit · 69-62 fwd*) |
| Tue 22:00 | LBSU@SJSU | moneyline | home | +0 | 1-0 | -430 (-430) | -430 |  | 0% / 0% | 40 | consensus_gap->home (141-279 fit · 205-155 fwd*) |
| Tue 22:00 | MER@ASU | spread | home | +0 | 1-0 | -19.5 (-120) | -19.5 |  | 0% / 0% |  | consensus_gap->home (86-75 fit · 69-62 fwd*) |
| Tue 22:00 | MER@ASU | total | over | +0 | 1-0 | 149.5 (-110) | 148.5 |  | 0% / 0% |  | follow_move->over (301-305 fit · 340-342 fwd*) |
| Tue 22:00 | MER@ASU | moneyline | home | +0 | 1-0 | -4000 (-4000) | -3500 |  | 0% / 0% |  | follow_move->home (321-205 fit · 329-352 fwd*) |
| Tue 22:00 | SUU@WASH | total | under | +0 | 1-0 | 150.5 (-110) | 151.5 |  | 0% / 0% | 50 | follow_move->under (301-305 fit · 340-342 fwd*) |
| Tue 22:00 | SUU@WASH | moneyline | away | +0 | 1-0 | 1400 (+1400) | 1400 |  | 0% / 0% | 50 | consensus_gap->away (141-279 fit · 205-155 fwd*) |
| Tue 18:30 | DEN@UMKC | total | over | -4.6 | 1-1 | 142.5 (-110) | 141.5 |  | 0% / 0% | 55 | follow_move->over (301-305 fit · 340-342 fwd*); consensus_gap->under (107-102 fit · 93-74 fwd*) |
| Tue 19:30 | NEOM@TTU | total | under | -4.6 | 1-1 | 141.5 (-105) | 143.5 |  | 0% / 0% | 60 | follow_move->under (301-305 fit · 340-342 fwd*); consensus_gap->over (107-102 fit · 93-74 fwd*) |
| Tue 21:00 | UGA@DUKE | total | over | -4.6 | 1-1 | 155.5 (-106) | 154.5 |  | 0% / 0% | 116 | follow_move->over (301-305 fit · 340-342 fwd*); consensus_gap->under (107-102 fit · 93-74 fwd*) |

