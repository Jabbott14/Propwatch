# CBB board

Generated 2027-01-01 21:11 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | FAIR@RID | total | under | Pinnacle | 140.5 -> 138.5 | — | 138.5 | 12% | 2.92 | 141-167 fit · 288-366 fwd |
| FanDuel moved vs public | ARIZ@ISU | moneyline | home | FanDuel | -118 -> -142 |  | -142 | 44% | 2.23 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | FAIR@RID | total | under | FanDuel | 140.5 -> 138.5 | — | 138.5 | 12% | 2.92 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | FLA@TEX | moneyline | away | FanDuel | 128 -> 110 |  | 110 | 25% | 1.4 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | MSU@NEB | total | under | FanDuel | 150.5 -> 149.5 |  | 149.5 | 2% | 11.0 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | SCAR@LSU | moneyline | away | FanDuel | 600 -> 610 |  | 610 | 2% | 1.5 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | UGA@MISS | moneyline | away | FanDuel | 360 -> 320 |  | 320 | 4% | 2.5 | 203-228 fit · 403-528 fwd |
| FanDuel moved vs public | UIC@BEL | total | under | FanDuel | 136.5 -> 135.5 |  | 135.5 | 5% | 2.0 | 203-228 fit · 403-528 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 19:00 | FAIR@RID | total | under | +12.9 | 8-1 | 138.5 (-110) | 140.5 | 138.5 ($1,500) | 12% / 35% | 1898 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); pin_move->under (202-195 fit · 451-407 fwd*); pin_rlm->under (77-66 fit · 145-109 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 17:00 | CHSO@LONG | moneyline | home **SPLIT** | +5.6 | 4-3 | -192 (-192) | -220 | -185 ($1,000) **retraced +1.2** | 93% / 99% | 2226 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*); pin_move->home (104-106 fit · 272-283 fwd*) |
| Fri 17:00 | UIC@BEL | total | under **SPLIT** | +0.1 | 5-2 | 135.5 (-105) | 136.5 |  | 5% / 10% | 3099 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*); consensus_gap->over (107-102 fit · 175-145 fwd*) |
| Sat 15:45 | MSU@NEB | total | under | +3.9 | 6-1 | 149.5 (-110) | 150.5 |  | 2% / 22% | 449 | money_delta->under (147-135 fit · 283-256 fwd*); follow_move->under (301-305 fit · 646-594 fwd*); rlm_ratio->under (122-104 fit · 220-188 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 17:00 | CHSO@LONG | spread | home **SPLIT** | +0 | 4-2 | -4.5 (-110) | -5.5 | -4.5 ($1,000) | 64% / 79% | 2226 | follow_move->away (250-266 fit · 522-500 fwd*); rlm_quiet->away (47-47 fit · 134-130 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Fri 19:00 | FAIR@RID | spread | away **SPLIT** | +0 | 3-2 | -9.5 (-110) | -9.5 | -9 ($3,000) | 46% / 58% | 1898 | money_level->away (320-335 fit · 677-640 fwd*); sharp_gap->away (329-318 fit · 643-654 fwd*); money_moving->away (326-321 fit · 647-650 fwd*); pin_value->home (163-150 fit · 343-302 fwd*); pin_move->home (195-216 fit · 421-401 fwd*) |
| Sat 13:00 | UGA@MISS | moneyline | away **SPLIT** | +0 | 6-2 | 320 (+320) | 360 |  | 4% / 10% | 181 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->away (321-205 fit · 612-613 fwd*); rlm_ratio->away (39-80 fit · 106-268 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 13:30 | WVU@KU | moneyline | home **SPLIT** | +0 | 4-2 | -300 (-300) | -334 |  | 95% / 98% | 206 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 14:00 | USC@IND | moneyline | away **SPLIT** | +0 | 4-2 | 240 (+240) | 222 |  | 11% / 31% | 151 | money_delta->away (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 15:45 | MSU@NEB | moneyline | away **SPLIT** | +0 | 3-2 | 134 (+134) | 116 |  | 49% / 90% | 449 | follow_move->home (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 16:00 | UTAH@UCF | moneyline | home **SPLIT** | +0 | 4-2 | -670 (-670) | -1000 |  | 96% / 98% | 70 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 18:00 | FLA@TEX | moneyline | away **SPLIT** | +0 | 5-2 | 110 (+110) | 128 |  | 25% / 35% | 323 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_ratio->away (39-80 fit · 106-268 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 20:30 | AUB@TXAM | moneyline | home **SPLIT** | +0 | 3-2 | -176 (-176) | -188 |  | 84% / 86% | 100 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Sat 22:00 | LMU@SEA | moneyline | home **SPLIT** | +0 | 3-2 | -820 (-820) | -880 |  | 99% / 100% | 60 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Fri 17:00 | CHSO@LONG | total | under **SPLIT** | -0.3 | 3-3 | 162.5 (-110) | 165.5 | 162.5 ($500) **retraced +1** | 15% / 16% | 2226 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); pin_move->over (202-195 fit · 451-407 fwd*) |
| Fri 17:00 | UIC@BEL | spread | home | +0 | 3-1 | 1.5 (-112) | 1.5 |  | 52% / 58% | 3099 | money_delta->away (125-128 fit · 220-218 fwd*); money_level->home (320-335 fit · 677-640 fwd*); sharp_gap->home (329-318 fit · 643-654 fwd*); money_moving->home (326-321 fit · 647-650 fwd*) |
| Fri 17:00 | UIC@BEL | moneyline | away | +0 | 5-1 | -115 (-115) | -111 |  | 58% / 71% | 3099 | money_delta->home (50-169 fit · 143-312 fwd*); follow_move->away (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Fri 19:00 | FAIR@RID | moneyline | away | +0 | 4-0 | -450 (-450) | -450 | -503 ($3,000) | 96% / 97% | 1898 | money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 12:00 | TTU@CIN | spread | away | +0 | 1-0 | 1.5 (-110) | 2.5 |  | 0% / 0% | 262 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 12:00 | TTU@CIN | moneyline | away | +0 | 4-1 | -100 (-100) | 106 |  | 47% / 91% | 262 | follow_move->away (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 12:00 | ARIZ@ISU | spread | home | +0 | 1-0 | -2.5 (-114) | -1.5 |  | 0% / 0% | 509 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 12:00 | ARIZ@ISU | total | over | +0 | 4-0 | 150.5 (-115) | 149.5 |  | 94% / 95% | 509 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*) |
| Sat 12:00 | ARIZ@ISU | moneyline | home | +0 | 6-0 | -142 (-142) | -118 |  | 44% / 98% | 509 | money_delta->home (50-169 fit · 143-312 fwd*); follow_move->home (321-205 fit · 612-613 fwd*); rlm_ratio->home (39-80 fit · 106-268 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Sat 12:00 | KSU@BAY | total | over | +0 | 4-0 | 152.5 (-115) | 151.5 |  | 94% / 99% | 70 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*) |
| Sat 12:00 | KSU@BAY | moneyline | away | +0 | 2-1 | 920 (+920) | 920 |  | 2% / 3% | 70 | money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*) |
| Sat 12:00 | GT@SYR | spread | home | +0 | 1-0 | -15.5 (-110) | -14.5 |  | 0% / 0% | 40 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 12:00 | GT@SYR | total | under | +0 | 1-0 | 150.5 (-110) | 151.5 |  | 0% / 0% | 40 | follow_move->under (301-305 fit · 646-594 fwd*) |
| Sat 12:00 | GT@SYR | moneyline | home | +0 | 1-0 | -1800 (-1800) | -1450 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 612-613 fwd*) |
| Sat 12:00 | HALL@XAV | moneyline | home | +0 | 1-0 | -320 (-320) | -320 |  | 0% / 0% | 60 | consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 12:00 | RUTG@PUR | moneyline | away | +0 | 1-0 | 280 (+280) | 280 |  | 0% / 0% | 55 | consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 12:00 | OSU@IOWA | spread | away | +0 | 1-0 | 3.5 (-115) | 4.5 |  | 0% / 0% | 55 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 12:00 | OSU@IOWA | total | under | +0 | 1-0 | 142.5 (-110) | 143.5 |  | 0% / 0% | 55 | follow_move->under (301-305 fit · 646-594 fwd*) |
| Sat 12:00 | OSU@IOWA | moneyline | away | +0 | 1-1 | 128 (+128) | 142 |  | 0% / 0% | 55 | follow_move->away (321-205 fit · 612-613 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 12:30 | DUQ@VCU | total | under | +0 | 1-0 | 144.5 (-110) | 145.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 646-594 fwd*) |
| Sat 13:00 | UGA@MISS | spread | away | +0 | 1-0 | 8.5 (-102) | 9.5 |  | 0% / 0% | 181 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 13:00 | CLEM@NCST | spread | away | +0 | 1-0 | 7.5 (-102) | 8.5 |  | 0% / 0% | 55 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 13:00 | CLEM@NCST | moneyline | away | +0 | 1-1 | 280 (+280) | 290 |  | 0% / 0% | 55 | follow_move->away (321-205 fit · 612-613 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 13:30 | WVU@KU | spread | away | +0 | 1-1 | 7.5 (-118) | 8.5 |  | 0% / 0% | 206 | follow_move->away (250-266 fit · 522-500 fwd*); consensus_gap->home (86-75 fit · 119-108 fwd*) |
| Sat 14:00 | USC@IND | total | under | +0 | 2-1 | 154.5 (-110) | 154.5 |  | 3% / 9% | 151 | money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->under (328-345 fit · 686-699 fwd*); money_moving->under (323-353 fit · 683-710 fwd*) |
| Sat 14:00 | MIA@PITT | spread | away | +0 | 1-0 | -5.5 (-112) | -4.5 |  | 0% / 0% | 156 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 14:00 | MIA@PITT | moneyline | away | +0 | 1-0 | -225 (-225) | -225 |  | 0% / 0% | 156 | consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 14:00 | WASH@MICH | spread | away | +0 | 1-0 | 11.5 (-110) | 13.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 14:00 | WASH@MICH | moneyline | away | +0 | 1-0 | 530 (+530) | 720 |  | 0% / 0% | 50 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Sat 14:00 | PROV@DEP | spread | away | +0 | 1-0 | 1.5 (-122) | 1.5 |  | 0% / 0% | 50 | consensus_gap->away (86-75 fit · 119-108 fwd*) |
| Sat 14:00 | PROV@DEP | total | over | +0 | 1-0 | 137.5 (-115) | 136.5 |  | 0% / 0% | 70 | follow_move->over (301-305 fit · 646-594 fwd*) |
| Sat 14:00 | PROV@DEP | moneyline | home | +0 | 1-0 | -113 (-113) | -110 |  | 0% / 0% | 70 | follow_move->home (321-205 fit · 612-613 fwd*) |
| Sat 14:00 | ORE@PSU | spread | away | +0 | 1-1 | -2.5 (-104) | -1.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 522-500 fwd*); consensus_gap->home (86-75 fit · 119-108 fwd*) |
| Sat 14:00 | ORE@PSU | moneyline | home | +0 | 1-0 | 110 (+110) | 110 |  | 0% / 0% |  | consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 14:15 | CAL@DUKE | spread | home | +0 | 1-0 | -16.5 (-110) | -15.5 |  | 0% / 0% | 75 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 14:15 | CAL@DUKE | moneyline | home | +0 | 3-0 | -2000 (-2000) | -2000 |  | 99% / 100% | 75 | money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Sat 14:30 | DAY@DAV | spread | away | +0 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 35 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 14:30 | DAY@DAV | moneyline | away | +0 | 1-0 | 164 (+164) | 184 |  | 0% / 0% | 35 | follow_move->away (321-205 fit · 612-613 fwd*) |
| Sat 15:30 | SCAR@LSU | moneyline | away | +0 | 5-1 | 610 (+610) | 600 |  | 2% / 3% | 156 | follow_move->away (321-205 fit · 612-613 fwd*); rlm_ratio->away (39-80 fit · 106-268 fwd*); rlm_quiet->away (54-110 fit · 166-414 fwd*); money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*) |
| Sat 15:30 | VT@WAKE | moneyline | home | +0 | 2-0 | -122 (-122) | -113 |  | 0% / 0% | 50 | follow_move->home (321-205 fit · 612-613 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 15:45 | MSU@NEB | spread | home | +0 | 1-0 | -3.5 (-110) | -2.5 |  | 0% / 0% | 449 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 16:00 | UK@OKLA | total | over | +0 | 1-0 | 142.5 (-110) | 141.5 |  | 0% / 0% | 373 | follow_move->over (301-305 fit · 646-594 fwd*) |
| Sat 16:00 | UK@OKLA | moneyline | away | +0 | 5-0 | -118 (-118) | -115 |  | 80% / 95% | 373 | follow_move->away (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 16:00 | UTAH@UCF | spread | away | +0 | 1-0 | 11.5 (-114) | 13.5 |  | 0% / 0% | 70 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 16:00 | MIZZ@ARK | spread | home | +0 | 1-0 | -7.5 (-104) | -6.5 |  | 0% / 0% | 80 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 16:00 | MIZZ@ARK | total | under | +0 | 1-0 | 152.5 (-110) | 153.5 |  | 0% / 0% | 80 | follow_move->under (301-305 fit · 646-594 fwd*) |
| Sat 16:00 | MIZZ@ARK | moneyline | away | +0 | 2-0 | 240 (+240) | 240 |  | 0% / 0% | 80 | follow_move->away (321-205 fit · 612-613 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 16:00 | UNC@BC | moneyline | away | +0 | 1-0 | -120 (-120) | -120 |  | 0% / 0% | 40 | consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 18:00 | FLA@TEX | spread | away | +0 | 1-1 | 1.5 (-102) | 3.5 |  | 0% / 0% | 323 | follow_move->away (250-266 fit · 522-500 fwd*); consensus_gap->home (86-75 fit · 119-108 fwd*) |
| Sat 18:00 | ALA@MSST | spread | home | +0 | 1-1 | -1.5 (-104) | 1.5 |  | 0% / 0% | 454 | follow_move->home (250-266 fit · 522-500 fwd*); consensus_gap->away (86-75 fit · 119-108 fwd*) |
| Sat 18:00 | ALA@MSST | total | over | +0 | 2-0 | 165.5 (-110) | 164.5 |  | 97% / 97% | 454 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*) |
| Sat 18:00 | ALA@MSST | moneyline | home | +0 | 1-1 | -113 (-113) | 104 |  | 0% / 0% | 454 | follow_move->home (321-205 fit · 612-613 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 18:00 | STAN@LOU | total | under | +0 | 1-0 | 139.5 (-105) | 140 |  | 0% / 0% | 90 | follow_move->under (301-305 fit · 646-594 fwd*) |
| Sat 18:00 | UCLA@MD | moneyline | away | +0 | 1-0 | -215 (-215) | -215 |  | 0% / 0% | 70 | consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 20:00 | VAN@TENN | spread | away | +0 | 1-0 | -3.5 (-110) | -1.5 |  | 0% / 0% | 247 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 20:00 | VAN@TENN | total | over | +0 | 1-0 | 145.5 (-110) | 145.5 |  | 99% / 99% | 247 | money_level->over (358-329 fit · 713-737 fwd*) |
| Sat 20:00 | VAN@TENN | moneyline | away | +0 | 4-1 | -160 (-160) | -124 |  | 77% / 93% | 247 | follow_move->away (321-205 fit · 612-613 fwd*); money_level->away (423-160 fit · 926-394 fwd*); sharp_gap->away (206-331 fit · 538-689 fwd*); money_moving->away (214-321 fit · 543-679 fwd*); consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 20:00 | TCU@HOU | spread | home | +0 | 1-0 | -13.5 (-104) | -13 |  | 0% / 0% | 121 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 20:00 | TCU@HOU | total | under | +0 | 2-1 | 143.5 (-108) | 144 |  | 1% / 1% | 121 | follow_move->under (301-305 fit · 646-594 fwd*); rlm_quiet->under (88-108 fit · 265-251 fwd*); money_level->over (358-329 fit · 713-737 fwd*) |
| Sat 20:00 | TCU@HOU | moneyline | home | +0 | 3-0 | -1000 (-1000) | -1000 |  | 98% / 99% | 121 | money_level->home (423-160 fit · 926-394 fwd*); sharp_gap->home (206-331 fit · 538-689 fwd*); money_moving->home (214-321 fit · 543-679 fwd*) |
| Sat 20:00 | ILL@WIS | spread | home | +0 | 1-0 | 14.5 (-120) | 15.5 |  | 0% / 0% | 70 | follow_move->home (250-266 fit · 522-500 fwd*) |
| Sat 20:00 | ILL@WIS | total | under | +0 | 1-0 | 167.5 (-110) | 168.5 |  | 0% / 0% | 70 | follow_move->under (301-305 fit · 646-594 fwd*) |
| Sat 20:00 | ILL@WIS | moneyline | home | +0 | 1-0 | 760 (+760) | 920 |  | 0% / 0% | 70 | follow_move->home (321-205 fit · 612-613 fwd*) |
| Sat 20:30 | AUB@TXAM | spread | away | +0 | 1-0 | 3.5 (-104) | 4.5 |  | 0% / 0% | 100 | follow_move->away (250-266 fit · 522-500 fwd*) |
| Sat 22:00 | BYU@ASU | moneyline | home | +0 | 1-1 | 102 (+102) | 104 |  | 0% / 0% | 100 | follow_move->home (321-205 fit · 612-613 fwd*); consensus_gap->away (141-279 fit · 354-290 fwd*) |
| Sat 22:00 | LMU@SEA | total | over | +0 | 2-0 | 143.5 (-110) | 142.5 |  | 99% / 99% | 60 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*) |
| Sat 22:00 | USD@SMC | spread | away | +0 | 1-1 | 10.5 (-104) | 11.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 522-500 fwd*); consensus_gap->home (86-75 fit · 119-108 fwd*) |
| Sat 22:00 | CSB@SAC | moneyline | home | +0 | 1-0 | -134 (-134) | -134 |  | 0% / 0% |  | consensus_gap->home (141-279 fit · 354-290 fwd*) |
| Sat 12:00 | TTU@CIN | total | over | -3.2 | 4-1 | 138.5 (-108) | 137.5 |  | 81% / 93% | 262 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); consensus_gap->under (107-102 fit · 175-145 fwd*) |
| Sat 13:00 | UGA@MISS | total | over | -3.2 | 4-1 | 149.5 (-112) | 147.5 |  | 78% / 93% | 181 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); consensus_gap->under (107-102 fit · 175-145 fwd*) |
| Sat 14:00 | MIA@PITT | total | over | -3.2 | 1-1 | 151.5 (-110) | 150.5 |  | 0% / 0% | 212 | follow_move->over (301-305 fit · 646-594 fwd*); consensus_gap->under (107-102 fit · 175-145 fwd*) |
| Sat 15:30 | SCAR@LSU | total | over | -3.2 | 4-1 | 150.5 (-114) | 149.5 |  | 98% / 99% | 156 | follow_move->over (301-305 fit · 646-594 fwd*); money_level->over (358-329 fit · 713-737 fwd*); sharp_gap->over (328-345 fit · 686-699 fwd*); money_moving->over (323-353 fit · 683-710 fwd*); consensus_gap->under (107-102 fit · 175-145 fwd*) |
| Sat 22:00 | BYU@ASU | total | over | -3.2 | 1-1 | 152.5 (-110) | 151.5 |  | 0% / 0% | 100 | follow_move->over (301-305 fit · 646-594 fwd*); consensus_gap->under (107-102 fit · 175-145 fwd*) |

