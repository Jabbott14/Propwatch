# CBB board

Generated 2027-01-01 10:30 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | FAIR@RID | total | under | Pinnacle | 140.5 -> 139.5 | — | 139.5 | 12% | 1.67 | 141-167 fit · 288-366 fwd |
| PINNACLE moved vs public | IONA@SIE | moneyline | away | Pinnacle | 305 -> 303 | — | 290 | 4% | 1.5 | 141-167 fit · 288-366 fwd |
| FanDuel moved vs public | CAN@MRST | total | under | FanDuel | 133.5 -> 130.5 | **+1** | 130.5 | 14% | 2.21 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | FAIR@RID | total | under | FanDuel | 140.5 -> 139.5 | — | 139.5 | 12% | 1.67 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | FAIR@RID | moneyline | home | FanDuel | 340 -> 330 | — | 330 | 3% | 2.33 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | SPC@QUIN | total | under | FanDuel | 133.5 -> 130.5 | **+2** | 130.5 | 15% | 1.87 | 203-228 fit · 403-528 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 19:00 | FAIR@RID | total | under | +12.9 | 8-1 | 139.5 (-105) | 140.5 | 139.5 ($500) | 12% / 20% | 252 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_move->under (202-195 fit · 451-407 fwd*); pin_rlm->under (77-66 fit · 145-109 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 14:00 | MRMK@MAN | total | over **SPLIT** | +6.2 | 5-2 | 133.5 (-110) | 135.5 | 134.5 ($500) | 86% / 88% | 449 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*); pin_value->over (181-161 fit · 405-340 fwd*) |
| Fri 14:00 | MRMK@MAN | moneyline | away **SPLIT** | +5.6 | 5-3 | -166 (-166) | -160 | -188 ($1,000) | 85% / 80% | 449 | money_delta->home (50-169 fit · 143-312 fwd*); follow_move->away (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*); pin_value->away (18-55 fit · 29-72 fwd*); pin_move->away (104-106 fit · 272-283 fwd*) |
| Fri 14:00 | CAN@MRST | moneyline | home **SPLIT** | +5.6 | 3-2 | -950 (-950) | -630 | -834 ($1,000) | 97% / 97% | 429 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*); pin_value->away (18-55 fit · 29-72 fwd*); pin_move->home (104-106 fit · 272-283 fwd*) |
| Fri 14:00 | NIAG@SHU | total | over **SPLIT** | +2.9 | 4-3 | 152.5 (-115) | 153.5 | 152.5 ($500) | 68% / 73% | 499 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*); pin_move->under (202-195 fit · 451-407 fwd*) |
| Fri 14:00 | SPC@QUIN | total | under **SPLIT** | +0.6 | 6-3 | 130.5 (-112) | 133.5 | 131.5 ($500) **retraced +2** | 15% / 28% | 469 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 16:00 | DRKE@MURR | total | over | +3 | 5-0 | 153.5 (-115) | 151.5 | 154 ($500) | 80% / 83% | 449 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*) |
| Fri 15:00 | IONA@SIE | total | under | +0.6 | 4-0 | 162.5 (-110) | 162.5 | 162.5 ($500) | 48% / 53% | 444 | money_delta->under (147-135 fit · 283-256 fwd*); money_level->under (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 14:00 | NIAG@SHU | moneyline | home **SPLIT** | +0 | 4-2 | -200 (-200) | -178 | -199 ($1,000) | 93% / 94% | 499 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 14:00 | SPC@QUIN | moneyline | home **SPLIT** | +0 | 4-2 | -160 (-160) | -172 | -168 ($1,000) | 90% / 93% | 469 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Fri 14:00 | UNCA@SCUS | moneyline | home **SPLIT** | +0 | 3-2 | -122 (-122) | -118 |  | 72% / 71% | 257 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 15:00 | IONA@SIE | moneyline | away **SPLIT** | +0 | 4-2 | 290 (+290) | 275 | 303 ($1,000) | 4% / 6% | 444 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); pin_rlm->away (39-77 fit · 81-215 fwd*) |
| Fri 16:00 | DRKE@MURR | moneyline | away **SPLIT** | +0 | 5-2 | 1100 (+1100) | 1060 | 1052 ($1,000) | 3% / 5% | 449 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*); pin_value->away (18-55 fit · 29-72 fwd*) |
| Fri 17:00 | CHSO@LONG | moneyline | home **SPLIT** | +0 | 3-2 | -162 (-162) | -220 |  | 95% / 99% | 343 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Fri 19:00 | FAIR@RID | moneyline | home **SPLIT** | +0 | 6-2 | 330 (+330) | 340 | 380 ($1,000) | 3% / 7% | 252 | money_delta->home (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); rlm_ratio->home (39-80 fit · 106-268 fwd*); rlm_quiet->home (54-110 fit · 166-414 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 14:00 | CAN@MRST | total | under **SPLIT** | -2.6 | 6-4 | 130.5 (-105) | 133.5 | 131 ($500) **retraced +1** | 14% / 31% | 429 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 14:00 | UNCA@SCUS | total | under **SPLIT** | -3.2 | 3-3 | 143.5 (-110) | 145.5 |  | 20% / 22% | 257 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*) |
| Fri 14:00 | MRMK@MAN | spread | away | +0 | 6-0 | -3.5 (-114) | -3.5 | -4 ($1,000) | 58% / 74% | 449 | money_level->away (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*); consensus_gap->away (86-75 fit · 119-108 fwd*); pin_value->away (163-150 fit · 343-302 fwd*); pin_move->away (195-216 fit · 421-401 fwd*) |
| Fri 14:00 | NIAG@SHU | spread | home | +0 | 4-0 | -4.5 (-114) | -3.5 | -4.5 ($1,000) | 51% / 70% | 499 | follow_move->home (250-266 fit · 522-500 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*) |
| Fri 14:00 | CAN@MRST | spread | home | +0 | 5-0 | -12.5 (-110) | -10.5 | -12.5 ($1,000) | 58% / 83% | 429 | follow_move->home (250-266 fit · 522-500 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Fri 14:00 | SPC@QUIN | spread | home | +0 | 3-1 | -3.5 (-110) | -4.5 | -3.5 ($1,000) | 54% / 79% | 469 | follow_move->away (250-266 fit · 522-500 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*) |
| Fri 14:00 | WEBB@WIN | total | over | +0 | 2-1 | 156.5 (-110) | 156.5 |  | 76% / 86% | 282 | money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |
| Fri 14:00 | WEBB@WIN | moneyline | home | +0 | 3-0 | -225 (-225) | -220 |  | 93% / 98% | 282 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*) |
| Fri 15:00 | IONA@SIE | spread | home | +0 | 1-1 | -8.5 (-110) | -7.5 | -8 ($1,000) | 0% / 0% | 444 | follow_move->home (250-266 fit · 522-500 fwd*); pin_value->away (163-150 fit · 343-302 fwd*) |
| Fri 16:00 | DRKE@MURR | spread | home | +0 | 1-0 | -16.5 (-106) | -15.5 | -16.5 ($1,000) | 0% / 0% | 449 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Fri 16:00 | PRE@RAD | spread | home | +0 | 1-1 | -2.5 (-108) | -1.5 |  | 0% / 0% | 242 | follow_move->home (250-266 fit · 522-500 fwd*); consensus_gap->away (86-75 fit · 119-108 fwd*) |
| Fri 16:00 | PRE@RAD | total | over | +0 | 1-1 | 139.5 (-110) | 139.5 |  | 84% / 77% | 242 | money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*) |
| Fri 16:00 | PRE@RAD | moneyline | home | +0 | 2-1 | -134 (-134) | -120 |  | 84% / 81% | 242 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*) |
| Fri 17:00 | UIC@BEL | total | under | +0 | 2-1 | 136.5 (-110) | 136.5 |  | 10% / 11% | 439 | money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |
| Fri 17:00 | UIC@BEL | moneyline | away | +0 | 4-0 | -111 (-111) | -111 |  | 54% / 94% | 439 | money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 17:00 | CHSO@LONG | spread | away | +0 | 1-0 | 3.5 (-110) | 5.5 |  | 0% / 0% | 343 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Fri 17:00 | CHSO@LONG | total | under | -3.2 | 4-1 | 161.5 (-110) | 165.5 |  | 51% / 61% | 343 | follow_move->under (301-305 fit · 646-594 fwd*); money_level->under (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*) |

