# CBB board

Generated 2027-01-01 17:46 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | DRKE@MURR | spread | away | Pinnacle | 16.5 -> 16 | — | 16.5 | 38% | 1.63 | 141-167 fit · 288-366 fwd |
| PINNACLE moved vs public | MRMK@MAN | total | under | Pinnacle | 134.5 -> 133.5 | **+0.5** | 133.5 | 16% | 1.62 | 141-167 fit · 288-366 fwd |
| FanDuel moved vs public | CAN@MRST | total | under | FanDuel | 133.5 -> 130.5 | **+1** | 130.5 | 11% | 2.82 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | MRMK@MAN | total | under | FanDuel | 135.5 -> 133.5 | **+0.5** | 133.5 | 16% | 1.62 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | MSU@NEB | total | under | FanDuel | 150.5 -> 149.5 |  | 149.5 | 2% | 8.0 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | SPC@QUIN | total | under | FanDuel | 133.5 -> 130.5 | **+2** | 130.5 | 14% | 1.43 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | UIC@BEL | total | under | FanDuel | 136.5 -> 134.5 |  | 134.5 | 5% | 2.4 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | UNCA@SCUS | total | under | FanDuel | 145.5 -> 143.5 |  | 143.5 | 13% | 1.77 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | UNCA@SCUS | moneyline | away | FanDuel | -102 -> -108 |  | -108 | 40% | 2.02 | 203-228 fit · 403-528 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 14:00 | MRMK@MAN | total | under | +12.9 | 8-1 | 133.5 (-110) | 135.5 | 133.5 ($1,500) | 16% / 26% | 1792 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_move->under (202-195 fit · 451-407 fwd*); pin_rlm->under (77-66 fit · 145-109 fwd*) |
| Fri 16:00 | DRKE@MURR | spread | away | +11 | 7-1 | 16.5 (-105) | 15.5 | 16 ($3,000) | 38% / 62% | 1317 | follow_move->home (250-266 fit · 522-500 fwd*); money_level->away (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*); consensus_gap->away (86-75 fit · 119-108 fwd*); pin_value->away (163-150 fit · 343-302 fwd*); pin_move->away (195-216 fit · 421-401 fwd*); pin_rlm->away (25-24 fit · 62-42 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 17:00 | CHSO@LONG | total | over **SPLIT** | +6.2 | 4-2 | 161.5 (-115) | 165.5 | 162 ($500) | 80% / 80% | 1040 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*); pin_value->over (181-161 fit · 405-340 fwd*) |
| Fri 14:00 | SPC@QUIN | moneyline | away **SPLIT** | +5.6 | 3-3 | 134 (+134) | 142 | 140 ($3,000) | 12% / 6% | 1751 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); pin_move->away (104-106 fit · 272-283 fwd*) |
| Fri 15:00 | IONA@SIE | moneyline | away **SPLIT** | +5.6 | 3-3 | 270 (+270) | 275 | 271 ($3,000) | 5% / 3% | 1822 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); pin_move->away (104-106 fit · 272-283 fwd*) |
| Fri 17:00 | CHSO@LONG | moneyline | home **SPLIT** | +5.6 | 4-2 | -178 (-178) | -220 | -175 ($1,000) **retraced +1** | 94% / 100% | 1040 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); pin_move->home (104-106 fit · 272-283 fwd*) |
| Fri 14:00 | UNCA@SCUS | total | under **SPLIT** | +3.3 | 4-2 | 143.5 (-105) | 145.5 |  | 13% / 23% | 1186 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*) |
| Fri 14:00 | WEBB@WIN | total | under **SPLIT** | +3.3 | 5-2 | 154.5 (-110) | 156.5 | 154 ($500) | 21% / 18% | 1353 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_value->under (181-161 fit · 405-340 fwd*); pin_move->under (202-195 fit · 451-407 fwd*) |
| Fri 19:00 | FAIR@RID | total | over **SPLIT** | +2.7 | 4-3 | 137.5 (-115) | 140.5 | 138.5 ($750) | 74% / 87% | 1009 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->under (202-195 fit · 451-407 fwd*) |
| Fri 14:00 | CAN@MRST | total | under **SPLIT** | +0.6 | 6-3 | 130.5 (-105) | 133.5 | 131 ($1,500) **retraced +1** | 11% / 31% | 1782 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 14:00 | SPC@QUIN | total | under **SPLIT** | +0.6 | 6-3 | 130.5 (-110) | 133.5 | 131.5 ($1,500) **retraced +2** | 14% / 20% | 1751 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 17:00 | UIC@BEL | total | under **SPLIT** | +0.1 | 5-2 | 134.5 (-105) | 136.5 |  | 5% / 12% | 1348 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*) |
| Fri 14:00 | MRMK@MAN | moneyline | away | +5.6 | 5-1 | -172 (-172) | -160 | -178 ($3,000) **retraced +1.2** | 82% / 89% | 1792 | money_delta->home (50-169 fit · 143-312 fwd*); follow_move->away (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); pin_move->away (104-106 fit · 272-283 fwd*) |
| Fri 16:00 | DRKE@MURR | total | over | +3.3 | 6-0 | 155.5 (-110) | 151.5 | 156 ($1,500) | 81% / 89% | 1317 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Sat 15:45 | MSU@NEB | total | under | +3.3 | 5-1 | 149.5 (-110) | 150.5 |  | 2% / 16% | 95 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |
| Fri 15:00 | IONA@SIE | total | over | +0.3 | 5-0 | 164.5 (-115) | 162.5 | 164.5 ($1,500) **retraced +1.5** | 60% / 80% | 1484 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 16:00 | DRKE@MURR | moneyline | home **SPLIT** | +0 | 4-2 | -2500 (-2500) | -2000 | -1740 ($3,000) | 95% / 99% | 1317 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*); pin_value->away (18-55 fit · 29-72 fwd*) |
| Fri 16:00 | PRE@RAD | spread | away **SPLIT** | +0 | 3-3 | 1.5 (-102) | 1.5 | 2 ($1,000) | 41% / 47% | 923 | money_delta->away (125-128 fit · 220-218 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*); pin_value->home (163-150 fit · 343-302 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Fri 17:00 | CHSO@LONG | spread | home **SPLIT** | +0 | 5-2 | -3.5 (-120) | -5.5 | -4 ($1,000) | 56% / 78% | 1040 | follow_move->away (250-266 fit · 522-500 fwd*); rlm_quiet->away (47-47 fit · 134-130 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*); pin_value->home (163-150 fit · 343-302 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Fri 19:00 | FAIR@RID | spread | away **SPLIT** | +0 | 3-2 | -9.5 (-102) | -9.5 | -9 ($1,500) | 52% / 62% | 838 | money_level->away (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*); pin_value->home (163-150 fit · 343-302 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Fri 14:00 | NIAG@SHU | total | over **SPLIT** | -2.7 | 3-3 | 155.5 (-115) | 153.5 | 155 ($750) **retraced +1** | 82% / 81% | 2342 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_value->under (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 14:00 | NIAG@SHU | moneyline | away **SPLIT** | -5.6 | 3-3 | 202 (+202) | 150 | 196 ($1,500) **retraced +1.9** | 11% / 30% | 2342 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); pin_move->home (104-106 fit · 272-283 fwd*) |
| Fri 14:00 | CAN@MRST | moneyline | away **SPLIT** | -5.6 | 4-3 | 720 (+720) | 460 | 628 ($3,000) | 5% / 11% | 1782 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); pin_value->away (18-55 fit · 29-72 fwd*); pin_move->home (104-106 fit · 272-283 fwd*) |
| Fri 14:00 | MRMK@MAN | spread | away | +0 | 4-1 | -3.5 (-115) | -3.5 | -4 ($3,000) | 40% / 43% | 1792 | money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*); pin_value->away (163-150 fit · 343-302 fwd*); pin_move->away (195-216 fit · 421-401 fwd*) |
| Fri 14:00 | NIAG@SHU | spread | home | +0 | 6-0 | -5.5 (-114) | -3.5 | -6 ($1,500) | 46% / 68% | 2342 | follow_move->home (250-266 fit · 522-500 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*); pin_value->home (163-150 fit · 343-302 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Fri 14:00 | CAN@MRST | spread | home | +0 | 6-1 | -12.5 (-120) | -10.5 | -13.5 ($3,000) | 53% / 65% | 1782 | money_delta->away (125-128 fit · 220-218 fwd*); follow_move->home (250-266 fit · 522-500 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*); pin_value->home (163-150 fit · 343-302 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Fri 14:00 | SPC@QUIN | spread | away | +0 | 5-1 | 3.5 (-110) | 4.5 | 3.5 ($3,000) | 43% / 44% | 1751 | money_delta->away (125-128 fit · 220-218 fwd*); follow_move->away (250-266 fit · 522-500 fwd*); rlm_quiet->away (47-47 fit · 134-130 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*) |
| Fri 14:00 | UNCA@SCUS | spread | home | +0 | 3-0 | -1.5 (-102) | -1.5 |  | 48% / 55% | 1186 | money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*) |
| Fri 14:00 | UNCA@SCUS | moneyline | away | +0 | 6-0 | -108 (-108) | -102 |  | 40% / 81% | 1186 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->away (321-205 fit · 612-613 fwd*); rlm_ratio->away (39-80 fit · 106-268 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*) |
| Fri 14:00 | WEBB@WIN | spread | home | +0 | 3-1 | -5.5 (-110) | -5.5 | -5.5 ($1,000) | 69% / 83% | 1353 | money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*); pin_move->away (195-216 fit · 421-401 fwd*) |
| Fri 14:00 | WEBB@WIN | moneyline | home | +0 | 4-0 | -230 (-230) | -220 | -256 ($1,000) **retraced +1.1** | 93% / 99% | 984 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Fri 15:00 | IONA@SIE | spread | home | +0 | 4-0 | -7.5 (-118) | -7.5 | -8 ($3,000) | 52% / 55% | 1822 | money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*); pin_value->home (163-150 fit · 343-302 fwd*) |
| Fri 16:00 | PRE@RAD | moneyline | home | +0 | 4-0 | -128 (-128) | -120 | -121 ($1,000) **retraced +2.1** | 81% / 84% | 827 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Fri 17:00 | UIC@BEL | spread | away | +0 | 4-0 | -1.5 (-108) | -1.5 |  | 42% / 52% | 1348 | money_delta->away (125-128 fit · 220-218 fwd*); money_level->away (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*) |
| Fri 17:00 | UIC@BEL | moneyline | away | +0 | 5-0 | -118 (-118) | -111 |  | 47% / 60% | 1348 | follow_move->away (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 19:00 | FAIR@RID | moneyline | home | +0 | 2-1 | 320 (+320) | 340 | 389 ($1,500) | 3% / 3% | 1009 | follow_move->home (321-205 fit · 612-613 fwd*); rlm_quiet->home (54-110 fit · 166-414 fwd*); money_level->away (423-160 fit · 926-394 fwd*) |
| Sat 12:00 | TTU@CIN | spread | away | +0 | 1-0 | 1.5 (-110) | 2.5 |  | 0% / 0% | 106 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 12:00 | TTU@CIN | total | over | +0 | 1-0 | 138.5 (-114) | 137.5 |  | 0% / 0% | 106 | follow_move->over (301-305 fit · 646-594 fwd*) |
| Sat 12:00 | TTU@CIN | moneyline | away | +0 | 1-0 | -100 (-100) | 106 |  | 0% / 0% | 106 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Sat 12:00 | ARIZ@ISU | spread | home | +0 | 1-0 | -2.5 (-105) | -1.5 |  | 0% / 0% | 141 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 12:00 | ARIZ@ISU | total | over | +0 | 4-0 | 150.5 (-115) | 149.5 |  | 96% / 98% | 141 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*) |
| Sat 12:00 | ARIZ@ISU | moneyline | home | +0 | 1-0 | -134 (-134) | -118 |  | 0% / 0% | 141 | follow_move->home (321-205 fit · 612-613 fwd*) |
| Sat 13:00 | UGA@MISS | spread | away | +0 | 1-0 | 8.5 (-102) | 9.5 |  | 0% / 0% | 111 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 13:00 | UGA@MISS | total | over | +0 | 1-0 | 148.5 (-114) | 147.5 |  | 0% / 0% | 70 | follow_move->over (301-305 fit · 646-594 fwd*) |
| Sat 13:00 | UGA@MISS | moneyline | away | +0 | 1-1 | 320 (+320) | 360 |  | 0% / 0% | 111 | follow_move->away (321-205 fit · 612-613 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 13:30 | WVU@KU | spread | away | +0 | 1-1 | 7.5 (-118) | 8.5 |  | 0% / 0% | 85 | follow_move->away (250-266 fit · 522-500 fwd*); consensus_gap->home (86-75 fit · 119-108 fwd*) |
| Sat 13:30 | WVU@KU | moneyline | away | +0 | 1-1 | 240 (+240) | 267 |  | 0% / 0% | 85 | follow_move->away (321-205 fit · 612-613 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 14:00 | USC@IND | moneyline | home | +0 | 1-0 | -295 (-295) | -274 |  | 0% / 0% | 75 | follow_move->home (321-205 fit · 612-613 fwd*) |
| Sat 15:30 | SCAR@LSU | moneyline | away | +0 | 1-1 | 610 (+610) | 600 |  | 0% / 0% | 65 | follow_move->away (321-205 fit · 612-613 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 15:45 | MSU@NEB | spread | home | +0 | 1-0 | -3.5 (-110) | -2.5 |  | 0% / 0% | 111 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 15:45 | MSU@NEB | moneyline | home | +0 | 1-0 | -160 (-160) | -140 |  | 0% / 0% | 111 | follow_move->home (321-205 fit · 612-613 fwd*) |
| Sat 16:00 | UK@OKLA | total | over | +0 | 1-0 | 142.5 (-110) | 141.5 |  | 0% / 0% | 50 | follow_move->over (301-305 fit · 646-594 fwd*) |
| Sat 16:00 | UK@OKLA | moneyline | away | +0 | 1-0 | -118 (-118) | -115 |  | 0% / 0% | 50 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Sat 16:00 | UTAH@UCF | spread | away | +0 | 1-0 | 12.5 (-105) | 13.5 |  | 0% / 0% | 55 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 16:00 | UTAH@UCF | moneyline | home | +0 | 1-0 | -1000 (-1000) | -1000 |  | 0% / 0% | 55 | consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 16:00 | MIZZ@ARK | spread | home | +0 | 1-0 | -7.5 (-104) | -6.5 |  | 0% / 0% | 45 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 18:00 | FLA@TEX | spread | away | +0 | 1-0 | 1.5 (-102) | 3.5 |  | 0% / 0% | 166 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 18:00 | FLA@TEX | moneyline | away | +0 | 1-0 | 110 (+110) | 128 |  | 0% / 0% | 166 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Sat 18:00 | ALA@MSST | total | over | +0 | 1-0 | 165.5 (-110) | 164.5 |  | 0% / 0% | 141 | follow_move->over (301-305 fit · 646-594 fwd*) |
| Sat 18:00 | ALA@MSST | moneyline | home | +0 | 1-0 | 102 (+102) | 104 |  | 0% / 0% | 141 | follow_move->home (321-205 fit · 612-613 fwd*) |
| Sat 20:00 | VAN@TENN | spread | away | +0 | 1-0 | -3.5 (-110) | -1.5 |  | 0% / 0% | 95 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 20:00 | VAN@TENN | total | over | +0 | 3-0 | 145.5 (-110) | 145.5 |  | 97% / 98% | 116 | money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*) |
| Sat 20:00 | VAN@TENN | moneyline | away | +0 | 1-0 | -160 (-160) | -124 |  | 0% / 0% | 116 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Sat 20:00 | TCU@HOU | spread | home | +0 | 1-0 | -13.5 (-104) | -13 |  | 0% / 0% | 65 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 20:00 | TCU@HOU | total | under | +0 | 1-0 | 143.5 (-108) | 144 |  | 0% / 0% | 65 | follow_move->under (301-305 fit · 646-594 fwd*) |
| Sat 20:00 | TCU@HOU | moneyline | home | +0 | 1-0 | -1000 (-1000) | -1000 |  | 0% / 0% | 65 | consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 20:30 | AUB@TXAM | spread | away | +0 | 1-0 | 3.5 (-104) | 4.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 20:30 | AUB@TXAM | moneyline | away | +0 | 1-0 | 146 (+146) | 158 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Sat 22:00 | LMU@SEA | total | over | +0 | 1-0 | 143.5 (-110) | 142.5 |  | 0% / 0% | 40 | follow_move->over (301-305 fit · 646-594 fwd*) |
| Sat 22:00 | LMU@SEA | moneyline | away | +0 | 1-0 | 570 (+570) | 590 |  | 0% / 0% | 40 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Fri 16:00 | PRE@RAD | total | over | -3 | 3-1 | 139.5 (-110) | 139.5 | 139 ($500) | 91% / 94% | 827 | money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); pin_value->under (181-161 fit · 405-340 fwd*) |
| Sat 13:30 | WVU@KU | total | over | -3.2 | 1-1 | 148.5 (-114) | 146.5 |  | 0% / 0% | 85 | follow_move->over (301-305 fit · 646-594 fwd*); consensus_gap->under (107-102 fit · 175-145 fwd*) |
| Sat 15:30 | SCAR@LSU | total | over | -3.2 | 1-1 | 150.5 (-114) | 149.5 |  | 0% / 0% | 65 | follow_move->over (301-305 fit · 646-594 fwd*); consensus_gap->under (107-102 fit · 175-145 fwd*) |

