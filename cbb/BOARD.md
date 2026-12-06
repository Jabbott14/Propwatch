# CBB board

Generated 2026-12-06 18:18 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | BUT@UNC | moneyline | away | Pinnacle | 225 -> 228 | — | 202 | 2% | 2.0 | 140-161 fit · 148-192 fwd |
| PINNACLE moved vs public | EKY@AUB | spread | home | Pinnacle | -30 -> -31.5 | — | -31.5 | 38% | 1.92 | 140-161 fit · 148-192 fwd |
| PINNACLE moved vs public | KU@MIZZ | spread | home | Pinnacle | 6.5 -> 6 | — | 6.5 | 35% | 1.4 | 140-161 fit · 148-192 fwd |
| PINNACLE moved vs public | KU@MIZZ | total | under | Pinnacle | 153.5 -> 151.5 | — | 151.5 | 9% | 4.44 | 140-161 fit · 148-192 fwd |
| PINNACLE moved vs public | KU@MIZZ | moneyline | home | Pinnacle | 228 -> 211 | — | 198 | 5% | 4.4 | 140-161 fit · 148-192 fwd |
| PINNACLE moved vs public | PAC@STAN | moneyline | away | Pinnacle | 497 -> 482 | — | 470 | 1% | 41.0 | 140-161 fit · 148-192 fwd |
| PINNACLE moved vs public | VAN@CAL | spread | home | Pinnacle | 9.5 -> 9 | — | 9.5 | 30% | 1.2 | 140-161 fit · 148-192 fwd |
| PINNACLE moved vs public | VAN@CAL | moneyline | home | Pinnacle | 388 -> 370 | — | 350 | 2% | 2.0 | 140-161 fit · 148-192 fwd |
| FanDuel moved vs public | BRWN@CCSU | moneyline | home | FanDuel | 200 -> 172 | — | 172 | 8% | 2.0 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | BUT@UNC | moneyline | away | FanDuel | 230 -> 202 | — | 202 | 2% | 2.0 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | EKY@AUB | spread | home | FanDuel | -29 -> -31.5 | — | -31.5 | 38% | 1.92 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | KU@MIZZ | total | under | FanDuel | 154.5 -> 151.5 | — | 151.5 | 9% | 4.44 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | KU@MIZZ | moneyline | home | FanDuel | 220 -> 198 | — | 198 | 5% | 4.4 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | MVSU@UNT | total | under | FanDuel | 143.5 -> 142.5 | **+1** | 142.5 | 4% | 2.0 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | NAVY@AFA | spread | home | FanDuel | -6.5 -> -8.5 | — | -8.5 | 44% | 1.5 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | PAC@STAN | moneyline | away | FanDuel | 500 -> 470 | — | 470 | 1% | 41.0 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | SEMO@SLU | total | under | FanDuel | 162 -> 160.5 |  | 160.5 | 12% | 1.5 | 200-225 fit · 216-290 fwd |
| FanDuel moved vs public | UALR@ARST | total | under | FanDuel | 170.5 -> 169.5 |  | 169.5 | 15% | 1.33 | 200-225 fit · 216-290 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:00 | NDSU@WSU | moneyline | away **SPLIT** | +14.8 | 3-2 | 440 (+440) | 470 | 461 ($3,000) | 1% / 1% | 509 | follow_move->away (313-205 fit · 307-332 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*); pin_move->away (103-103 fit · 153-154 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:00 | VAN@CAL | total | under **SPLIT** | +9 | 4-2 | 151.5 (-114) | 150.5 | 151 ($750) | 4% / 6% | 2211 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); consensus_gap->under (105-101 fit · 87-73 fwd*); pin_value->under (178-158 fit · 200-180 fwd*) |
| Sun 14:00 | SEMO@SLU | spread | away **SPLIT** | +7.8 | 2-2 | 22.5 (-110) | 25.5 |  | 68% / 66% | 928 | follow_move->away (247-261 fit · 258-255 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*) |
| Sun 14:00 | UL@TULN | moneyline | home **SPLIT** | +7.7 | 2-2 | -205 (-205) | -200 |  | 95% / 94% | 1226 | follow_move->home (313-205 fit · 307-332 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*) |
| Sun 19:00 | TLSA@MOSU | moneyline | away **SPLIT** | +7.7 | 2-2 | -650 (-650) | -580 | -615 ($1,500) | 98% / 96% | 696 | follow_move->away (313-205 fit · 307-332 fwd*); money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*) |
| Sun 14:00 | RID@NIAG | moneyline | home **SPLIT** | +3.8 | 3-2 | -245 (-245) | -250 | -252 ($3,000) | 95% / 95% | 626 | follow_move->away (313-205 fit · 307-332 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*); pin_move->home (103-103 fit · 153-154 fwd*) |
| Sun 16:00 | MURR@GT | total | under **SPLIT** | +2.6 | 4-3 | 168.5 (-105) | 167.5 | 169 ($1,500) | 39% / 61% | 1342 | money_delta->under (145-132 fit · 149-120 fwd*); follow_move->over (296-297 fit · 319-322 fwd*); money_level->under (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); pin_value->over (178-158 fit · 200-180 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 16:00 | MVSU@UNT | total | under | +3.7 | 6-1 | 142.5 (-106) | 143.5 | 142.5 ($500) **retraced +1** | 4% / 8% | 868 | follow_move->under (296-297 fit · 319-322 fwd*); rlm_ratio->under (122-102 fit · 122-106 fwd*); rlm_quiet->under (85-102 fit · 147-156 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); consensus_gap->under (105-101 fit · 87-73 fwd*) |
| Sun 14:00 | UL@TULN | total | under | +2 | 2-1 | 134.5 (-105) | 134.5 |  | 5% / 9% | 1327 | money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*) |
| Sun 16:00 | EKY@AUB | total | under | +2 | 2-1 | 152.5 (-105) | 152.5 | 152.5 ($1,500) | 7% / 15% | 807 | money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*) |
| Sun 15:30 | BRWN@CCSU | spread | home | +1.6 | 1-1 | 5.5 (-120) | 5.5 | 5 ($1,000) | 0% / 0% | 812 | pin_value->home (159-148 fit · 179-155 fwd*); pin_move->away (194-208 fit · 211-199 fwd*) |
| Sun 14:00 | SEMO@SLU | total | under | +1.2 | 5-1 | 160.5 (-105) | 162 |  | 12% / 18% | 928 | follow_move->under (296-297 fit · 319-322 fwd*); rlm_ratio->under (122-102 fit · 122-106 fwd*); rlm_quiet->under (85-102 fit · 147-156 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*) |
| Sun 15:00 | UALR@ARST | total | under | +1.2 | 5-1 | 169.5 (-114) | 170.5 |  | 15% / 20% | 812 | follow_move->under (296-297 fit · 319-322 fwd*); rlm_ratio->under (122-102 fit · 122-106 fwd*); rlm_quiet->under (85-102 fit · 147-156 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 17:00 | KU@MIZZ | spread | home **SPLIT** | -0.3 | 5-2 | 6.5 (-120) | 5.5 | 6 ($3,000) | 35% / 49% | 3387 | follow_move->away (247-261 fit · 258-255 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); pin_value->home (159-148 fit · 179-155 fwd*); pin_move->home (194-208 fit · 211-199 fwd*); pin_rlm->home (25-23 fit · 24-16 fwd*) |
| Sun 14:00 | UNA@CHAR | total | over **SPLIT** | -4 | 3-2 | 145.5 (-115) | 143.5 |  | 92% / 91% | 817 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); consensus_gap->over (105-101 fit · 87-73 fwd*) |
| Sun 14:00 | DAV@COFC | total | over **SPLIT** | -6.5 | 2-2 | 148.5 (-110) | 147.5 |  | 91% / 82% | 1504 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*) |
| Sun 16:00 | PAC@STAN | spread | home **SPLIT** | -6.7 | 4-2 | -10.5 (-120) | -11.5 | -11 ($3,000) | 44% / 48% | 923 | follow_move->away (247-261 fit · 258-255 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); consensus_gap->home (85-75 fit · 68-57 fwd*); pin_value->home (159-148 fit · 179-155 fwd*) |
| Sun 19:00 | NCST@TENN | total | over **SPLIT** | -7.6 | 3-2 | 146.5 (-110) | 146.5 | 147 ($750) | 95% / 93% | 3630 | money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); pin_value->over (178-158 fit · 200-180 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 16:00 | LT@JVST | moneyline | away **SPLIT** | -9.1 | 6-2 | 114 (+114) | 125 | 116 ($3,000) | 10% / 11% | 949 | money_delta->away (49-165 fit · 81-165 fwd*); follow_move->away (313-205 fit · 307-332 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*); pin_move->away (103-103 fit · 153-154 fwd*) |
| Sun 16:00 | ARPB@TXAM | spread | home **SPLIT** | -11 | 5-2 | -48.5 (-118) | -50.5 | -49.5 ($1,000) | 48% / 90% | 817 | follow_move->away (247-261 fit · 258-255 fwd*); money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); consensus_gap->home (85-75 fit · 68-57 fwd*); pin_value->home (159-148 fit · 179-155 fwd*); pin_move->away (194-208 fit · 211-199 fwd*) |
| Sun 14:00 | SHU@SPC | total | over **SPLIT** | -12.1 | 4-2 | 134.5 (-114) | 133.5 | 133.5 ($1,500) | 89% / 91% | 1120 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*); pin_value->under (178-158 fit · 200-180 fwd*); pin_move->under (199-189 fit · 212-219 fwd*) |
| Sun 14:00 | NAVY@AFA | total | over **SPLIT** | -12.1 | 4-2 | 149.5 (-110) | 148.5 | 150 ($500) | 95% / 93% | 1115 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); pin_value->over (178-158 fit · 200-180 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 16:00 | MVSU@UNT | spread | home **SPLIT** | -12.1 | 4-3 | -22.5 (-120) | -24.5 | -23 ($1,000) | 41% / 47% | 868 | money_delta->home (122-125 fit · 81-85 fwd*); follow_move->away (247-261 fit · 258-255 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); pin_value->home (159-148 fit · 179-155 fwd*); pin_move->away (194-208 fit · 211-199 fwd*) |
| Sun 19:00 | NCST@TENN | spread | home **SPLIT** | -14.4 | 4-2 | -5.5 (-104) | -3.5 | -5 ($1,500) | 84% / 92% | 3630 | money_delta->away (122-125 fit · 81-85 fwd*); follow_move->home (247-261 fit · 258-255 fwd*); money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); pin_value->away (159-148 fit · 179-155 fwd*) |
| Sun 14:00 | SHU@SPC | spread | away **SPLIT** | -17.2 | 4-2 | 1.5 (-118) | -1.5 | -1 ($3,000) | 69% / 79% | 1120 | follow_move->home (247-261 fit · 258-255 fwd*); rlm_quiet->home (45-44 fit · 63-58 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->away (323-310 fit · 296-311 fwd*); money_moving->away (320-313 fit · 296-311 fwd*); pin_value->away (159-148 fit · 179-155 fwd*) |
| Sun 14:00 | UL@TULN | spread | home **SPLIT** | -17.3 | 3-2 | -4.5 (-120) | -6 |  | 59% / 86% | 1327 | follow_move->away (247-261 fit · 258-255 fwd*); rlm_quiet->away (45-44 fit · 63-58 fwd*); money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*) |
| Sun 16:00 | LT@JVST | spread | home **SPLIT** | -17.3 | 3-2 | -2.5 (-110) | -3 | -2.5 ($3,000) | 59% / 67% | 949 | follow_move->away (247-261 fit · 258-255 fwd*); rlm_quiet->away (45-44 fit · 63-58 fwd*); money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*) |
| Sun 14:00 | NAVY@AFA | moneyline | away **SPLIT** | -19.5 | 4-3 | 310 (+310) | 260 | 287 ($1,000) | 4% / 40% | 1115 | money_delta->away (49-165 fit · 81-165 fwd*); follow_move->home (313-205 fit · 307-332 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*); pin_value->away (18-54 fit · 18-35 fwd*); pin_move->home (103-103 fit · 153-154 fwd*) |
| Sun 15:00 | BUT@UNC | moneyline | away **SPLIT** | -21.3 | 6-2 | 202 (+202) | 230 | 228 ($3,000) | 2% / 4% | 2403 | follow_move->away (313-205 fit · 307-332 fwd*); rlm_ratio->away (37-80 fit · 64-155 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*); pin_rlm->away (38-74 fit · 48-112 fwd*) |
| Sun 16:00 | MURR@GT | moneyline | home **SPLIT** | -23.4 | 4-3 | 375 (+375) | 310 | 350 ($3,000) | 4% / 10% | 1342 | follow_move->away (313-205 fit · 307-332 fwd*); money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*); pin_value->home (18-54 fit · 18-35 fwd*); pin_move->away (103-103 fit · 153-154 fwd*) |
| Sun 14:00 | SEMO@SLU | moneyline | home **SPLIT** | -26.9 | 4-2 | -7000 (-7000) | -10000 |  | 97% / 100% | 964 | follow_move->away (313-205 fit · 307-332 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*) |
| Sun 15:00 | UALR@ARST | moneyline | home **SPLIT** | -26.9 | 4-2 | -580 (-580) | -600 |  | 98% / 99% | 812 | follow_move->away (313-205 fit · 307-332 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*) |
| Sun 16:00 | MVSU@UNT | moneyline | home **SPLIT** | -26.9 | 4-2 | -8000 (-8000) | -10000 |  | 98% / 100% | 732 | follow_move->away (313-205 fit · 307-332 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*); consensus_gap->home (140-272 fit · 187-146 fwd*) |
| Sun 14:00 | SHU@SPC | moneyline | away **SPLIT** | -29.8 | 3-2 | -106 (-106) | -118 | -105 ($3,000) | 44% / 96% | 1120 | follow_move->home (313-205 fit · 307-332 fwd*); money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*); pin_move->home (103-103 fit · 153-154 fwd*) |
| Sun 15:30 | BRWN@CCSU | moneyline | home **SPLIT** | -32.4 | 6-2 | 172 (+172) | 200 | 172 ($1,000) | 8% / 16% | 969 | money_delta->home (49-165 fit · 81-165 fwd*); follow_move->home (313-205 fit · 307-332 fwd*); rlm_ratio->home (37-80 fit · 64-155 fwd*); rlm_quiet->home (52-110 fit · 96-214 fwd*); money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*); pin_move->away (103-103 fit · 153-154 fwd*) |
| Sun 17:00 | KU@MIZZ | total | under | -0.8 | 7-1 | 151.5 (-110) | 154.5 | 151.5 ($1,500) | 9% / 40% | 3387 | follow_move->under (296-297 fit · 319-322 fwd*); rlm_ratio->under (122-102 fit · 122-106 fwd*); rlm_quiet->under (85-102 fit · 147-156 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); pin_move->under (199-189 fit · 212-219 fwd*); pin_rlm->under (77-64 fit · 76-64 fwd*) |
| Sun 16:00 | NDSU@WSU | spread | away | -1.5 | 1-0 | 10.5 (-110) | 10.5 | 10.5 ($3,000) | 0% / 0% | 509 | pin_move->away (194-208 fit · 211-199 fwd*) |
| Sun 15:00 | BUT@UNC | total | under | -4.1 | 4-1 | 156.5 (-110) | 157.5 | 156 ($1,500) | 7% / 7% | 2403 | follow_move->under (296-297 fit · 319-322 fwd*); rlm_quiet->under (85-102 fit · 147-156 fwd*); money_level->over (351-321 fit · 354-376 fwd*); pin_value->under (178-158 fit · 200-180 fwd*); pin_move->under (199-189 fit · 212-219 fwd*) |
| Sun 19:00 | TLSA@MOSU | spread | away | -4.9 | 2-1 | -11.5 (-102) | -10.5 | -11 ($1,500) | 0% / 0% | 620 | follow_move->away (247-261 fit · 258-255 fwd*); pin_value->home (159-148 fit · 179-155 fwd*); pin_move->away (194-208 fit · 211-199 fwd*) |
| Sun 20:00 | VAN@CAL | spread | home | -9.5 | 6-1 | 9.5 (-114) | 9.5 | 9 ($1,500) | 30% / 36% | 2211 | money_delta->home (122-125 fit · 81-85 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); pin_value->home (159-148 fit · 179-155 fwd*); pin_move->home (194-208 fit · 211-199 fwd*); pin_rlm->home (25-23 fit · 24-16 fwd*) |
| Sun 16:00 | NDSU@WSU | total | under | -9.7 | 5-1 | 148.5 (-110) | 150.5 | 148.5 ($1,500) | 6% / 7% | 509 | follow_move->under (296-297 fit · 319-322 fwd*); rlm_quiet->under (85-102 fit · 147-156 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->under (321-339 fit · 352-342 fwd*); money_moving->under (317-346 fit · 357-344 fwd*); pin_move->under (199-189 fit · 212-219 fwd*) |
| Sun 14:00 | RID@NIAG | total | over | -13.2 | 3-0 | 140.5 (-110) | 140.5 | 140.5 ($1,500) | 86% / 87% | 626 | money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*) |
| Sun 16:00 | LT@JVST | total | over | -13.2 | 3-0 | 133.5 (-110) | 133.5 | 133.5 ($1,500) | 96% / 97% | 822 | money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*) |
| Sun 16:00 | EKY@AUB | spread | home | -13.7 | 8-0 | -31.5 (-118) | -29 | -31.5 ($3,000) | 38% / 73% | 807 | money_delta->home (122-125 fit · 81-85 fwd*); follow_move->home (247-261 fit · 258-255 fwd*); rlm_ratio->home (41-43 fit · 30-29 fwd*); money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); pin_move->home (194-208 fit · 211-199 fwd*); pin_rlm->home (25-23 fit · 24-16 fwd*) |
| Sun 16:00 | LONG@JMU | moneyline | home | -13.7 | 2-0 | -500 (-500) | -450 | -501 ($1,000) | 99% / 99% | 666 | follow_move->home (313-205 fit · 307-332 fwd*); money_level->home (416-157 fit · 458-229 fwd*) |
| Sun 19:00 | NCST@TENN | moneyline | home | -13.7 | 2-0 | -215 (-215) | -205 | -210 ($1,500) **retraced +1.2** | 98% / 98% | 2998 | follow_move->home (313-205 fit · 307-332 fwd*); money_level->home (416-157 fit · 458-229 fwd*) |
| Sun 14:00 | NAVY@AFA | spread | home | -16.7 | 6-0 | -8.5 (-114) | -6.5 | -8.5 ($1,000) | 44% / 66% | 1115 | follow_move->home (247-261 fit · 258-255 fwd*); rlm_ratio->home (41-43 fit · 30-29 fwd*); money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); pin_move->home (194-208 fit · 211-199 fwd*) |
| Sun 14:00 | RID@NIAG | spread | home | -16.9 | 3-0 | -5.5 (-120) | -5.5 | -5.5 ($3,000) | 47% / 67% | 626 | money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*) |
| Sun 14:00 | DAV@COFC | spread | away | -16.9 | 3-0 | -1.5 (-110) | -1.5 |  | 50% / 58% | 1504 | money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->away (323-310 fit · 296-311 fwd*); money_moving->away (320-313 fit · 296-311 fwd*) |
| Sun 15:00 | BUT@UNC | spread | home | -16.9 | 3-0 | -6.5 (-105) | -6.5 | -6.5 ($3,000) | 64% / 76% | 2403 | money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*) |
| Sun 15:00 | UALR@ARST | spread | home | -16.9 | 3-0 | -10.5 (-110) | -10.5 |  | 66% / 84% | 812 | money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*) |
| Sun 15:30 | BRWN@CCSU | total | over | -17.7 | 4-0 | 131.5 (-110) | 129.5 | 131.5 ($500) | 94% / 97% | 969 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*) |
| Sun 17:00 | KU@MIZZ | moneyline | home | -18.4 | 7-1 | 198 (+198) | 220 | 211 ($3,000) | 5% / 22% | 3387 | follow_move->home (313-205 fit · 307-332 fwd*); rlm_ratio->home (37-80 fit · 64-155 fwd*); rlm_quiet->home (52-110 fit · 96-214 fwd*); money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*); pin_move->home (103-103 fit · 153-154 fwd*); pin_rlm->home (38-74 fit · 48-112 fwd*) |
| Sun 14:00 | UNA@CHAR | spread | home | -18.5 | 5-1 | -15.5 (-120) | -16.5 |  | 39% / 65% | 817 | money_delta->home (122-125 fit · 81-85 fwd*); follow_move->away (247-261 fit · 258-255 fwd*); money_level->home (315-326 fit · 313-300 fwd*); sharp_gap->home (323-310 fit · 296-311 fwd*); money_moving->home (320-313 fit · 296-311 fwd*); consensus_gap->home (85-75 fit · 68-57 fwd*) |
| Sun 19:00 | TLSA@MOSU | total | over | -18.8 | 4-0 | 141.5 (-110) | 141.5 | 141.5 ($750) **retraced +1** | 97% / 98% | 696 | money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 14:00 | SIE@QUIN | spread | away | -21.6 | 6-0 | -4.5 (-115) | -3.5 | -5 ($3,000) | 54% / 76% | 1312 | follow_move->away (247-261 fit · 258-255 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->away (323-310 fit · 296-311 fwd*); money_moving->away (320-313 fit · 296-311 fwd*); pin_value->away (159-148 fit · 179-155 fwd*); pin_move->away (194-208 fit · 211-199 fwd*) |
| Sun 16:00 | MURR@GT | spread | away | -21.7 | 5-0 | -9.5 (-114) | -8 | -9.5 ($3,000) | 45% / 79% | 1342 | follow_move->away (247-261 fit · 258-255 fwd*); money_level->away (315-326 fit · 313-300 fwd*); sharp_gap->away (323-310 fit · 296-311 fwd*); money_moving->away (320-313 fit · 296-311 fwd*); pin_move->away (194-208 fit · 211-199 fwd*) |
| Sun 20:00 | VAN@CAL | moneyline | home | -22.1 | 3-1 | 350 (+350) | 350 | 370 ($1,500) | 2% / 4% | 2211 | money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*); pin_rlm->home (38-74 fit · 48-112 fwd*) |
| Sun 14:00 | SIE@QUIN | total | over | -23.3 | 6-0 | 165.5 (-110) | 161.5 | 166 ($1,500) | 79% / 87% | 1312 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*); pin_value->over (178-158 fit · 200-180 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 16:00 | PAC@STAN | total | over | -23.3 | 5-0 | 134.5 (-110) | 133.5 | 134.5 ($1,500) | 93% / 95% | 923 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 16:00 | LONG@JMU | total | over | -23.3 | 6-0 | 158.5 (-115) | 156.5 | 159 ($500) | 90% / 93% | 666 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*); pin_value->over (178-158 fit · 200-180 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 16:00 | ARPB@TXAM | total | over | -23.3 | 5-1 | 169.5 (-110) | 168.5 | 168.5 ($500) | 60% / 98% | 817 | follow_move->over (296-297 fit · 319-322 fwd*); money_level->over (351-321 fit · 354-376 fwd*); sharp_gap->over (321-339 fit · 352-342 fwd*); money_moving->over (317-346 fit · 357-344 fwd*); pin_value->under (178-158 fit · 200-180 fwd*); pin_move->over (199-189 fit · 212-219 fwd*) |
| Sun 14:00 | SIE@QUIN | moneyline | away | -25.8 | 5-0 | -210 (-210) | -150 | -199 ($3,000) **retraced +2** | 89% / 95% | 1312 | follow_move->away (313-205 fit · 307-332 fwd*); money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*); pin_move->away (103-103 fit · 153-154 fwd*) |
| Sun 14:00 | UNA@CHAR | moneyline | home | -27.8 | 3-0 | -2000 (-2000) | -2000 |  | 98% / 99% | 767 | money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->home (201-326 fit · 258-377 fwd*); money_moving->home (209-316 fit · 266-366 fwd*) |
| Sun 16:00 | PAC@STAN | moneyline | away | -30.2 | 7-1 | 470 (+470) | 500 | 482 ($3,000) | 1% / 41% | 923 | money_delta->away (49-165 fit · 81-165 fwd*); follow_move->away (313-205 fit · 307-332 fwd*); rlm_ratio->away (37-80 fit · 64-155 fwd*); rlm_quiet->away (52-110 fit · 96-214 fwd*); money_level->home (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*); pin_rlm->away (38-74 fit · 48-112 fwd*) |
| Sun 14:00 | DAV@COFC | moneyline | away | -35.1 | 4-0 | -122 (-122) | -120 |  | 65% / 72% | 1504 | follow_move->away (313-205 fit · 307-332 fwd*); money_level->away (416-157 fit · 458-229 fwd*); sharp_gap->away (201-326 fit · 258-377 fwd*); money_moving->away (209-316 fit · 266-366 fwd*) |

