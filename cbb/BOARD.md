# CBB board

Generated 2026-12-15 02:50 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | ASU@ORST | moneyline | away | Pinnacle | 102 -> -112 | **+1** | -118 | 34% | 1.47 | 141-167 fit · 185-239 fwd |
| FanDuel moved vs public | ETAM@CARK | moneyline | away | FanDuel | 760 -> 590 |  | 590 | 3% | 3.33 | 203-228 fit · 271-351 fwd |
| FanDuel moved vs public | INST@UIC | moneyline | away | FanDuel | 570 -> 530 |  | 530 | 3% | 2.0 | 203-228 fit · 271-351 fwd |
| FanDuel moved vs public | IONA@CHAR | moneyline | away | FanDuel | 810 -> 760 |  | 760 | 4% | 3.75 | 203-228 fit · 271-351 fwd |
| FanDuel moved vs public | SIE@MONM | total | over | FanDuel | 166.5 -> 167.5 |  | 167.5 | 38% | 1.84 | 203-228 fit · 271-351 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 22:00 | ASU@ORST | moneyline | away | +6.8 | 4-1 | -118 (-118) | -118 | -112 ($3,000) **retraced +1** | 34% / 50% | 10541 | sharp_gap->away (206-331 fit · 330-465 fwd*); money_moving->home (214-321 fit · 339-454 fwd*); consensus_gap->away (141-279 fit · 237-188 fwd*); pin_move->away (104-106 fit · 187-190 fwd*); pin_rlm->away (39-77 fit · 56-138 fwd*) |
| Mon 22:00 | UNCO@STAN | total | over | +4.7 | 6-0 | 144.5 (-115) | 139.5 | 144.5 ($1,500) | 48% / 70% | 2559 | money_delta->over (147-135 fit · 185-153 fwd*); follow_move->over (301-305 fit · 404-396 fwd*); money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->over (328-345 fit · 445-441 fwd*); money_moving->over (323-353 fit · 448-444 fwd*); pin_move->over (202-195 fit · 268-276 fwd*) |
| Tue 17:00 | SIE@MONM | total | over | +4 | 5-0 | 167.5 (-110) | 166.5 |  | 38% / 70% | 161 | follow_move->over (301-305 fit · 404-396 fwd*); rlm_ratio->over (122-104 fit · 154-129 fwd*); money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->over (328-345 fit · 445-441 fwd*); money_moving->over (323-353 fit · 448-444 fwd*) |
| Tue 19:00 | DSU@CONN | total | over | +2.3 | 1-0 | 138.5 (-115) | 138.5 |  | 0% / 0% | 95 | consensus_gap->over (107-102 fit · 109-92 fwd*) |
| Tue 19:30 | MVSU@MSST | total | over | +2.3 | 1-0 | 145.5 (-115) | 145.5 |  | 0% / 0% | 90 | consensus_gap->over (107-102 fit · 109-92 fwd*) |
| Tue 19:30 | IW@TTU | total | under | +2.3 | 2-0 | 139.5 (-110) | 141.5 |  | 0% / 0% | 171 | follow_move->under (301-305 fit · 404-396 fwd*); consensus_gap->under (107-102 fit · 109-92 fwd*) |
| Tue 20:00 | UCSD@UST | total | under | +2.3 | 1-0 | 156.5 (-110) | 156.5 |  | 0% / 0% | 70 | consensus_gap->under (107-102 fit · 109-92 fwd*) |
| Tue 20:00 | DRKE@EVAN | total | over | +2.3 | 1-0 | 143.5 (-115) | 143.5 |  | 0% / 0% | 287 | consensus_gap->over (107-102 fit · 109-92 fwd*) |
| Tue 21:00 | CLEM@SCAR | total | under | +2.3 | 2-0 | 135.5 (-105) | 137.5 |  | 0% / 0% | 313 | follow_move->under (301-305 fit · 404-396 fwd*); consensus_gap->under (107-102 fit · 109-92 fwd*) |
| Tue 22:00 | PEAY@SEA | total | over | +2.3 | 1-0 | 145.5 (-115) | 145.5 |  | 0% / 0% | 131 | consensus_gap->over (107-102 fit · 109-92 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 22:00 | UNCO@STAN | spread | home **SPLIT** | +0 | 3-2 | -21.5 (-110) | -22.5 | -22 ($3,000) | 51% / 51% | 2473 | money_delta->away (125-128 fit · 118-119 fwd*); follow_move->away (250-266 fit · 331-321 fwd*); money_level->home (320-335 fit · 419-389 fwd*); pin_value->home (163-150 fit · 225-200 fwd*); pin_move->home (195-216 fit · 266-255 fwd*) |
| Mon 22:00 | UNCO@STAN | moneyline | home **SPLIT** | +0 | 4-2 | -7000 (-7000) | -10000 |  | 94% / 99% | 2473 | follow_move->away (321-205 fit · 390-414 fwd*); rlm_quiet->away (54-110 fit · 112-270 fwd*); money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->home (206-331 fit · 330-465 fwd*); money_moving->home (214-321 fit · 339-454 fwd*); consensus_gap->home (141-279 fit · 237-188 fwd*) |
| Tue 17:00 | SIE@MONM | moneyline | away **SPLIT** | +0 | 3-2 | -250 (-250) | -265 |  | 92% / 98% | 161 | follow_move->home (321-205 fit · 390-414 fwd*); rlm_quiet->home (54-110 fit · 112-270 fwd*); money_level->away (423-160 fit · 591-277 fwd*); sharp_gap->away (206-331 fit · 330-465 fwd*); money_moving->away (214-321 fit · 339-454 fwd*) |
| Tue 19:00 | DREX@PITT | total | over **SPLIT** | +0 | 2-2 | 135.5 (-110) | 134.5 |  | 75% / 71% | 227 | follow_move->over (301-305 fit · 404-396 fwd*); money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->under (328-345 fit · 445-441 fwd*); money_moving->under (323-353 fit · 448-444 fwd*) |
| Tue 19:00 | UTRGV@DAY | moneyline | home **SPLIT** | +0 | 2-2 | -900 (-900) | -750 |  | 97% / 74% | 126 | follow_move->home (321-205 fit · 390-414 fwd*); money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->away (206-331 fit · 330-465 fwd*); money_moving->away (214-321 fit · 339-454 fwd*) |
| Tue 19:00 | NCCU@HP | total | over **SPLIT** | +0 | 2-2 | 145.5 (-110) | 144.5 |  | 57% / 56% | 85 | follow_move->over (301-305 fit · 404-396 fwd*); money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->under (328-345 fit · 445-441 fwd*); money_moving->under (323-353 fit · 448-444 fwd*) |
| Tue 21:00 | CLEM@SCAR | moneyline | home **SPLIT** | +0 | 3-2 | -172 (-172) | -235 |  | 86% / 93% | 323 | follow_move->away (321-205 fit · 390-414 fwd*); rlm_quiet->away (54-110 fit · 112-270 fwd*); money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->home (206-331 fit · 330-465 fwd*); money_moving->home (214-321 fit · 339-454 fwd*) |
| Tue 22:00 | PEAY@SEA | moneyline | away **SPLIT** | +0 | 3-3 | 760 (+760) | 890 |  | 1% / 0% | 131 | follow_move->away (321-205 fit · 390-414 fwd*); rlm_quiet->away (54-110 fit · 112-270 fwd*); money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->home (206-331 fit · 330-465 fwd*); money_moving->home (214-321 fit · 339-454 fwd*); consensus_gap->away (141-279 fit · 237-188 fwd*) |
| Mon 22:00 | ASU@ORST | spread | away | +0 | 5-1 | 0.5 (-120) | -1.5 | -1 ($3,000) | 51% / 63% | 10314 | follow_move->home (250-266 fit · 331-321 fwd*); money_level->away (320-335 fit · 419-389 fwd*); sharp_gap->away (329-318 fit · 402-400 fwd*); money_moving->away (326-321 fit · 404-398 fwd*); pin_value->away (163-150 fit · 225-200 fwd*); pin_move->away (195-216 fit · 266-255 fwd*) |
| Mon 22:00 | ASU@ORST | total | over | +0 | 4-1 | 156.5 (-110) | 151.5 | 157 ($1,500) | 85% / 85% | 10541 | follow_move->over (301-305 fit · 404-396 fwd*); money_level->over (358-329 fit · 452-479 fwd*); money_moving->under (323-353 fit · 448-444 fwd*); pin_value->over (181-161 fit · 252-226 fwd*); pin_move->over (202-195 fit · 268-276 fwd*) |
| Tue 17:00 | UNA@MORE | total | over | +0 | 3-0 | 150.5 (-115) | 150.5 |  | 59% / 79% | 116 | money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->over (328-345 fit · 445-441 fwd*); money_moving->over (323-353 fit · 448-444 fwd*) |
| Tue 17:00 | UNA@MORE | moneyline | home | +0 | 1-1 | -100 (-100) | 102 |  | 0% / 0% | 116 | follow_move->home (321-205 fit · 390-414 fwd*); consensus_gap->away (141-279 fit · 237-188 fwd*) |
| Tue 18:00 | STON@OSU | moneyline | home | +0 | 3-0 | -4000 (-4000) | -4000 |  | 98% / 100% | 80 | money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->home (206-331 fit · 330-465 fwd*); money_moving->home (214-321 fit · 339-454 fwd*) |
| Tue 19:00 | UNC@NCST | spread | home | +0 | 1-0 | 1.5 (-128) | 1.5 |  | 0% / 0% | 464 | consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 19:00 | UNC@NCST | moneyline | home | +0 | 2-0 | -108 (-108) | -102 |  | 0% / 0% | 464 | follow_move->home (321-205 fit · 390-414 fwd*); consensus_gap->home (141-279 fit · 237-188 fwd*) |
| Tue 19:00 | DSU@CONN | spread | home | +0 | 2-0 | -42.5 (-118) | -41.5 |  | 0% / 0% | 95 | follow_move->home (250-266 fit · 331-321 fwd*); consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 19:00 | DREX@PITT | moneyline | home | +0 | 3-0 | -4500 (-4500) | -4500 |  | 97% / 100% | 227 | money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->home (206-331 fit · 330-465 fwd*); money_moving->home (214-321 fit · 339-454 fwd*) |
| Tue 19:00 | CAMP@DUKE | spread | away | +0 | 1-0 | 33.5 (-104) | 36.5 |  | 0% / 0% | 106 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 19:00 | UNCG@HALL | total | over | +0 | 4-0 | 136.5 (-110) | 134.5 |  | 73% / 88% | 90 | follow_move->over (301-305 fit · 404-396 fwd*); money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->over (328-345 fit · 445-441 fwd*); money_moving->over (323-353 fit · 448-444 fwd*) |
| Tue 19:00 | YSU@MISS | total | over | +0 | 3-0 | 146.5 (-110) | 146.5 |  | 54% / 60% | 100 | money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->over (328-345 fit · 445-441 fwd*); money_moving->over (323-353 fit · 448-444 fwd*) |
| Tue 19:00 | IONA@CHAR | spread | away | +0 | 1-0 | 13.5 (-110) | 14.5 |  | 0% / 0% | 252 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 19:00 | IONA@CHAR | total | over | +0 | 1-0 | 134.5 (-110) | 133.5 |  | 0% / 0% | 252 | follow_move->over (301-305 fit · 404-396 fwd*) |
| Tue 19:00 | IONA@CHAR | moneyline | away | +0 | 6-1 | 760 (+760) | 810 |  | 4% / 15% | 252 | money_delta->away (50-169 fit · 95-207 fwd*); follow_move->away (321-205 fit · 390-414 fwd*); rlm_ratio->away (39-80 fit · 73-185 fwd*); rlm_quiet->away (54-110 fit · 112-270 fwd*); money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->away (206-331 fit · 330-465 fwd*); money_moving->away (214-321 fit · 339-454 fwd*) |
| Tue 19:00 | UTRGV@DAY | spread | home | +0 | 1-0 | -12.5 (-114) | -10.5 |  | 0% / 0% | 111 | follow_move->home (250-266 fit · 331-321 fwd*) |
| Tue 19:00 | NKU@ETSU | total | under | +0 | 1-0 | 144.5 (-110) | 146.5 |  | 0% / 0% | 146 | follow_move->under (301-305 fit · 404-396 fwd*) |
| Tue 19:00 | NKU@ETSU | moneyline | away | +0 | 3-1 | 235 (+235) | 220 |  | 5% / 68% | 161 | follow_move->home (321-205 fit · 390-414 fwd*); money_level->away (423-160 fit · 591-277 fwd*); sharp_gap->away (206-331 fit · 330-465 fwd*); money_moving->away (214-321 fit · 339-454 fwd*) |
| Tue 19:00 | NCCU@HP | spread | home | +0 | 1-0 | -30.5 (-120) | -30.5 |  | 0% / 0% | 85 | consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 19:00 | CCSU@VCU | spread | home | +0 | 1-0 | -27.5 (-120) | -27.5 |  | 0% / 0% | 65 | consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 19:00 | CCSU@VCU | total | under | +0 | 2-1 | 138.5 (-105) | 138.5 |  | 31% / 46% | 65 | money_level->over (358-329 fit · 452-479 fwd*); sharp_gap->under (328-345 fit · 445-441 fwd*); money_moving->under (323-353 fit · 448-444 fwd*) |
| Tue 19:00 | INST@UIC | spread | away | +0 | 1-0 | 11.5 (-110) | 12.5 |  | 0% / 0% | 75 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 19:00 | INST@UIC | total | over | +0 | 1-0 | 139.5 (-115) | 138.5 |  | 0% / 0% | 75 | follow_move->over (301-305 fit · 404-396 fwd*) |
| Tue 19:00 | INST@UIC | moneyline | away | +0 | 5-1 | 530 (+530) | 570 |  | 3% / 6% | 75 | follow_move->away (321-205 fit · 390-414 fwd*); rlm_ratio->away (39-80 fit · 73-185 fwd*); rlm_quiet->away (54-110 fit · 112-270 fwd*); money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->away (206-331 fit · 330-465 fwd*); money_moving->away (214-321 fit · 339-454 fwd*) |
| Tue 19:00 | DEL@DUQ | spread | away | +0 | 1-1 | 7.5 (-102) | 8.5 |  | 0% / 0% | 212 | follow_move->away (250-266 fit · 331-321 fwd*); consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 19:00 | DEL@DUQ | moneyline | home | +0 | 3-0 | -350 (-350) | -350 |  | 98% / 100% | 227 | money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->home (206-331 fit · 330-465 fwd*); money_moving->home (214-321 fit · 339-454 fwd*) |
| Tue 19:30 | ETAM@CARK | spread | away | +0 | 1-0 | 12.5 (-110) | 14.5 |  | 0% / 0% | 60 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 19:30 | ETAM@CARK | total | under | +0 | 1-0 | 144.5 (-105) | 146.5 |  | 0% / 0% | 60 | follow_move->under (301-305 fit · 404-396 fwd*) |
| Tue 19:30 | ETAM@CARK | moneyline | away | +0 | 6-1 | 590 (+590) | 760 |  | 3% / 10% | 60 | money_delta->away (50-169 fit · 95-207 fwd*); follow_move->away (321-205 fit · 390-414 fwd*); rlm_ratio->away (39-80 fit · 73-185 fwd*); rlm_quiet->away (54-110 fit · 112-270 fwd*); money_level->home (423-160 fit · 591-277 fwd*); sharp_gap->away (206-331 fit · 330-465 fwd*); money_moving->away (214-321 fit · 339-454 fwd*) |
| Tue 20:00 | UCSD@UST | moneyline | home | +0 | 1-0 | -235 (-235) | -235 |  | 0% / 0% | 70 | consensus_gap->home (141-279 fit · 237-188 fwd*) |
| Tue 20:00 | FAMU@SLU | spread | home | +0 | 1-0 | -39.5 (-118) | -39.5 |  | 0% / 0% | 85 | consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 20:00 | MILW@UALR | spread | away | +0 | 1-0 | 3.5 (-102) | 4.5 |  | 0% / 0% | 111 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 20:00 | MILW@UALR | total | under | +0 | 1-0 | 150.5 (-110) | 151.5 |  | 0% / 0% | 111 | follow_move->under (301-305 fit · 404-396 fwd*) |
| Tue 20:00 | MILW@UALR | moneyline | home | +0 | 2-0 | -178 (-178) | -172 |  | 0% / 0% | 111 | follow_move->home (321-205 fit · 390-414 fwd*); consensus_gap->home (141-279 fit · 237-188 fwd*) |
| Tue 20:00 | MORG@MD | spread | away | +0 | 1-1 | 30.5 (-102) | 31.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 331-321 fwd*); consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 20:00 | MTU@AUB | total | under | +0 | 1-0 | 143.5 (-110) | 144.5 |  | 0% / 0% | 90 | follow_move->under (301-305 fit · 404-396 fwd*) |
| Tue 20:00 | MTU@AUB | moneyline | home | +0 | 1-0 | -8000 (-8000) | -8000 |  | 0% / 0% | 90 | consensus_gap->home (141-279 fit · 237-188 fwd*) |
| Tue 20:00 | MSM@CREI | spread | away | +0 | 1-0 | 32.5 (-104) | 34.5 |  | 0% / 0% | 95 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 20:00 | DRKE@EVAN | moneyline | away | +0 | 1-0 | -160 (-160) | -160 |  | 0% / 0% | 287 | consensus_gap->away (141-279 fit · 237-188 fwd*) |
| Tue 20:00 | JKST@TLSA | spread | home | +0 | 1-0 | -23.5 (-120) | -23.5 |  | 0% / 0% | 90 | consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 20:00 | JKST@TLSA | moneyline | home | +0 | 1-0 | -10000 (-10000) | -8000 |  | 0% / 0% | 90 | follow_move->home (321-205 fit · 390-414 fwd*) |
| Tue 20:30 | PAC@NMSU | spread | away | +0 | 1-0 | 1.5 (-122) | 1.5 |  | 0% / 0% | 141 | consensus_gap->away (86-75 fit · 81-74 fwd*) |
| Tue 20:30 | PAC@NMSU | total | over | +0 | 1-0 | 135.5 (-110) | 133.5 |  | 0% / 0% | 161 | follow_move->over (301-305 fit · 404-396 fwd*) |
| Tue 20:30 | PAC@NMSU | moneyline | away | +0 | 2-0 | -110 (-110) | -104 |  | 0% / 0% | 141 | follow_move->away (321-205 fit · 390-414 fwd*); consensus_gap->away (141-279 fit · 237-188 fwd*) |
| Tue 20:45 | SHSU@NEOM | spread | away | +0 | 1-0 | -4.5 (-115) | -3.5 |  | 0% / 0% | 121 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 20:45 | SHSU@NEOM | total | over | +0 | 1-0 | 150.5 (-110) | 149.5 |  | 0% / 0% | 121 | follow_move->over (301-305 fit · 404-396 fwd*) |
| Tue 20:45 | SHSU@NEOM | moneyline | away | +0 | 1-0 | -205 (-205) | -160 |  | 0% / 0% | 121 | follow_move->away (321-205 fit · 390-414 fwd*) |
| Tue 21:00 | CLEM@SCAR | spread | away | +0 | 1-0 | 3.5 (-102) | 6 |  | 0% / 0% | 313 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 21:00 | WEB@BYU | total | under | +0 | 1-0 | 170.5 (-110) | 171.5 |  | 0% / 0% | 80 | follow_move->under (301-305 fit · 404-396 fwd*) |
| Tue 21:00 | MER@UNM | spread | away | +0 | 1-0 | 21.5 (-102) | 23.5 |  | 0% / 0% | 80 | follow_move->away (250-266 fit · 331-321 fwd*) |
| Tue 21:00 | WEBB@WAKE | total | under | +0 | 1-0 | 149.5 (-105) | 150.5 |  | 0% / 0% | 70 | follow_move->under (301-305 fit · 404-396 fwd*) |
| Tue 22:00 | PEAY@SEA | spread | away | +0 | 1-1 | 13.5 (-102) | 14.5 |  | 0% / 0% | 131 | follow_move->away (250-266 fit · 331-321 fwd*); consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Tue 19:00 | UNC@NCST | total | under | -2.3 | 1-1 | 151.5 (-105) | 152.5 |  | 0% / 0% | 464 | follow_move->under (301-305 fit · 404-396 fwd*); consensus_gap->over (107-102 fit · 109-92 fwd*) |
| Tue 19:00 | UTRGV@DAY | total | over | -2.3 | 1-1 | 140.5 (-110) | 138.5 |  | 0% / 0% | 111 | follow_move->over (301-305 fit · 404-396 fwd*); consensus_gap->under (107-102 fit · 109-92 fwd*) |

