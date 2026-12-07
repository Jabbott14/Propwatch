# CBB board

Generated 2026-12-07 09:00 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| FanDuel moved vs public | AAMU@MSST | total | under | FanDuel | 146.5 -> 144.5 |  | 144.5 | 5% | 1.4 | 200-225 fit · 230-298 fwd |
| FanDuel moved vs public | ETAM@LAM | moneyline | away | FanDuel | 575 -> 550 |  | 550 | 5% | 3.6 | 200-225 fit · 230-298 fwd |
| FanDuel moved vs public | FDU@FOR | total | under | FanDuel | 140.5 -> 139.5 |  | 139.5 | 7% | 1.43 | 200-225 fit · 230-298 fwd |
| FanDuel moved vs public | FGCU@LMU | moneyline | away | FanDuel | 350 -> 280 |  | 280 | 4% | 19.0 | 200-225 fit · 230-298 fwd |
| FanDuel moved vs public | MHU@COPP | total | under | FanDuel | 132.5 -> 130.5 |  | 130.5 | 8% | 10.75 | 200-225 fit · 230-298 fwd |
| FanDuel moved vs public | MHU@COPP | moneyline | home | FanDuel | 155 -> 125 |  | 125 | 13% | 4.31 | 200-225 fit · 230-298 fwd |
| FanDuel moved vs public | NCCU@VCU | total | under | FanDuel | 142.5 -> 140.5 |  | 140.5 | 6% | 9.33 | 200-225 fit · 230-298 fwd |
| FanDuel moved vs public | WM@MISS | moneyline | away | FanDuel | 2100 -> 2000 |  | 2000 | 5% | 3.0 | 200-225 fit · 230-298 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 19:00 | FDU@FOR | moneyline | home **SPLIT** | +9.1 | 2-2 | -2000 (-2000) | -1200 |  | 93% / 81% | 272 | follow_move->home (313-205 fit · 321-344 fwd*); money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*) |
| Mon 19:00 | ETAM@LAM | total | under | +5 | 3-1 | 153.5 (-110) | 153.5 |  | 6% / 17% | 267 | money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*); consensus_gap->under (105-101 fit · 91-73 fwd*) |
| Mon 19:00 | FDU@FOR | total | under | +2.3 | 5-1 | 139.5 (-110) | 140.5 |  | 7% / 10% | 282 | follow_move->under (296-297 fit · 336-334 fwd*); rlm_ratio->under (122-102 fit · 129-109 fwd*); rlm_quiet->under (85-102 fit · 155-162 fwd*); money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |
| Mon 19:30 | AMCC@LSUNO | total | under | +1.8 | 2-1 | 146.5 (-110) | 148.5 |  | 4% / 4% | 252 | follow_move->under (296-297 fit · 336-334 fwd*); rlm_quiet->under (85-102 fit · 155-162 fwd*); money_level->over (351-321 fit · 372-392 fwd*) |
| Mon 19:00 | PENN@LAF | total | under | +0.7 | 2-1 | 150.5 (-110) | 150.5 |  | 6% / 12% | 419 | money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 19:00 | AAMU@MSST | total | under **SPLIT** | -2 | 5-2 | 144.5 (-105) | 146.5 |  | 5% / 7% | 196 | follow_move->under (296-297 fit · 336-334 fwd*); rlm_ratio->under (122-102 fit · 129-109 fwd*); rlm_quiet->under (85-102 fit · 155-162 fwd*); money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*); consensus_gap->over (105-101 fit · 91-73 fwd*) |
| Mon 19:00 | NJIT@HALL | total | over **SPLIT** | -4.6 | 2-2 | 136.5 (-110) | 135.5 |  | 94% / 85% | 499 | follow_move->over (296-297 fit · 336-334 fwd*); money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |
| Mon 19:30 | IW@MCNS | total | over **SPLIT** | -4.6 | 2-2 | 142.5 (-115) | 141.5 |  | 96% / 94% | 206 | follow_move->over (296-297 fit · 336-334 fwd*); money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |
| Mon 20:00 | WM@MISS | total | over **SPLIT** | -4.6 | 2-2 | 158.5 (-110) | 156.5 |  | 90% / 88% | 444 | follow_move->over (296-297 fit · 336-334 fwd*); money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |
| Mon 21:00 | ALST@OKLA | total | over **SPLIT** | -4.6 | 2-2 | 140.5 (-110) | 139.5 |  | 95% / 78% | 282 | follow_move->over (296-297 fit · 336-334 fwd*); money_level->over (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |
| Mon 19:00 | HCU@SELA | moneyline | home **SPLIT** | -14 | 3-2 | 102 (+102) | -110 |  | 29% / 34% | 393 | follow_move->away (313-205 fit · 321-344 fwd*); money_level->away (416-157 fit · 479-239 fwd*); sharp_gap->home (201-326 fit · 268-395 fwd*); money_moving->home (209-316 fit · 276-384 fwd*); consensus_gap->home (140-272 fit · 198-153 fwd*) |
| Mon 19:30 | AMCC@LSUNO | moneyline | home **SPLIT** | -14 | 3-2 | 134 (+134) | 115 |  | 18% / 19% | 252 | follow_move->away (313-205 fit · 321-344 fwd*); money_level->away (416-157 fit · 479-239 fwd*); sharp_gap->home (201-326 fit · 268-395 fwd*); money_moving->home (209-316 fit · 276-384 fwd*); consensus_gap->home (140-272 fit · 198-153 fwd*) |
| Mon 19:00 | IND@IOWA | spread | home **SPLIT** | -16.5 | 3-2 | -3.5 (-105) | -3.5 | -3 ($1,000) | 38% / 39% | 1312 | money_delta->home (122-125 fit · 88-92 fwd*); money_level->away (315-326 fit · 329-318 fwd*); sharp_gap->home (323-310 fit · 314-327 fwd*); money_moving->home (320-313 fit · 314-327 fwd*); pin_value->away (159-148 fit · 187-160 fwd*) |
| Mon 20:00 | WM@MISS | spread | home **SPLIT** | -16.8 | 3-2 | -21.5 (-110) | -24.5 |  | 73% / 77% | 444 | follow_move->away (247-261 fit · 270-263 fwd*); rlm_quiet->away (45-44 fit · 65-60 fwd*); money_level->home (315-326 fit · 329-318 fwd*); sharp_gap->home (323-310 fit · 314-327 fwd*); money_moving->home (320-313 fit · 314-327 fwd*) |
| Mon 19:00 | FDU@FOR | spread | home | -2.7 | 1-0 | -15.5 (-110) | -14.5 |  | 0% / 0% | 272 | follow_move->home (247-261 fit · 270-263 fwd*) |
| Mon 19:00 | HCU@SELA | spread | away | -2.7 | 1-0 | -1.5 (-110) | 1.5 |  | 0% / 0% | 363 | follow_move->away (247-261 fit · 270-263 fwd*) |
| Mon 19:00 | PENN@LAF | spread | away | -2.7 | 1-0 | -4.5 (-110) | -2.5 |  | 0% / 0% | 419 | follow_move->away (247-261 fit · 270-263 fwd*) |
| Mon 19:00 | ETAM@LAM | spread | away | -2.7 | 1-0 | 11.5 (-102) | 12.5 |  | 0% / 0% | 267 | follow_move->away (247-261 fit · 270-263 fwd*) |
| Mon 19:00 | MHU@COPP | spread | home | -2.7 | 1-0 | 2.5 (-105) | 4.5 |  | 0% / 0% | 464 | follow_move->home (247-261 fit · 270-263 fwd*) |
| Mon 19:30 | FGCU@LMU | spread | away | -2.7 | 1-0 | 7.5 (-102) | 9.5 |  | 0% / 0% | 323 | follow_move->away (247-261 fit · 270-263 fwd*) |
| Mon 19:30 | AMCC@LSUNO | spread | away | -2.7 | 1-0 | -3.5 (-110) | -2.5 |  | 0% / 0% | 252 | follow_move->away (247-261 fit · 270-263 fwd*) |
| Mon 19:30 | IW@MCNS | spread | away | -2.7 | 1-0 | 17.5 (-102) | 19.5 |  | 0% / 0% | 191 | follow_move->away (247-261 fit · 270-263 fwd*) |
| Mon 19:00 | NCCU@VCU | spread | away | -3 | 1-1 | 30.5 (-102) | 32.5 |  | 0% / 0% | 242 | follow_move->away (247-261 fit · 270-263 fwd*); consensus_gap->home (85-75 fit · 69-59 fwd*) |
| Mon 19:00 | MHU@COPP | total | under | -4.5 | 6-0 | 130.5 (-105) | 132.5 |  | 8% / 86% | 499 | money_delta->under (145-132 fit · 152-121 fwd*); follow_move->under (296-297 fit · 336-334 fwd*); rlm_ratio->under (122-102 fit · 129-109 fwd*); money_level->under (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |
| Mon 19:00 | IND@IOWA | total | over | -6.5 | 2-0 | 139.5 (-110) | 139.5 | 140 ($500) | 91% / 91% | 1312 | money_level->over (351-321 fit · 372-392 fwd*); pin_value->over (178-158 fit · 211-186 fwd*) |
| Mon 19:00 | HCU@SELA | total | over | -7.3 | 1-0 | 139.5 (-115) | 139.5 |  | 93% / 93% | 393 | money_level->over (351-321 fit · 372-392 fwd*) |
| Mon 19:30 | FGCU@LMU | total | over | -7.3 | 1-0 | 144.5 (-115) | 144.5 |  | 94% / 94% | 323 | money_level->over (351-321 fit · 372-392 fwd*) |
| Mon 19:00 | NCCU@VCU | total | under | -10.7 | 5-0 | 140.5 (-110) | 142.5 |  | 6% / 56% | 242 | follow_move->under (296-297 fit · 336-334 fwd*); rlm_ratio->under (122-102 fit · 129-109 fwd*); money_level->under (351-321 fit · 372-392 fwd*); sharp_gap->under (321-339 fit · 366-359 fwd*); money_moving->under (317-346 fit · 371-361 fwd*) |
| Mon 19:30 | IW@MCNS | moneyline | away | -15.9 | 2-1 | 1280 (+1280) | 1300 |  | 2% / 10% | 206 | money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*) |
| Mon 21:00 | ALST@OKLA | moneyline | away | -20.8 | 3-1 | 2400 (+2400) | 3500 |  | 3% / 7% | 282 | money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*); consensus_gap->away (140-272 fit · 198-153 fwd*) |
| Mon 19:00 | ETAM@LAM | moneyline | away | -21.7 | 6-1 | 550 (+550) | 575 |  | 5% / 18% | 267 | money_delta->away (49-165 fit · 83-173 fwd*); follow_move->away (313-205 fit · 321-344 fwd*); rlm_ratio->away (37-80 fit · 67-159 fwd*); rlm_quiet->away (52-110 fit · 100-222 fwd*); money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*) |
| Mon 20:00 | WM@MISS | moneyline | away | -21.7 | 6-1 | 2000 (+2000) | 2100 |  | 5% / 15% | 444 | money_delta->away (49-165 fit · 83-173 fwd*); follow_move->away (313-205 fit · 321-344 fwd*); rlm_ratio->away (37-80 fit · 67-159 fwd*); rlm_quiet->away (52-110 fit · 100-222 fwd*); money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*) |
| Mon 19:00 | IND@IOWA | moneyline | away | -21.9 | 4-0 | 126 (+126) | 126 | 127 ($1,000) | 47% / 80% | 1312 | money_level->away (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*); pin_move->away (103-103 fit · 160-162 fwd*) |
| Mon 19:00 | AAMU@MSST | moneyline | home | -31.4 | 4-1 | -20000 (-20000) | -10000 |  | 96% / 100% | 196 | follow_move->home (313-205 fit · 321-344 fwd*); money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->home (201-326 fit · 268-395 fwd*); money_moving->home (209-316 fit · 276-384 fwd*); consensus_gap->away (140-272 fit · 198-153 fwd*) |
| Mon 19:00 | NJIT@HALL | moneyline | home | -31.4 | 4-1 | -20000 (-20000) | -10000 |  | 98% / 99% | 499 | follow_move->home (313-205 fit · 321-344 fwd*); money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->home (201-326 fit · 268-395 fwd*); money_moving->home (209-316 fit · 276-384 fwd*); consensus_gap->away (140-272 fit · 198-153 fwd*) |
| Mon 19:00 | MHU@COPP | moneyline | home | -35.6 | 6-0 | 125 (+125) | 155 |  | 13% / 56% | 464 | money_delta->home (49-165 fit · 83-173 fwd*); follow_move->home (313-205 fit · 321-344 fwd*); rlm_ratio->home (37-80 fit · 67-159 fwd*); money_level->home (416-157 fit · 479-239 fwd*); sharp_gap->home (201-326 fit · 268-395 fwd*); money_moving->home (209-316 fit · 276-384 fwd*) |
| Mon 19:30 | FGCU@LMU | moneyline | away | -35.6 | 6-0 | 280 (+280) | 350 |  | 4% / 76% | 323 | money_delta->away (49-165 fit · 83-173 fwd*); follow_move->away (313-205 fit · 321-344 fwd*); rlm_ratio->away (37-80 fit · 67-159 fwd*); money_level->away (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*) |
| Mon 19:00 | PENN@LAF | moneyline | away | -36.3 | 4-0 | -188 (-188) | -150 |  | 90% / 94% | 419 | follow_move->away (313-205 fit · 321-344 fwd*); money_level->away (416-157 fit · 479-239 fwd*); sharp_gap->away (201-326 fit · 268-395 fwd*); money_moving->away (209-316 fit · 276-384 fwd*) |

