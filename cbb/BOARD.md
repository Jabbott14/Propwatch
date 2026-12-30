# CBB board

Generated 2026-12-30 07:22 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | CHAT@WCU | moneyline | away | Pinnacle | 123 -> 124 | — | 116 | 11% | 5.45 | 141-167 fit · 270-350 fwd |
| PINNACLE moved vs public | HALL@DEP | moneyline | away | Pinnacle | 171 -> 172 | — | 162 | 8% | 1.25 | 141-167 fit · 270-350 fwd |
| PINNACLE moved vs public | LAS@DAY | moneyline | away | Pinnacle | 466 -> 469 | — | 480 | 4% | 1.5 | 141-167 fit · 270-350 fwd |
| PINNACLE moved vs public | ORE@OSU | moneyline | away | Pinnacle | 395 -> 398 | — | 375 | 3% | 2.33 | 141-167 fit · 270-350 fwd |
| FanDuel moved vs public | CIT@UNCG | moneyline | away | FanDuel | 228 -> 215 |  | 215 | 1% | 2.0 | 203-228 fit · 374-505 fwd |
| FanDuel moved vs public | DUKE@GT | total | under | FanDuel | 155.5 -> 154.5 | — | 154.5 | 16% | 1.25 | 203-228 fit · 374-505 fwd |
| FanDuel moved vs public | TOL@MICH | spread | home | FanDuel | -22.5 -> -23.5 | — | -23.5 | 44% | 1.73 | 203-228 fit · 374-505 fwd |
| FanDuel moved vs public | VCU@SBON | moneyline | home | FanDuel | 240 -> 215 |  | 215 | 13% | 5.38 | 203-228 fit · 374-505 fwd |
| FanDuel moved vs public | XAV@GTWN | total | under | FanDuel | 162.5 -> 158.5 | **+1** | 158.5 | 16% | 1.5 | 203-228 fit · 374-505 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 21:00 | MORE@UTM | moneyline | away **SPLIT** | +4.7 | 3-3 | 385 (+385) | 520 | 448 ($1,000) | 9% / 4% | 338 | follow_move->away (321-205 fit · 566-580 fwd*); rlm_quiet->away (54-110 fit · 152-391 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*); pin_move->away (104-106 fit · 247-270 fwd*) |
| Wed 14:00 | TEM@RICE | total | over **SPLIT** | +3.4 | 3-2 | 151.5 (-115) | 150.5 | 152 ($500) | 67% / 59% | 716 | follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*); pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 16:30 | AMER@LEH | total | under **SPLIT** | +2.3 | 3-2 | 141.5 (-110) | 140.5 |  | 8% / 9% | 393 | money_delta->under (147-135 fit · 264-230 fwd*); follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*) |
| Wed 16:00 | ORE@OSU | total | over **SPLIT** | +1.1 | 4-3 | 158.5 (-110) | 157.5 | 159.5 ($500) | 68% / 65% | 565 | money_delta->under (147-135 fit · 264-230 fwd*); follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*); pin_value->over (181-161 fit · 383-319 fwd*); pin_move->over (202-195 fit · 422-385 fwd*) |
| Wed 20:00 | CSU@WIS | total | over | +7.3 | 2-0 | 148.5 (-115) | 148.5 | 149 ($500) | 0% / 0% | 257 | consensus_gap->over (107-102 fit · 168-137 fwd*); pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 20:00 | XAV@GTWN | moneyline | home | +4.7 | 2-1 | 112 (+112) | 114 | 112 ($1,000) | 0% / 0% | 297 | follow_move->home (321-205 fit · 566-580 fwd*); consensus_gap->away (141-279 fit · 336-279 fwd*); pin_move->home (104-106 fit · 247-270 fwd*) |
| Wed 20:00 | CSU@WIS | moneyline | home | +4.7 | 5-0 | -580 (-580) | -465 | -592 ($1,000) | 96% / 97% | 297 | follow_move->home (321-205 fit · 566-580 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*); pin_move->home (104-106 fit · 247-270 fwd*) |
| Wed 20:00 | USF@TLSA | moneyline | away | +4.7 | 2-0 | 146 (+146) | 146 | 141 ($1,000) | 0% / 0% | 191 | consensus_gap->away (141-279 fit · 336-279 fwd*); pin_move->away (104-106 fit · 247-270 fwd*) |
| Wed 19:00 | MILW@DET | total | under | +3.9 | 1-0 | 152.5 (-110) | 152.5 |  | 0% / 0% | 287 | consensus_gap->under (107-102 fit · 168-137 fwd*) |
| Wed 13:00 | CHAT@WCU | total | over | +3.4 | 4-0 | 147.5 (-110) | 147.5 | 148 ($500) | 78% / 81% | 307 | money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*); pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 16:00 | CAL@UNC | total | over | +3.4 | 6-0 | 154.5 (-115) | 153.5 | 155 ($500) | 67% / 81% | 499 | follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*); pin_value->over (181-161 fit · 383-319 fwd*); pin_move->over (202-195 fit · 422-385 fwd*) |
| Wed 18:00 | NIU@YSU | total | over | +3.4 | 4-0 | 144.5 (-110) | 142.5 | 145 ($500) | 88% / 88% | 212 | follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); pin_value->over (181-161 fit · 383-319 fwd*); pin_move->over (202-195 fit · 422-385 fwd*) |
| Wed 21:00 | LINW@SIUE | total | under | +3.4 | 2-0 | 138.5 (-110) | 139.5 | 138 ($500) | 0% / 0% | 151 | follow_move->under (301-305 fit · 604-572 fwd*); pin_value->under (181-161 fit · 383-319 fwd*) |
| Wed 21:00 | MORE@UTM | total | over | +3.4 | 1-0 | 141.5 (-110) | 141.5 | 142 ($500) | 0% / 0% | 323 | pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 14:00 | BU@L-MD | total | under | +2.3 | 3-1 | 140.5 (-105) | 140.5 |  | 9% / 28% | 262 | money_delta->under (147-135 fit · 264-230 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*) |
| Wed 20:00 | XAV@GTWN | total | under | +1.2 | 5-1 | 158.5 (-110) | 162.5 | 158.5 ($500) **retraced +1** | 16% / 24% | 393 | follow_move->under (301-305 fit · 604-572 fwd*); rlm_ratio->under (122-104 fit · 207-185 fwd*); rlm_quiet->under (88-108 fit · 254-248 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 12:00 | TOL@MICH | moneyline | away **SPLIT** | +0 | 3-2 | 2200 (+2200) | 2000 |  | 4% / 48% | 338 | money_delta->away (50-169 fit · 129-293 fwd*); follow_move->home (321-205 fit · 566-580 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*) |
| Wed 14:00 | STAN@ND | total | over **SPLIT** | +0 | 3-2 | 140.5 (-110) | 142.5 | 140.5 ($500) | 84% / 85% | 474 | follow_move->under (301-305 fit · 604-572 fwd*); rlm_quiet->under (88-108 fit · 254-248 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 16:00 | HALL@DEP | moneyline | away **SPLIT** | +0 | 3-2 | 162 (+162) | 142 | 172 ($1,000) | 8% / 10% | 651 | follow_move->home (321-205 fit · 566-580 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); pin_rlm->away (39-77 fit · 75-203 fwd*) |
| Wed 16:00 | LAF@NAVY | moneyline | away **SPLIT** | +0 | 3-3 | -108 (-108) | -104 |  | 40% / 36% | 338 | money_delta->away (50-169 fit · 129-293 fwd*); follow_move->away (321-205 fit · 566-580 fwd*); rlm_quiet->away (54-110 fit · 152-391 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 16:30 | AMER@LEH | moneyline | home **SPLIT** | +0 | 3-2 | 128 (+128) | 126 |  | 13% / 24% | 368 | follow_move->away (321-205 fit · 566-580 fwd*); money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 18:00 | USC@PUR | moneyline | home **SPLIT** | +0 | 3-3 | -138 (-138) | -113 |  | 46% / 17% | 878 | money_delta->home (50-169 fit · 129-293 fwd*); follow_move->home (321-205 fit · 566-580 fwd*); money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 19:00 | URI@JOES | total | over **SPLIT** | +0 | 3-2 | 142.5 (-110) | 144.5 |  | 95% / 98% | 237 | follow_move->under (301-305 fit · 604-572 fwd*); rlm_quiet->under (88-108 fit · 254-248 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 19:00 | SLU@FOR | moneyline | away **SPLIT** | +0 | 3-2 | -225 (-225) | -250 | -236 ($1,000) | 96% / 99% | 313 | follow_move->home (321-205 fit · 566-580 fwd*); rlm_quiet->home (54-110 fit · 152-391 fwd*); money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*) |
| Wed 19:30 | TULN@UAB | moneyline | home **SPLIT** | +0 | 3-2 | -210 (-210) | -224 |  | 94% / 95% | 212 | follow_move->away (321-205 fit · 566-580 fwd*); rlm_quiet->away (54-110 fit · 152-391 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 21:00 | MORE@UTM | spread | away **SPLIT** | +0 | 2-2 | 9.5 (-102) | 11.5 | 10 ($1,000) | 0% / 0% | 323 | follow_move->away (250-266 fit · 490-474 fwd*); consensus_gap->home (86-75 fit · 115-105 fwd*); pin_value->home (163-150 fit · 326-285 fwd*); pin_move->away (195-216 fit · 398-382 fwd*) |
| Wed 19:00 | SLU@FOR | total | over **SPLIT** | -1.1 | 5-2 | 155.5 (-110) | 154.5 | 155 ($500) | 23% / 24% | 313 | money_delta->over (147-135 fit · 264-230 fwd*); follow_move->over (301-305 fit · 604-572 fwd*); rlm_quiet->over (88-108 fit · 254-248 fwd*); money_level->under (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*); pin_value->under (181-161 fit · 383-319 fwd*) |
| Wed 19:00 | LAS@DAY | total | under **SPLIT** | -1.1 | 3-3 | 142.5 (-110) | 141.5 | 143 ($500) | 5% / 20% | 151 | money_delta->under (147-135 fit · 264-230 fwd*); follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*); pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 19:30 | DUKE@GT | total | under **SPLIT** | -2.2 | 5-2 | 154.5 (-110) | 155.5 | 155 ($500) | 16% / 20% | 292 | follow_move->under (301-305 fit · 604-572 fwd*); rlm_ratio->under (122-104 fit · 207-185 fwd*); rlm_quiet->under (88-108 fit · 254-248 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*); pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 12:00 | TOL@MICH | total | under **SPLIT** | -5 | 4-3 | 165.5 (-105) | 164.5 | 166 ($500) | 38% / 56% | 277 | money_delta->under (147-135 fit · 264-230 fwd*); follow_move->over (301-305 fit · 604-572 fwd*); money_level->under (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*); pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 12:00 | TOL@MICH | spread | home | +0 | 6-0 | -23.5 (-110) | -22.5 | -24 ($1,000) | 44% / 76% | 338 | follow_move->home (250-266 fit · 490-474 fwd*); rlm_ratio->home (42-44 fit · 70-67 fwd*); money_level->home (320-335 fit · 639-598 fwd*); sharp_gap->home (329-318 fit · 601-614 fwd*); money_moving->home (326-321 fit · 605-610 fwd*); pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 13:00 | CHAT@WCU | spread | home | +0 | 1-0 | -2.5 (-110) | -2.5 | -3 ($1,000) | 0% / 0% | 272 | pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 13:00 | CHAT@WCU | moneyline | away | +0 | 5-0 | 116 (+116) | 116 | 124 ($1,000) | 11% / 60% | 307 | money_delta->away (50-169 fit · 129-293 fwd*); money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); pin_rlm->away (39-77 fit · 75-203 fwd*) |
| Wed 14:00 | STAN@ND | spread | home | +0 | 1-0 | -5.5 (-110) | -5.5 | -6 ($1,000) | 0% / 0% | 363 | pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 14:00 | STAN@ND | moneyline | home | +0 | 3-0 | -220 (-220) | -220 | -241 ($1,000) | 94% / 96% | 474 | money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 14:00 | BU@L-MD | moneyline | home | +0 | 3-1 | 470 (+470) | 470 |  | 4% / 17% | 262 | money_delta->home (50-169 fit · 129-293 fwd*); money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 14:00 | ARMY@HC | spread | away | +0 | 1-0 | -3.5 (-110) | -2.5 |  | 0% / 0% | 444 | follow_move->away (250-266 fit · 490-474 fwd*) |
| Wed 14:00 | ARMY@HC | moneyline | away | +0 | 5-0 | -160 (-160) | -138 |  | 88% / 97% | 444 | follow_move->away (321-205 fit · 566-580 fwd*); money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); consensus_gap->away (141-279 fit · 336-279 fwd*) |
| Wed 14:00 | NHC@NEB | spread | home | +0 | 1-0 | -37.5 (-120) | -37.5 |  | 0% / 0% | 227 | consensus_gap->home (86-75 fit · 115-105 fwd*) |
| Wed 14:00 | NHC@NEB | total | over | +0 | 4-0 | 140.5 (-110) | 136.5 |  | 86% / 95% | 267 | follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 14:00 | TEM@RICE | moneyline | home | +0 | 4-0 | 102 (+102) | 102 | 104 ($1,000) | 35% / 83% | 716 | money_delta->home (50-169 fit · 129-293 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 16:00 | CAL@UNC | spread | home | +0 | 1-0 | -5.5 (-106) | -4.5 | -5.5 ($1,000) | 0% / 0% | 449 | follow_move->home (250-266 fit · 490-474 fwd*) |
| Wed 16:00 | CAL@UNC | moneyline | home | +0 | 4-0 | -215 (-215) | -215 | -240 ($1,000) | 92% / 97% | 449 | money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 16:00 | HALL@DEP | spread | home | +0 | 2-0 | -4.5 (-114) | -3.5 | -5 ($1,000) | 0% / 0% | 585 | follow_move->home (250-266 fit · 490-474 fwd*); pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 16:00 | HALL@DEP | total | under | +0 | 3-0 | 129.5 (-110) | 129.5 | 129.5 ($500) | 20% / 70% | 651 | money_level->under (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*) |
| Wed 16:00 | ORE@OSU | spread | away | +0 | 1-0 | 9.5 (-110) | 10.5 | 9.5 ($1,000) | 0% / 0% | 520 | follow_move->away (250-266 fit · 490-474 fwd*) |
| Wed 16:00 | ORE@OSU | moneyline | away | +0 | 4-1 | 375 (+375) | 375 | 398 ($1,000) | 3% / 7% | 565 | money_delta->away (50-169 fit · 129-293 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); pin_rlm->away (39-77 fit · 75-203 fwd*) |
| Wed 16:00 | LAF@NAVY | spread | away | +0 | 1-0 | 1.5 (-122) | 1.5 |  | 0% / 0% | 292 | consensus_gap->away (86-75 fit · 115-105 fwd*) |
| Wed 16:30 | AMER@LEH | spread | home | +0 | 1-0 | 3.5 (-120) | 3.5 |  | 0% / 0% | 368 | consensus_gap->home (86-75 fit · 115-105 fwd*) |
| Wed 18:00 | SJU@PROV | spread | home | +0 | 2-1 | 4.5 (-120) | 3.5 | 3.5 ($1,000) | 0% / 0% | 903 | follow_move->away (250-266 fit · 490-474 fwd*); consensus_gap->home (86-75 fit · 115-105 fwd*); pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 18:00 | USC@PUR | spread | home | +0 | 1-0 | -2.5 (-110) | -1.5 |  | 0% / 0% | 762 | follow_move->home (250-266 fit · 490-474 fwd*) |
| Wed 18:00 | USC@PUR | total | over | +0 | 3-0 | 144.5 (-110) | 144.5 |  | 90% / 91% | 878 | money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 18:00 | ETSU@MER | total | over | +0 | 3-0 | 153.5 (-110) | 153.5 |  | 74% / 77% | 302 | money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 18:00 | ETSU@MER | moneyline | home | +0 | 2-0 | -108 (-108) | -104 |  | 0% / 0% | 262 | follow_move->home (321-205 fit · 566-580 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 18:00 | FUR@VMI | total | over | +0 | 3-0 | 152.5 (-115) | 152.5 |  | 78% / 85% | 166 | money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 18:00 | FUR@VMI | moneyline | away | +0 | 3-0 | -320 (-320) | -320 |  | 97% / 99% | 166 | money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*) |
| Wed 18:00 | TNTC@WOF | spread | away | +0 | 2-0 | -10.5 (-110) | -9.5 | -10.5 ($1,000) | 0% / 0% | 191 | follow_move->away (250-266 fit · 490-474 fwd*); pin_move->away (195-216 fit · 398-382 fwd*) |
| Wed 18:00 | TNTC@WOF | moneyline | away | +0 | 4-1 | -610 (-610) | -465 | -540 ($1,000) | 98% / 99% | 227 | follow_move->away (321-205 fit · 566-580 fwd*); money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); pin_value->home (18-55 fit · 27-67 fwd*) |
| Wed 18:00 | NIU@YSU | moneyline | away | +0 | 1-0 | -115 (-115) | -115 | -112 ($1,000) | 0% / 0% | 191 | consensus_gap->away (141-279 fit · 336-279 fwd*) |
| Wed 19:00 | URI@JOES | spread | home | +0 | 1-0 | -6.5 (-110) | -5.5 |  | 0% / 0% | 206 | follow_move->home (250-266 fit · 490-474 fwd*) |
| Wed 19:00 | URI@JOES | moneyline | home | +0 | 4-0 | -275 (-275) | -245 |  | 96% / 100% | 237 | follow_move->home (321-205 fit · 566-580 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 19:00 | DAV@DUQ | spread | home | +0 | 2-0 | 3.5 (-120) | 3.5 | 3 ($1,000) | 0% / 0% | 520 | consensus_gap->home (86-75 fit · 115-105 fwd*); pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 19:00 | DAV@DUQ | moneyline | away | +0 | 1-0 | -150 (-150) | -150 | -158 ($1,000) | 0% / 0% | 520 | consensus_gap->away (141-279 fit · 336-279 fwd*) |
| Wed 19:00 | LAS@DAY | spread | home | +0 | 1-0 | -10.5 (-120) | -10.5 | -11 ($1,000) | 0% / 0% | 126 | pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 19:00 | LAS@DAY | moneyline | away | +0 | 3-1 | 480 (+480) | 470 | 469 ($1,000) | 4% / 6% | 151 | money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); pin_rlm->away (39-77 fit · 75-203 fwd*) |
| Wed 19:00 | MILW@DET | spread | away | +0 | 1-1 | -4.5 (-106) | -3.5 |  | 0% / 0% | 287 | follow_move->away (250-266 fit · 490-474 fwd*); consensus_gap->home (86-75 fit · 115-105 fwd*) |
| Wed 19:00 | MILW@DET | moneyline | home | +0 | 3-1 | 155 (+155) | 138 |  | 15% / 71% | 292 | follow_move->away (321-205 fit · 566-580 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 19:00 | RMU@PFW | spread | away | +0 | 1-0 | 1.5 (-110) | 2.5 |  | 0% / 0% | 166 | follow_move->away (250-266 fit · 490-474 fwd*) |
| Wed 19:00 | RMU@PFW | total | over | +0 | 3-0 | 135.5 (-110) | 135.5 |  | 97% / 98% | 181 | money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 19:00 | RMU@PFW | moneyline | away | +0 | 2-0 | 102 (+102) | 108 |  | 0% / 0% | 166 | follow_move->away (321-205 fit · 566-580 fwd*); consensus_gap->away (141-279 fit · 336-279 fwd*) |
| Wed 19:00 | IUIN@NKU | total | under | +0 | 4-1 | 159.5 (-110) | 162.5 | 159.5 ($500) | 31% / 32% | 297 | follow_move->under (301-305 fit · 604-572 fwd*); rlm_quiet->under (88-108 fit · 254-248 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*) |
| Wed 19:00 | IUIN@NKU | moneyline | home | +0 | 1-0 | -140 (-140) | -137 | -149 ($1,000) | 0% / 0% | 247 | follow_move->home (321-205 fit · 566-580 fwd*) |
| Wed 19:00 | COLG@BUCK | total | over | +0 | 4-0 | 138.5 (-115) | 137.5 |  | 90% / 92% | 434 | follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 19:00 | COLG@BUCK | moneyline | home | +0 | 1-1 | 126 (+126) | 142 |  | 0% / 0% | 403 | follow_move->home (321-205 fit · 566-580 fwd*); consensus_gap->away (141-279 fit · 336-279 fwd*) |
| Wed 19:00 | CIT@UNCG | total | over | +0 | 1-0 | 141.5 (-110) | 139.5 |  | 0% / 0% | 80 | follow_move->over (301-305 fit · 604-572 fwd*) |
| Wed 19:00 | CIT@UNCG | moneyline | away | +0 | 5-1 | 215 (+215) | 228 |  | 1% / 2% | 95 | follow_move->away (321-205 fit · 566-580 fwd*); rlm_ratio->away (39-80 fit · 97-253 fwd*); rlm_quiet->away (54-110 fit · 152-391 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*) |
| Wed 19:00 | WRST@CLEV | spread | away | +0 | 1-0 | -10.5 (-110) | -10.5 | -11 ($1,000) | 0% / 0% | 429 | pin_value->away (163-150 fit · 326-285 fwd*) |
| Wed 19:00 | WRST@CLEV | total | over | +0 | 1-0 | 149.5 (-110) | 148.5 | 149.5 ($500) | 0% / 0% | 429 | follow_move->over (301-305 fit · 604-572 fwd*) |
| Wed 19:00 | WRST@CLEV | moneyline | away | +0 | 3-0 | -580 (-580) | -580 | -675 ($1,000) | 95% / 99% | 449 | money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*) |
| Wed 19:00 | GB@OAK | spread | home | +0 | 1-0 | -2.5 (-120) | -2.5 |  | 0% / 0% | 252 | consensus_gap->home (86-75 fit · 115-105 fwd*) |
| Wed 19:00 | GB@OAK | total | over | +0 | 3-0 | 149.5 (-110) | 149.5 |  | 88% / 89% | 292 | money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 19:00 | GB@OAK | moneyline | home | +0 | 2-0 | -152 (-152) | -141 |  | 0% / 0% | 252 | follow_move->home (321-205 fit · 566-580 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 19:00 | RICH@GMU | total | over | +0 | 3-0 | 144.5 (-110) | 144.5 | 144.5 ($500) | 96% / 97% | 227 | money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 19:00 | RICH@GMU | moneyline | home | +0 | 5-0 | -385 (-385) | -384 | -419 ($1,000) | 99% / 100% | 212 | follow_move->home (321-205 fit · 566-580 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 19:30 | DUKE@GT | spread | away | +0 | 2-1 | -20.5 (-110) | -19.5 | -20 ($1,000) | 0% / 0% | 292 | follow_move->away (250-266 fit · 490-474 fwd*); pin_value->home (163-150 fit · 326-285 fwd*); pin_move->away (195-216 fit · 398-382 fwd*) |
| Wed 19:30 | DUKE@GT | moneyline | home | +0 | 3-0 | 1400 (+1400) | 1400 |  | 5% / 50% | 292 | sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 19:30 | TULN@UAB | spread | away | +0 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 186 | follow_move->away (250-266 fit · 490-474 fwd*) |
| Wed 19:30 | TULN@UAB | total | over | +0 | 1-0 | 151.5 (-115) | 150.5 |  | 0% / 0% | 186 | follow_move->over (301-305 fit · 604-572 fwd*) |
| Wed 20:00 | LOU@VT | moneyline | away | +0 | 1-1 | -126 (-126) | -118 | -120 ($1,000) | 0% / 0% | 373 | follow_move->away (321-205 fit · 566-580 fwd*); consensus_gap->home (141-279 fit · 336-279 fwd*) |
| Wed 20:00 | XAV@GTWN | spread | home | +0 | 1-0 | 2.5 (-120) | 2.5 | 2.5 ($1,000) | 0% / 0% | 297 | pin_move->home (195-216 fit · 398-382 fwd*) |
| Wed 20:00 | CSU@WIS | spread | home | +0 | 2-0 | -10.5 (-110) | -9.5 | -10.5 ($1,000) | 0% / 0% | 257 | follow_move->home (250-266 fit · 490-474 fwd*); pin_move->home (195-216 fit · 398-382 fwd*) |
| Wed 20:00 | VCU@SBON | spread | home | +0 | 1-0 | 6.5 (-114) | 7.5 |  | 0% / 0% | 252 | follow_move->home (250-266 fit · 490-474 fwd*) |
| Wed 20:00 | VCU@SBON | moneyline | home | +0 | 5-0 | 215 (+215) | 240 |  | 13% / 70% | 297 | follow_move->home (321-205 fit · 566-580 fwd*); rlm_ratio->home (39-80 fit · 97-253 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 20:00 | GW@L-IL | spread | away | +0 | 1-0 | -4.5 (-102) | -3.5 |  | 0% / 0% | 196 | follow_move->away (250-266 fit · 490-474 fwd*) |
| Wed 20:00 | GW@L-IL | moneyline | away | +0 | 2-0 | -176 (-176) | -160 |  | 0% / 0% | 196 | follow_move->away (321-205 fit · 566-580 fwd*); consensus_gap->away (141-279 fit · 336-279 fwd*) |
| Wed 20:00 | USF@TLSA | spread | home | +0 | 1-0 | -3.5 (-120) | -3.5 | -4 ($1,000) | 0% / 0% | 191 | pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 20:00 | USF@TLSA | total | over | +0 | 1-0 | 156.5 (-110) | 156.5 | 156.5 ($500) | 91% / 91% | 232 | money_level->over (358-329 fit · 672-695 fwd*) |
| Wed 20:00 | STET@UALR | total | under | +0 | 1-0 | 156.5 (-110) | 157.5 |  | 0% / 0% | 373 | follow_move->under (301-305 fit · 604-572 fwd*) |
| Wed 20:00 | STET@UALR | moneyline | home | +0 | 3-0 | -300 (-300) | -300 |  | 98% / 99% | 403 | money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 21:00 | LINW@SIUE | spread | home | +0 | 2-1 | -5.5 (-120) | -6.5 | -6 ($1,000) | 0% / 0% | 151 | follow_move->away (250-266 fit · 490-474 fwd*); consensus_gap->home (86-75 fit · 115-105 fwd*); pin_value->home (163-150 fit · 326-285 fwd*) |
| Wed 21:00 | LINW@SIUE | moneyline | home | +0 | 4-0 | -240 (-240) | -229 | -253 ($1,000) | 97% / 98% | 166 | follow_move->home (321-205 fit · 566-580 fwd*); money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->home (206-331 fit · 498-650 fwd*); money_moving->home (214-321 fit · 503-640 fwd*) |
| Wed 21:30 | ECU@MEM | spread | away | +0 | 2-0 | 18.5 (-102) | 19.5 | 18.5 ($1,000) | 0% / 0% | 146 | follow_move->away (250-266 fit · 490-474 fwd*); pin_move->away (195-216 fit · 398-382 fwd*) |
| Wed 21:30 | ECU@MEM | moneyline | away | +0 | 2-1 | 1280 (+1280) | 1400 |  | 1% / 3% | 186 | money_level->home (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*) |
| Wed 14:00 | ARMY@HC | total | over | -2.3 | 4-1 | 142.5 (-110) | 141.5 |  | 85% / 92% | 469 | money_delta->under (147-135 fit · 264-230 fwd*); follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 16:00 | LAF@NAVY | total | over | -2.3 | 4-1 | 133.5 (-110) | 132.5 |  | 89% / 94% | 338 | money_delta->under (147-135 fit · 264-230 fwd*); follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*) |
| Wed 18:00 | SJU@PROV | total | under | -3.4 | 4-1 | 152.5 (-105) | 155.5 | 153 ($500) | 76% / 79% | 1009 | follow_move->under (301-305 fit · 604-572 fwd*); money_level->under (358-329 fit · 672-695 fwd*); sharp_gap->under (328-345 fit · 644-659 fwd*); money_moving->under (323-353 fit · 641-670 fwd*); pin_value->over (181-161 fit · 383-319 fwd*) |
| Wed 18:00 | TNTC@WOF | total | under | -3.4 | 3-1 | 173.5 (-105) | 174.5 | 174 ($500) | 87% / 87% | 227 | follow_move->under (301-305 fit · 604-572 fwd*); money_level->under (358-329 fit · 672-695 fwd*); pin_value->over (181-161 fit · 383-319 fwd*); pin_move->under (202-195 fit · 422-385 fwd*) |
| Wed 19:00 | DAV@DUQ | total | over | -3.4 | 5-1 | 136.5 (-110) | 134.5 | 136 ($500) | 97% / 98% | 550 | follow_move->over (301-305 fit · 604-572 fwd*); money_level->over (358-329 fit · 672-695 fwd*); sharp_gap->over (328-345 fit · 644-659 fwd*); money_moving->over (323-353 fit · 641-670 fwd*); pin_value->under (181-161 fit · 383-319 fwd*); pin_move->over (202-195 fit · 422-385 fwd*) |
| Wed 20:00 | GW@L-IL | total | under | -3.9 | 1-1 | 141.5 (-110) | 142.5 |  | 0% / 0% | 196 | follow_move->under (301-305 fit · 604-572 fwd*); consensus_gap->over (107-102 fit · 168-137 fwd*) |
| Wed 18:00 | SJU@PROV | moneyline | away | -4.7 | 3-1 | -176 (-176) | -176 | -165 ($1,000) | 95% / 100% | 1009 | money_level->away (423-160 fit · 872-367 fwd*); sharp_gap->away (206-331 fit · 498-650 fwd*); money_moving->away (214-321 fit · 503-640 fwd*); pin_move->home (104-106 fit · 247-270 fwd*) |

