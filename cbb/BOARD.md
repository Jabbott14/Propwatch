# CBB board

Generated 2026-12-30 05:02 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | CHAT@WCU | moneyline | away | Pinnacle | 123 -> 124 | — | 116 | 8% | 9.12 | 141-167 fit · 268-350 fwd |
| PINNACLE moved vs public | HALL@DEP | moneyline | away | Pinnacle | 171 -> 172 | — | 158 | 9% | 3.22 | 141-167 fit · 268-350 fwd |
| PINNACLE moved vs public | LAS@DAY | moneyline | away | Pinnacle | 466 -> 469 | — | 480 | 5% | 2.6 | 141-167 fit · 268-350 fwd |
| PINNACLE moved vs public | ORE@OSU | moneyline | away | Pinnacle | 395 -> 397 | — | 375 | 3% | 2.0 | 141-167 fit · 268-350 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 12:00 | TOL@MICH | total | over **SPLIT** | +7.2 | 4-2 | 165.5 (-115) | 164.5 | 166 ($500) | 64% / 52% | 186 | follow_move->over (301-305 fit · 603-568 fwd*); money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->under (328-345 fit · 642-654 fwd*); money_moving->under (323-353 fit · 639-665 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*); pin_value->over (181-161 fit · 381-318 fwd*) |
| Wed 14:00 | TEM@RICE | total | over | +7.2 | 6-0 | 151.5 (-115) | 150.5 | 152 ($500) | 59% / 61% | 540 | follow_move->over (301-305 fit · 603-568 fwd*); money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*); pin_value->over (181-161 fit · 381-318 fwd*) |
| Wed 18:00 | SJU@PROV | total | over | +7.2 | 2-1 | 152.5 (-115) | 155.5 | 153 ($500) | 0% / 0% | 651 | follow_move->under (301-305 fit · 603-568 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*); pin_value->over (181-161 fit · 381-318 fwd*) |
| Wed 19:00 | SLU@FOR | total | under | +7.2 | 2-1 | 155.5 (-110) | 154.5 | 155 ($500) | 0% / 0% | 232 | follow_move->over (301-305 fit · 603-568 fwd*); consensus_gap->under (107-102 fit · 168-137 fwd*); pin_value->under (181-161 fit · 381-318 fwd*) |
| Wed 20:00 | CSU@WIS | total | over | +7.2 | 2-0 | 148.5 (-115) | 148.5 | 149 ($500) | 0% / 0% | 206 | consensus_gap->over (107-102 fit · 168-137 fwd*); pin_value->over (181-161 fit · 381-318 fwd*) |
| Wed 20:00 | XAV@GTWN | moneyline | home | +4.1 | 2-1 | 116 (+116) | 114 | 112 ($1,000) | 0% / 0% | 242 | follow_move->away (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*); pin_move->home (104-106 fit · 246-268 fwd*) |
| Wed 20:00 | CSU@WIS | moneyline | home | +4.1 | 6-0 | -580 (-580) | -465 | -592 ($1,000) | 94% / 100% | 206 | follow_move->home (321-205 fit · 566-576 fwd*); money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*); pin_move->home (104-106 fit · 246-268 fwd*) |
| Wed 20:00 | USF@TLSA | moneyline | away | +4.1 | 2-0 | 146 (+146) | 146 | 141 ($1,000) | 0% / 0% | 151 | consensus_gap->away (141-279 fit · 333-278 fwd*); pin_move->away (104-106 fit · 246-268 fwd*) |
| Wed 14:00 | BU@L-MD | total | over | +3.9 | 4-0 | 140.5 (-115) | 140.5 |  | 90% / 93% | 212 | money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*) |
| Wed 16:00 | LAF@NAVY | total | over | +3.9 | 5-0 | 133.5 (-110) | 132.5 |  | 91% / 97% | 277 | follow_move->over (301-305 fit · 603-568 fwd*); money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*) |
| Wed 16:30 | AMER@LEH | total | over | +3.9 | 5-0 | 141.5 (-110) | 140.5 |  | 89% / 94% | 307 | follow_move->over (301-305 fit · 603-568 fwd*); money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*) |
| Wed 18:00 | ETSU@MER | total | over | +3.9 | 1-0 | 153.5 (-110) | 153.5 |  | 0% / 0% | 232 | consensus_gap->over (107-102 fit · 168-137 fwd*) |
| Wed 18:00 | FUR@VMI | total | over | +3.9 | 1-0 | 152.5 (-115) | 152.5 |  | 0% / 0% | 121 | consensus_gap->over (107-102 fit · 168-137 fwd*) |
| Wed 20:00 | STET@UALR | total | under | +3.9 | 1-0 | 157.5 (-110) | 157.5 |  | 0% / 0% | 348 | consensus_gap->under (107-102 fit · 168-137 fwd*) |
| Wed 13:00 | CHAT@WCU | total | over | +3.3 | 4-0 | 147.5 (-110) | 147.5 | 148 ($500) | 70% / 78% | 201 | money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*); pin_value->over (181-161 fit · 381-318 fwd*) |
| Wed 16:00 | CAL@UNC | total | over | +3.3 | 3-0 | 154.5 (-115) | 153.5 | 155 ($500) | 0% / 0% | 318 | follow_move->over (301-305 fit · 603-568 fwd*); pin_value->over (181-161 fit · 381-318 fwd*); pin_move->over (202-195 fit · 420-382 fwd*) |
| Wed 18:00 | TNTC@WOF | total | under | +3.3 | 2-0 | 174.5 (-110) | 174.5 | 174 ($500) | 0% / 0% | 171 | pin_value->under (181-161 fit · 381-318 fwd*); pin_move->under (202-195 fit · 420-382 fwd*) |
| Wed 19:00 | LAS@DAY | total | over | +3.3 | 2-0 | 142.5 (-110) | 141.5 | 143 ($500) | 0% / 0% | 121 | follow_move->over (301-305 fit · 603-568 fwd*); pin_value->over (181-161 fit · 381-318 fwd*) |
| Wed 21:00 | LINW@SIUE | total | under | +3.3 | 2-0 | 138.5 (-110) | 139.5 | 138 ($500) | 0% / 0% | 131 | follow_move->under (301-305 fit · 603-568 fwd*); pin_value->under (181-161 fit · 381-318 fwd*) |
| Wed 21:00 | MORE@UTM | total | over | +3.3 | 1-0 | 141.5 (-115) | 141.5 | 142 ($500) | 0% / 0% | 252 | pin_value->over (181-161 fit · 381-318 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 16:00 | HALL@DEP | moneyline | home **SPLIT** | +0 | 3-3 | -188 (-188) | -172 | -204 ($1,000) | 91% / 71% | 429 | follow_move->home (321-205 fit · 566-576 fwd*); money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*); pin_rlm->away (39-77 fit · 74-203 fwd*) |
| Wed 16:30 | AMER@LEH | moneyline | home **SPLIT** | +0 | 3-2 | 128 (+128) | 126 |  | 12% / 21% | 307 | follow_move->away (321-205 fit · 566-576 fwd*); money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 18:00 | USC@PUR | moneyline | home **SPLIT** | +0 | 3-3 | -138 (-138) | -113 |  | 36% / 10% | 545 | follow_move->home (321-205 fit · 566-576 fwd*); rlm_quiet->home (54-110 fit · 152-389 fwd*); money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 18:00 | TNTC@WOF | moneyline | away **SPLIT** | +0 | 4-2 | -600 (-600) | -465 | -540 ($1,000) | 97% / 100% | 171 | follow_move->away (321-205 fit · 566-576 fwd*); money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*); pin_value->home (18-55 fit · 27-67 fwd*) |
| Wed 19:30 | DUKE@GT | spread | away **SPLIT** | +0 | 2-2 | -20.5 (-102) | -19.5 | -20 ($1,000) | 0% / 0% | 217 | follow_move->away (250-266 fit · 486-471 fwd*); consensus_gap->home (86-75 fit · 114-105 fwd*); pin_value->home (163-150 fit · 324-285 fwd*); pin_move->away (195-216 fit · 394-380 fwd*) |
| Wed 21:00 | MORE@UTM | spread | away **SPLIT** | +0 | 2-2 | 9.5 (-102) | 11.5 | 10.5 ($1,000) | 0% / 0% | 252 | follow_move->away (250-266 fit · 486-471 fwd*); consensus_gap->home (86-75 fit · 114-105 fwd*); pin_value->home (163-150 fit · 324-285 fwd*); pin_move->away (195-216 fit · 394-380 fwd*) |
| Wed 21:00 | MORE@UTM | moneyline | home **SPLIT** | -4.1 | 4-3 | -490 (-490) | -710 | -581 ($1,000) | 86% / 99% | 252 | follow_move->away (321-205 fit · 566-576 fwd*); rlm_quiet->away (54-110 fit · 152-389 fwd*); money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*); pin_move->away (104-106 fit · 246-268 fwd*) |
| Wed 12:00 | TOL@MICH | spread | home | +0 | 2-0 | -23.5 (-110) | -22.5 | -24 ($1,000) | 0% / 0% | 186 | follow_move->home (250-266 fit · 486-471 fwd*); pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 12:00 | TOL@MICH | moneyline | home | +0 | 2-0 | -10000 (-10000) | -8000 |  | 97% / 97% | 186 | follow_move->home (321-205 fit · 566-576 fwd*); money_level->home (423-160 fit · 867-365 fwd*) |
| Wed 13:00 | CHAT@WCU | spread | home | +0 | 1-0 | -2.5 (-110) | -2.5 | -3 ($1,000) | 0% / 0% | 201 | pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 13:00 | CHAT@WCU | moneyline | away | +0 | 5-1 | 116 (+116) | 116 | 124 ($1,000) | 8% / 73% | 201 | money_delta->away (50-169 fit · 127-292 fwd*); money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*); pin_rlm->away (39-77 fit · 74-203 fwd*) |
| Wed 14:00 | STAN@ND | spread | home | +0 | 1-0 | -5.5 (-110) | -5.5 | -6 ($1,000) | 0% / 0% | 277 | pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 14:00 | STAN@ND | total | under | +0 | 1-0 | 140.5 (-110) | 142.5 | 140.5 ($500) | 0% / 0% | 277 | follow_move->under (301-305 fit · 603-568 fwd*) |
| Wed 14:00 | STAN@ND | moneyline | home | +0 | 4-0 | -220 (-220) | -220 | -249 ($1,000) | 95% / 98% | 277 | money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 14:00 | BU@L-MD | spread | home | +0 | 1-0 | 11.5 (-120) | 11.5 |  | 0% / 0% | 212 | consensus_gap->home (86-75 fit · 114-105 fwd*) |
| Wed 14:00 | BU@L-MD | moneyline | away | +0 | 3-0 | -650 (-650) | -650 |  | 95% / 98% | 212 | money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*) |
| Wed 14:00 | ARMY@HC | spread | away | +0 | 1-0 | -3.5 (-110) | -2.5 |  | 0% / 0% | 383 | follow_move->away (250-266 fit · 486-471 fwd*) |
| Wed 14:00 | ARMY@HC | moneyline | away | +0 | 5-1 | -160 (-160) | -138 |  | 89% / 90% | 383 | money_delta->home (50-169 fit · 127-292 fwd*); follow_move->away (321-205 fit · 566-576 fwd*); money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 14:00 | TEM@RICE | moneyline | home | +0 | 4-1 | 102 (+102) | 102 | 104 ($1,000) | 35% / 92% | 540 | money_delta->home (50-169 fit · 127-292 fwd*); money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 16:00 | CAL@UNC | spread | home | +0 | 1-0 | -5.5 (-106) | -4.5 | -5.5 ($1,000) | 0% / 0% | 318 | follow_move->home (250-266 fit · 486-471 fwd*) |
| Wed 16:00 | CAL@UNC | moneyline | home | +0 | 4-0 | -215 (-215) | -215 | -240 ($1,000) | 93% / 96% | 318 | money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 16:00 | HALL@DEP | spread | home | +0 | 2-0 | -4.5 (-110) | -3.5 | -5 ($1,000) | 0% / 0% | 429 | follow_move->home (250-266 fit · 486-471 fwd*); pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 16:00 | HALL@DEP | total | under | +0 | 3-0 | 129.5 (-110) | 129.5 | 129.5 ($500) | 32% / 73% | 429 | money_level->under (358-329 fit · 669-691 fwd*); sharp_gap->under (328-345 fit · 642-654 fwd*); money_moving->under (323-353 fit · 639-665 fwd*) |
| Wed 16:00 | ORE@OSU | spread | away | +0 | 1-0 | 9.5 (-110) | 10.5 | 9.5 ($1,000) | 0% / 0% | 378 | follow_move->away (250-266 fit · 486-471 fwd*) |
| Wed 16:00 | ORE@OSU | moneyline | away | +0 | 4-1 | 375 (+375) | 375 | 397 ($1,000) | 3% / 6% | 378 | money_delta->away (50-169 fit · 127-292 fwd*); money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); pin_rlm->away (39-77 fit · 74-203 fwd*) |
| Wed 16:00 | LAF@NAVY | moneyline | home | +0 | 4-1 | -110 (-110) | -115 |  | 54% / 71% | 277 | follow_move->away (321-205 fit · 566-576 fwd*); money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 16:30 | AMER@LEH | spread | home | +0 | 1-0 | 3.5 (-120) | 3.5 |  | 0% / 0% | 307 | consensus_gap->home (86-75 fit · 114-105 fwd*) |
| Wed 18:00 | SJU@PROV | spread | away | +0 | 1-1 | -4.5 (-102) | -3.5 | -3.5 ($1,000) | 0% / 0% | 651 | follow_move->away (250-266 fit · 486-471 fwd*); pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 18:00 | SJU@PROV | moneyline | away | +0 | 3-0 | -176 (-176) | -176 | -170 ($1,000) | 96% / 99% | 651 | money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*) |
| Wed 18:00 | USC@PUR | spread | home | +0 | 1-0 | -2.5 (-110) | -1.5 |  | 0% / 0% | 545 | follow_move->home (250-266 fit · 486-471 fwd*) |
| Wed 18:00 | ETSU@MER | moneyline | home | +0 | 2-0 | -108 (-108) | -104 |  | 0% / 0% | 232 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 18:00 | FUR@VMI | moneyline | away | +0 | 3-1 | -320 (-320) | -320 |  | 95% / 100% | 121 | money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 18:00 | TNTC@WOF | spread | away | +0 | 2-0 | -10.5 (-110) | -9.5 | -10.5 ($1,000) | 0% / 0% | 171 | follow_move->away (250-266 fit · 486-471 fwd*); pin_move->away (195-216 fit · 394-380 fwd*) |
| Wed 18:00 | NIU@YSU | moneyline | away | +0 | 1-0 | -115 (-115) | -115 | -112 ($1,000) | 0% / 0% | 161 | consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | URI@JOES | spread | home | +0 | 1-0 | -6.5 (-110) | -5.5 |  | 0% / 0% | 191 | follow_move->home (250-266 fit · 486-471 fwd*) |
| Wed 19:00 | URI@JOES | total | under | +0 | 1-0 | 142.5 (-110) | 144.5 |  | 0% / 0% | 191 | follow_move->under (301-305 fit · 603-568 fwd*) |
| Wed 19:00 | URI@JOES | moneyline | home | +0 | 1-1 | -275 (-275) | -245 |  | 0% / 0% | 191 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | DAV@DUQ | spread | home | +0 | 2-0 | 3.5 (-120) | 3.5 | 3 ($1,000) | 0% / 0% | 469 | consensus_gap->home (86-75 fit · 114-105 fwd*); pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 19:00 | DAV@DUQ | moneyline | away | +0 | 1-0 | -150 (-150) | -150 | -158 ($1,000) | 0% / 0% | 469 | consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | SLU@FOR | moneyline | home | +0 | 1-1 | 188 (+188) | 205 | 203 ($1,000) | 0% / 0% | 232 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | LAS@DAY | spread | home | +0 | 1-0 | -10.5 (-120) | -10.5 | -11 ($1,000) | 0% / 0% | 121 | pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 19:00 | LAS@DAY | moneyline | away | +0 | 3-1 | 480 (+480) | 470 | 469 ($1,000) | 5% / 13% | 121 | money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); pin_rlm->away (39-77 fit · 74-203 fwd*) |
| Wed 19:00 | MILW@DET | spread | away | +0 | 1-1 | -4.5 (-106) | -3.5 |  | 0% / 0% | 252 | follow_move->away (250-266 fit · 486-471 fwd*); consensus_gap->home (86-75 fit · 114-105 fwd*) |
| Wed 19:00 | MILW@DET | moneyline | away | +0 | 1-1 | -188 (-188) | -167 |  | 0% / 0% | 252 | follow_move->away (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | RMU@PFW | spread | away | +0 | 1-0 | 1.5 (-102) | 2.5 |  | 0% / 0% | 146 | follow_move->away (250-266 fit · 486-471 fwd*) |
| Wed 19:00 | RMU@PFW | moneyline | away | +0 | 2-0 | 108 (+108) | 108 |  | 0% / 0% | 146 | follow_move->away (321-205 fit · 566-576 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | IUIN@NKU | total | under | +0 | 1-0 | 159.5 (-110) | 162.5 | 159.5 ($500) | 0% / 0% | 232 | follow_move->under (301-305 fit · 603-568 fwd*) |
| Wed 19:00 | IUIN@NKU | moneyline | home | +0 | 2-0 | -140 (-140) | -137 | -149 ($1,000) | 0% / 0% | 232 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | COLG@BUCK | total | over | +0 | 1-0 | 138.5 (-115) | 137.5 |  | 0% / 0% | 368 | follow_move->over (301-305 fit · 603-568 fwd*) |
| Wed 19:00 | COLG@BUCK | moneyline | home | +0 | 1-1 | 126 (+126) | 142 |  | 0% / 0% | 368 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | CIT@UNCG | total | over | +0 | 1-0 | 141.5 (-110) | 139.5 |  | 0% / 0% | 80 | follow_move->over (301-305 fit · 603-568 fwd*) |
| Wed 19:00 | CIT@UNCG | moneyline | away | +0 | 1-1 | 215 (+215) | 228 |  | 0% / 0% | 80 | follow_move->away (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | WRST@CLEV | spread | away | +0 | 1-0 | -10.5 (-110) | -10.5 | -11 ($1,000) | 0% / 0% | 378 | pin_value->away (163-150 fit · 324-285 fwd*) |
| Wed 19:00 | WRST@CLEV | total | over | +0 | 1-0 | 149.5 (-110) | 148.5 | 149.5 ($500) | 0% / 0% | 378 | follow_move->over (301-305 fit · 603-568 fwd*) |
| Wed 19:00 | WRST@CLEV | moneyline | away | +0 | 4-0 | -580 (-580) | -580 | -634 ($1,000) | 92% / 100% | 378 | money_level->away (423-160 fit · 867-365 fwd*); sharp_gap->away (206-331 fit · 494-647 fwd*); money_moving->away (214-321 fit · 499-637 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | GB@OAK | moneyline | home | +0 | 2-0 | -152 (-152) | -141 |  | 0% / 0% | 232 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 19:00 | RICH@GMU | moneyline | home | +0 | 4-1 | -385 (-385) | -384 | -419 ($1,000) | 99% / 100% | 176 | follow_move->home (321-205 fit · 566-576 fwd*); money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 19:30 | DUKE@GT | moneyline | home | +0 | 4-0 | 1400 (+1400) | 1400 |  | 7% / 53% | 217 | money_level->home (423-160 fit · 867-365 fwd*); sharp_gap->home (206-331 fit · 494-647 fwd*); money_moving->home (214-321 fit · 499-637 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 19:30 | TULN@UAB | spread | away | +0 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 161 | follow_move->away (250-266 fit · 486-471 fwd*) |
| Wed 19:30 | TULN@UAB | total | over | +0 | 1-0 | 151.5 (-115) | 150.5 |  | 0% / 0% | 161 | follow_move->over (301-305 fit · 603-568 fwd*) |
| Wed 19:30 | TULN@UAB | moneyline | away | +0 | 1-0 | 172 (+172) | 183 |  | 0% / 0% | 161 | follow_move->away (321-205 fit · 566-576 fwd*) |
| Wed 20:00 | LOU@VT | moneyline | away | +0 | 1-0 | -118 (-118) | -118 | -118 ($1,000) | 0% / 0% | 262 | consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 20:00 | XAV@GTWN | spread | home | +0 | 1-0 | 2.5 (-110) | 2.5 | 2.5 ($1,000) | 0% / 0% | 242 | pin_move->home (195-216 fit · 394-380 fwd*) |
| Wed 20:00 | XAV@GTWN | total | under | +0 | 1-1 | 159.5 (-110) | 162.5 | 159.5 ($500) | 0% / 0% | 242 | follow_move->under (301-305 fit · 603-568 fwd*); pin_move->over (202-195 fit · 420-382 fwd*) |
| Wed 20:00 | CSU@WIS | spread | home | +0 | 2-0 | -10.5 (-110) | -9.5 | -10.5 ($1,000) | 0% / 0% | 206 | follow_move->home (250-266 fit · 486-471 fwd*); pin_move->home (195-216 fit · 394-380 fwd*) |
| Wed 20:00 | VCU@SBON | spread | home | +0 | 1-0 | 6.5 (-114) | 7.5 |  | 0% / 0% | 196 | follow_move->home (250-266 fit · 486-471 fwd*) |
| Wed 20:00 | VCU@SBON | moneyline | home | +0 | 1-1 | 215 (+215) | 240 |  | 0% / 0% | 196 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 20:00 | GW@L-IL | spread | away | +0 | 1-0 | -4.5 (-102) | -3.5 |  | 0% / 0% | 141 | follow_move->away (250-266 fit · 486-471 fwd*) |
| Wed 20:00 | GW@L-IL | moneyline | away | +0 | 1-1 | -176 (-176) | -160 |  | 0% / 0% | 141 | follow_move->away (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 20:00 | USF@TLSA | spread | home | +0 | 1-0 | -3.5 (-120) | -3.5 | -4 ($1,000) | 0% / 0% | 151 | pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 20:00 | STET@UALR | moneyline | home | +0 | 1-0 | -300 (-300) | -300 |  | 0% / 0% | 348 | consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 21:00 | LINW@SIUE | spread | home | +0 | 2-1 | -5.5 (-120) | -6.5 | -6 ($1,000) | 0% / 0% | 131 | follow_move->away (250-266 fit · 486-471 fwd*); consensus_gap->home (86-75 fit · 114-105 fwd*); pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 21:00 | LINW@SIUE | moneyline | home | +0 | 2-0 | -240 (-240) | -229 | -253 ($1,000) | 0% / 0% | 131 | follow_move->home (321-205 fit · 566-576 fwd*); consensus_gap->home (141-279 fit · 333-278 fwd*) |
| Wed 21:30 | ECU@MEM | spread | away | +0 | 1-1 | 18.5 (-102) | 19.5 | 19 ($1,000) | 0% / 0% | 111 | follow_move->away (250-266 fit · 486-471 fwd*); pin_value->home (163-150 fit · 324-285 fwd*) |
| Wed 21:30 | ECU@MEM | moneyline | away | +0 | 1-0 | 1280 (+1280) | 1400 |  | 0% / 0% | 111 | consensus_gap->away (141-279 fit · 333-278 fwd*) |
| Wed 14:00 | ARMY@HC | total | over | -2.4 | 4-1 | 142.5 (-110) | 141.5 |  | 87% / 94% | 383 | money_delta->under (147-135 fit · 262-228 fwd*); follow_move->over (301-305 fit · 603-568 fwd*); money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*) |
| Wed 14:00 | NHC@NEB | total | over | -2.4 | 4-1 | 141.5 (-110) | 136.5 |  | 82% / 83% | 186 | money_delta->under (147-135 fit · 262-228 fwd*); follow_move->over (301-305 fit · 603-568 fwd*); money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*) |
| Wed 16:00 | ORE@OSU | total | over | -3.3 | 4-1 | 158.5 (-110) | 157.5 | 158 ($500) | 69% / 71% | 378 | follow_move->over (301-305 fit · 603-568 fwd*); money_level->over (358-329 fit · 669-691 fwd*); sharp_gap->over (328-345 fit · 642-654 fwd*); money_moving->over (323-353 fit · 639-665 fwd*); pin_value->under (181-161 fit · 381-318 fwd*) |
| Wed 18:00 | NIU@YSU | total | over | -3.3 | 1-1 | 144.5 (-110) | 142.5 | 144 ($500) | 0% / 0% | 161 | follow_move->over (301-305 fit · 603-568 fwd*); pin_value->under (181-161 fit · 381-318 fwd*) |
| Wed 19:00 | DAV@DUQ | total | over | -3.3 | 2-1 | 136.5 (-110) | 134.5 | 136 ($500) | 0% / 0% | 469 | follow_move->over (301-305 fit · 603-568 fwd*); pin_value->under (181-161 fit · 381-318 fwd*); pin_move->over (202-195 fit · 420-382 fwd*) |
| Wed 19:30 | DUKE@GT | total | under | -3.3 | 1-1 | 154.5 (-110) | 155.5 | 155 ($500) | 0% / 0% | 217 | follow_move->under (301-305 fit · 603-568 fwd*); pin_value->over (181-161 fit · 381-318 fwd*) |

