# CBB board

Generated 2027-01-01 05:09 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | CAN@MRST | moneyline | away | Pinnacle | 519 -> 534 | — | 520 | 2% | 2.0 | 141-167 fit · 288-366 fwd |
| FanDuel moved vs public | CAN@MRST | total | under | FanDuel | 133.5 -> 131.5 | — | 131.5 | 14% | 2.5 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | MRMK@MAN | total | under | FanDuel | 135.5 -> 134.5 | — | 134.5 | 15% | 2.07 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | SPC@QUIN | total | under | FanDuel | 133.5 -> 132.5 | — | 132.5 | 18% | 1.61 | 203-228 fit · 403-528 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 14:00 | CAN@MRST | total | under **SPLIT** | +0.6 | 6-3 | 131.5 (-110) | 133.5 | 132 ($500) | 14% / 35% | 131 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 14:00 | MRMK@MAN | total | under | +3.9 | 6-1 | 134.5 (-110) | 135.5 | 134.5 ($500) | 15% / 31% | 176 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |
| Fri 16:00 | DRKE@MURR | total | over | +3 | 5-0 | 153.5 (-115) | 151.5 | 154 ($500) | 74% / 79% | 227 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); pin_value->over (181-161 fit · 405-340 fwd*) |
| Fri 17:00 | UIC@BEL | total | under | +0.6 | 3-1 | 136.5 (-110) | 136.5 |  | 10% / 23% | 151 | money_delta->under (147-135 fit · 283-256 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |
| Fri 19:00 | FAIR@RID | total | under | +0.6 | 3-1 | 140.5 (-110) | 140.5 | 140.5 ($500) | 17% / 22% | 126 | money_delta->under (147-135 fit · 283-256 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 14:00 | MRMK@MAN | moneyline | home **SPLIT** | +0 | 3-2 | 132 (+132) | 132 | 143 ($1,000) | 13% / 16% | 176 | money_delta->home (50-169 fit · 143-312 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 14:00 | CAN@MRST | moneyline | home **SPLIT** | +0 | 3-3 | -720 (-720) | -630 | -739 ($1,000) | 98% / 96% | 131 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*); pin_rlm->away (39-77 fit · 81-215 fwd*) |
| Fri 14:00 | SPC@QUIN | moneyline | home **SPLIT** | +0 | 4-2 | -160 (-160) | -172 | -169 ($1,000) | 95% / 98% | 217 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Fri 14:00 | SPC@QUIN | total | under **SPLIT** | -2.6 | 6-4 | 132.5 (-110) | 133.5 | 133.5 ($500) | 18% / 29% | 217 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*); pin_value->over (181-161 fit · 405-340 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 14:00 | NIAG@SHU | spread | home | +0 | 1-0 | -4.5 (-110) | -3.5 | -4.5 ($1,000) | 0% / 0% | 191 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Fri 14:00 | NIAG@SHU | total | over | +0 | 4-0 | 154.5 (-110) | 153.5 | 154.5 ($500) | 62% / 75% | 191 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*) |
| Fri 14:00 | NIAG@SHU | moneyline | home | +0 | 2-1 | -194 (-194) | -178 | -193 ($1,000) | 96% / 96% | 191 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 14:00 | CAN@MRST | spread | home | +0 | 1-0 | -11.5 (-110) | -10.5 | -11.5 ($1,000) | 0% / 0% | 131 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Fri 14:00 | SPC@QUIN | spread | away | +0 | 1-0 | 3.5 (-110) | 4.5 | 3.5 ($1,000) | 0% / 0% | 217 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Fri 15:00 | IONA@SIE | spread | home | +0 | 1-1 | -8.5 (-110) | -7.5 | -8 ($1,000) | 0% / 0% | 222 | follow_move->home (250-266 fit · 522-500 fwd*); pin_value->away (163-150 fit · 343-302 fwd*) |
| Fri 15:00 | IONA@SIE | total | under | +0 | 2-1 | 162.5 (-110) | 162.5 | 162.5 ($500) | 39% / 41% | 222 | money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |
| Fri 15:00 | IONA@SIE | moneyline | home | +0 | 2-0 | -375 (-375) | -345 | -377 ($1,000) | 98% / 98% | 222 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*) |
| Fri 16:00 | DRKE@MURR | spread | home | +0 | 1-0 | -16.5 (-106) | -15.5 | -16.5 ($1,000) | 0% / 0% | 227 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Fri 16:00 | DRKE@MURR | moneyline | home | +0 | 4-0 | -2300 (-2300) | -2000 |  | 98% / 99% | 227 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Fri 17:00 | UIC@BEL | moneyline | away | +0 | 1-0 | -111 (-111) | -111 |  | 0% / 0% | 151 | consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 19:00 | FAIR@RID | moneyline | away | +0 | 4-0 | -450 (-450) | -450 | -491 ($1,000) | 97% / 98% | 126 | money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |

