# CBB board

Generated 2026-12-31 23:49 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | CONN@BUT | total | under | Pinnacle | 146.5 -> 143 | **+0.5** | 142.5 | 17% | 2.88 | 141-167 fit · 284-362 fwd |
| PINNACLE moved vs public | UNT@WICH | spread | away | Pinnacle | 9.5 -> 9 | — | 9.5 | 32% | 1.5 | 141-167 fit · 284-362 fwd |
| PINNACLE moved vs public | UNT@WICH | moneyline | away | Pinnacle | 399 -> 360 | — | 375 | 2% | 1.5 | 141-167 fit · 284-362 fwd |
| PINNACLE moved vs public | UTU@IDHO | moneyline | away | Pinnacle | 209 -> 208 | — | 202 | 2% | 2.0 | 141-167 fit · 284-362 fwd |
| FanDuel moved vs public | CONN@BUT | total | under | FanDuel | 148.5 -> 142.5 | **+0.5** | 142.5 | 17% | 2.88 | 203-228 fit · 398-523 fwd |
| FanDuel moved vs public | TNST@USI | spread | away | FanDuel | -8.5 -> -9.5 | **+0.5** | -9.5 | 44% | 1.2 | 203-228 fit · 398-523 fwd |
| FanDuel moved vs public | UCSB@CBU | total | under | FanDuel | 141.5 -> 139.5 | — | 139.5 | 5% | 1.4 | 203-228 fit · 398-523 fwd |
| FanDuel moved vs public | UNT@WICH | moneyline | away | FanDuel | 390 -> 375 | — | 375 | 2% | 1.5 | 203-228 fit · 398-523 fwd |
| FanDuel moved vs public | UTU@IDHO | moneyline | away | FanDuel | 211 -> 202 | — | 202 | 2% | 2.0 | 203-228 fit · 398-523 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:00 | UNT@WICH | spread | away | +11.2 | 6-1 | 9.5 (-110) | 9.5 | 9 ($3,000) | 32% / 48% | 2458 | money_delta->away (125-128 fit · 213-214 fwd*); money_level->home (320-335 fit · 674-628 fwd*); sharp_gap->away (329-318 fit · 637-644 fwd*); money_moving->away (326-321 fit · 641-640 fwd*); pin_value->away (163-150 fit · 342-297 fwd*); pin_move->away (195-216 fit · 418-396 fwd*); pin_rlm->away (25-24 fit · 61-41 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 21:00 | UTU@IDHO | total | over **SPLIT** | +6.5 | 5-2 | 154.5 (-110) | 155.5 | 155 ($1,500) | 67% / 72% | 1090 | follow_move->under (301-305 fit · 638-591 fwd*); rlm_quiet->under (88-108 fit · 263-251 fwd*); money_level->over (358-329 fit · 704-729 fwd*); sharp_gap->over (328-345 fit · 679-690 fwd*); money_moving->over (323-353 fit · 676-701 fwd*); consensus_gap->over (107-102 fit · 175-143 fwd*); pin_value->over (181-161 fit · 400-338 fwd*) |
| Thu 19:00 | CONN@BUT | total | under **SPLIT** | +5.7 | 7-3 | 142.5 (-105) | 148.5 | 143 ($1,500) | 17% / 49% | 6664 | money_delta->under (147-135 fit · 279-251 fwd*); follow_move->under (301-305 fit · 638-591 fwd*); rlm_ratio->under (122-104 fit · 216-187 fwd*); money_level->over (358-329 fit · 704-729 fwd*); sharp_gap->under (328-345 fit · 679-690 fwd*); money_moving->under (323-353 fit · 676-701 fwd*); consensus_gap->over (107-102 fit · 175-143 fwd*); pin_value->over (181-161 fit · 400-338 fwd*); pin_move->under (202-195 fit · 445-403 fwd*); pin_rlm->under (77-66 fit · 143-108 fwd*) |
| Thu 19:00 | CONN@BUT | moneyline | away | +6.2 | 5-0 | -520 (-520) | -376 | -492 ($3,000) | 97% / 98% | 6290 | follow_move->away (321-205 fit · 605-604 fwd*); money_level->away (423-160 fit · 913-391 fwd*); sharp_gap->away (206-331 fit · 530-683 fwd*); money_moving->away (214-321 fit · 535-673 fwd*); pin_move->away (104-106 fit · 268-279 fwd*) |
| Thu 20:00 | UNT@WICH | moneyline | away | +6.2 | 7-1 | 375 (+375) | 390 | 360 ($3,000) | 2% / 3% | 2458 | follow_move->away (321-205 fit · 605-604 fwd*); rlm_ratio->away (39-80 fit · 105-265 fwd*); rlm_quiet->away (54-110 fit · 165-408 fwd*); money_level->home (423-160 fit · 913-391 fwd*); sharp_gap->away (206-331 fit · 530-683 fwd*); money_moving->away (214-321 fit · 535-673 fwd*); pin_move->away (104-106 fit · 268-279 fwd*); pin_rlm->away (39-77 fit · 80-213 fwd*) |
| Thu 20:30 | TNST@USI | moneyline | away | +6.2 | 4-0 | -430 (-430) | -309 | -428 ($3,000) | 98% / 98% | 1176 | follow_move->away (321-205 fit · 605-604 fwd*); money_level->away (423-160 fit · 913-391 fwd*); consensus_gap->away (141-279 fit · 351-286 fwd*); pin_move->away (104-106 fit · 268-279 fwd*) |
| Thu 21:00 | UCSB@CBU | moneyline | away | +6.2 | 5-0 | -465 (-465) | -345 | -483 ($3,000) | 98% / 99% | 1883 | follow_move->away (321-205 fit · 605-604 fwd*); money_level->away (423-160 fit · 913-391 fwd*); sharp_gap->away (206-331 fit · 530-683 fwd*); money_moving->away (214-321 fit · 535-673 fwd*); pin_move->away (104-106 fit · 268-279 fwd*) |
| Fri 16:00 | DRKE@MURR | total | over | +3.8 | 2-0 | 152.5 (-115) | 151.5 |  | 0% / 0% | 95 | follow_move->over (301-305 fit · 638-591 fwd*); consensus_gap->over (107-102 fit · 175-143 fwd*) |
| Fri 19:00 | FAIR@RID | total | under | +3.8 | 1-0 | 140.5 (-110) | 140.5 |  | 0% / 0% | 60 | consensus_gap->under (107-102 fit · 175-143 fwd*) |
| Thu 20:00 | UNT@WICH | total | over | +0.2 | 3-0 | 147.5 (-110) | 146.5 | 147.5 ($1,500) | 71% / 71% | 2458 | follow_move->over (301-305 fit · 638-591 fwd*); money_level->over (358-329 fit · 704-729 fwd*); pin_move->over (202-195 fit · 445-403 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 19:00 | CONN@BUT | spread | away **SPLIT** | +0 | 3-2 | -10.5 (-102) | -8.5 | -9.5 ($5,000) | 68% / 68% | 6290 | money_delta->home (125-128 fit · 213-214 fwd*); follow_move->away (250-266 fit · 519-491 fwd*); money_level->away (320-335 fit · 674-628 fwd*); pin_value->home (163-150 fit · 342-297 fwd*); pin_move->away (195-216 fit · 418-396 fwd*) |
| Thu 20:00 | COR@GONZ | spread | home **SPLIT** | +0 | 4-2 | -32.5 (-110) | -33.5 | -33 ($3,000) | 45% / 49% | 1539 | follow_move->away (250-266 fit · 519-491 fwd*); money_level->away (320-335 fit · 674-628 fwd*); sharp_gap->home (329-318 fit · 637-644 fwd*); money_moving->home (326-321 fit · 641-640 fwd*); pin_value->home (163-150 fit · 342-297 fwd*); pin_move->home (195-216 fit · 418-396 fwd*) |
| Thu 21:00 | UTU@IDHO | spread | away **SPLIT** | +0 | 5-4 | 5.5 (-102) | 6.5 | 6.5 ($3,000) | 31% / 34% | 1090 | money_delta->away (125-128 fit · 213-214 fwd*); follow_move->away (250-266 fit · 519-491 fwd*); rlm_quiet->away (47-47 fit · 134-129 fwd*); money_level->home (320-335 fit · 674-628 fwd*); sharp_gap->away (329-318 fit · 637-644 fwd*); money_moving->away (326-321 fit · 641-640 fwd*); consensus_gap->home (86-75 fit · 119-108 fwd*); pin_value->home (163-150 fit · 342-297 fwd*); pin_move->home (195-216 fit · 418-396 fwd*) |
| Thu 21:00 | UTU@IDHO | moneyline | away **SPLIT** | +0 | 6-2 | 202 (+202) | 211 | 208 ($3,000) | 2% / 4% | 1090 | follow_move->away (321-205 fit · 605-604 fwd*); rlm_ratio->away (39-80 fit · 105-265 fwd*); rlm_quiet->away (54-110 fit · 165-408 fwd*); money_level->home (423-160 fit · 913-391 fwd*); sharp_gap->away (206-331 fit · 530-683 fwd*); money_moving->away (214-321 fit · 535-673 fwd*); consensus_gap->home (141-279 fit · 351-286 fwd*); pin_rlm->away (39-77 fit · 80-213 fwd*) |
| Thu 21:00 | UCSB@CBU | total | under **SPLIT** | -0.1 | 5-2 | 139.5 (-105) | 141.5 | 140 ($1,500) | 5% / 7% | 1883 | follow_move->under (301-305 fit · 638-591 fwd*); rlm_ratio->under (122-104 fit · 216-187 fwd*); rlm_quiet->under (88-108 fit · 263-251 fwd*); money_level->over (358-329 fit · 704-729 fwd*); sharp_gap->under (328-345 fit · 679-690 fwd*); money_moving->under (323-353 fit · 676-701 fwd*); pin_value->over (181-161 fit · 400-338 fwd*) |
| Thu 20:30 | TNST@USI | spread | away | +0 | 7-1 | -9.5 (-102) | -8.5 | -9 ($3,000) | 44% / 53% | 1216 | money_delta->away (125-128 fit · 213-214 fwd*); follow_move->away (250-266 fit · 519-491 fwd*); rlm_ratio->away (42-44 fit · 77-71 fwd*); money_level->away (320-335 fit · 674-628 fwd*); sharp_gap->away (329-318 fit · 637-644 fwd*); money_moving->away (326-321 fit · 641-640 fwd*); pin_value->home (163-150 fit · 342-297 fwd*); pin_move->away (195-216 fit · 418-396 fwd*) |
| Thu 21:00 | UCSB@CBU | spread | away | +0 | 5-1 | -9.5 (-110) | -7.5 | -9.5 ($3,000) | 74% / 85% | 1883 | money_delta->home (125-128 fit · 213-214 fwd*); follow_move->away (250-266 fit · 519-491 fwd*); money_level->away (320-335 fit · 674-628 fwd*); sharp_gap->away (329-318 fit · 637-644 fwd*); money_moving->away (326-321 fit · 641-640 fwd*); pin_move->away (195-216 fit · 418-396 fwd*) |
| Fri 14:00 | MRMK@MAN | moneyline | away | +0 | 1-0 | -160 (-160) | -160 |  | 0% / 0% | 65 | consensus_gap->away (141-279 fit · 351-286 fwd*) |
| Fri 14:00 | NIAG@SHU | spread | home | +0 | 1-0 | -4.5 (-110) | -3.5 |  | 0% / 0% | 90 | follow_move->home (250-266 fit · 519-491 fwd*) |
| Fri 14:00 | NIAG@SHU | moneyline | home | +0 | 2-0 | -192 (-192) | -178 |  | 0% / 0% | 90 | follow_move->home (321-205 fit · 605-604 fwd*); consensus_gap->home (141-279 fit · 351-286 fwd*) |
| Fri 14:00 | CAN@MRST | spread | home | +0 | 1-0 | -11.5 (-110) | -10.5 |  | 0% / 0% | 55 | follow_move->home (250-266 fit · 519-491 fwd*) |
| Fri 14:00 | CAN@MRST | total | under | +0 | 1-0 | 131.5 (-105) | 133.5 |  | 0% / 0% | 55 | follow_move->under (301-305 fit · 638-591 fwd*) |
| Fri 14:00 | CAN@MRST | moneyline | home | +0 | 2-0 | -720 (-720) | -630 |  | 0% / 0% | 55 | follow_move->home (321-205 fit · 605-604 fwd*); consensus_gap->home (141-279 fit · 351-286 fwd*) |
| Fri 14:00 | SPC@QUIN | spread | away | +0 | 1-0 | 3.5 (-110) | 4.5 |  | 0% / 0% | 75 | follow_move->away (250-266 fit · 519-491 fwd*) |
| Fri 14:00 | SPC@QUIN | total | under | +0 | 1-0 | 131.5 (-105) | 133.5 |  | 0% / 0% | 75 | follow_move->under (301-305 fit · 638-591 fwd*) |
| Fri 14:00 | SPC@QUIN | moneyline | away | +0 | 1-1 | 132 (+132) | 142 |  | 0% / 0% | 75 | follow_move->away (321-205 fit · 605-604 fwd*); consensus_gap->home (141-279 fit · 351-286 fwd*) |
| Fri 15:00 | IONA@SIE | spread | home | +0 | 1-0 | -7.5 (-120) | -7.5 |  | 0% / 0% | 100 | consensus_gap->home (86-75 fit · 119-108 fwd*) |
| Fri 15:00 | IONA@SIE | moneyline | home | +0 | 3-0 | -345 (-345) | -345 |  | 99% / 100% | 100 | money_level->home (423-160 fit · 913-391 fwd*); sharp_gap->home (206-331 fit · 530-683 fwd*); money_moving->home (214-321 fit · 535-673 fwd*) |
| Fri 16:00 | DRKE@MURR | spread | home | +0 | 1-0 | -16.5 (-106) | -15.5 |  | 0% / 0% | 95 | follow_move->home (250-266 fit · 519-491 fwd*) |
| Fri 16:00 | DRKE@MURR | moneyline | home | +0 | 4-1 | -2300 (-2300) | -2000 |  | 99% / 100% | 95 | follow_move->home (321-205 fit · 605-604 fwd*); money_level->home (423-160 fit · 913-391 fwd*); sharp_gap->home (206-331 fit · 530-683 fwd*); money_moving->home (214-321 fit · 535-673 fwd*); consensus_gap->away (141-279 fit · 351-286 fwd*) |
| Fri 17:00 | UIC@BEL | moneyline | away | +0 | 1-0 | -111 (-111) | -111 |  | 0% / 0% | 70 | consensus_gap->away (141-279 fit · 351-286 fwd*) |
| Fri 19:00 | FAIR@RID | moneyline | home | +0 | 1-0 | 340 (+340) | 340 |  | 0% / 0% | 60 | consensus_gap->home (141-279 fit · 351-286 fwd*) |
| Thu 20:00 | COR@GONZ | total | under | -0.7 | 5-1 | 165.5 (-105) | 168.5 | 165.5 ($1,500) | 67% / 72% | 1539 | money_delta->over (147-135 fit · 279-251 fwd*); follow_move->under (301-305 fit · 638-591 fwd*); money_level->under (358-329 fit · 704-729 fwd*); sharp_gap->under (328-345 fit · 679-690 fwd*); money_moving->under (323-353 fit · 676-701 fwd*); pin_move->under (202-195 fit · 445-403 fwd*) |
| Thu 20:30 | TNST@USI | total | under | -0.7 | 5-1 | 149.5 (-110) | 150.5 | 149.5 ($1,500) | 52% / 55% | 1216 | money_delta->over (147-135 fit · 279-251 fwd*); follow_move->under (301-305 fit · 638-591 fwd*); money_level->under (358-329 fit · 704-729 fwd*); sharp_gap->under (328-345 fit · 679-690 fwd*); money_moving->under (323-353 fit · 676-701 fwd*); pin_move->under (202-195 fit · 445-403 fwd*) |

