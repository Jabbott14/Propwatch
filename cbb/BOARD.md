# CBB board

Generated 2026-11-30 14:32 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| FanDuel moved vs public | CHS@EVAN | moneyline | away | FanDuel | 320 -> 280 |  | 280 | 5% | 2.6 | 200-225 fit · 142-199 fwd |
| FanDuel moved vs public | SEMO@WICH | total | under | FanDuel | 151.5 -> 150.5 |  | 150.5 | 27% | 1.48 | 200-225 fit · 142-199 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 19:00 | BING@FDU | moneyline | away **SPLIT** | +8.5 | 3-3 | 126 (+126) | 130 | 134 ($500) | 21% / 7% | 484 | follow_move->away (313-205 fit · 186-216 fwd*); rlm_quiet->away (52-110 fit · 65-141 fwd*); money_level->home (416-157 fit · 284-146 fwd*); sharp_gap->home (201-326 fit · 156-236 fwd*); money_moving->away (209-316 fit · 164-226 fwd*); consensus_gap->home (140-272 fit · 115-89 fwd*) |
| Mon 20:00 | WIU@HCU | moneyline | away **SPLIT** | +5.5 | 2-2 | 720 (+720) | 750 |  | 3% / 3% | 403 | follow_move->away (313-205 fit · 186-216 fwd*); rlm_quiet->away (52-110 fit · 65-141 fwd*); money_level->home (416-157 fit · 284-146 fwd*); consensus_gap->home (140-272 fit · 115-89 fwd*) |
| Mon 20:00 | WIU@HCU | spread | away **SPLIT** | +4.2 | 3-3 | 13.5 (-114) | 14.5 |  | 42% / 37% | 403 | money_delta->away (122-125 fit · 38-46 fwd*); follow_move->away (247-261 fit · 165-159 fwd*); rlm_quiet->away (45-44 fit · 49-40 fwd*); money_level->home (315-326 fit · 187-177 fwd*); sharp_gap->home (323-310 fit · 183-178 fwd*); money_moving->home (320-313 fit · 183-178 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:00 | WSU@MURR | total | under **SPLIT** | -4.4 | 4-2 | 157.5 (-110) | 156.5 | 155.5 ($250) | 42% / 46% | 1009 | follow_move->over (296-297 fit · 205-212 fwd*); money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->under (321-339 fit · 219-215 fwd*); money_moving->under (317-346 fit · 224-216 fwd*); pin_value->under (178-158 fit · 125-118 fwd*); pin_move->under (199-189 fit · 133-137 fwd*) |
| Mon 20:00 | LINW@MOSU | spread | home **SPLIT** | -14.4 | 3-2 | -7.5 (-115) | -8.5 | -7.5 ($1,500) | 60% / 65% | 580 | follow_move->away (247-261 fit · 165-159 fwd*); rlm_quiet->away (45-44 fit · 49-40 fwd*); money_level->home (315-326 fit · 187-177 fwd*); sharp_gap->home (323-310 fit · 183-178 fwd*); money_moving->home (320-313 fit · 183-178 fwd*) |
| Mon 18:30 | RID@CONN | spread | away **SPLIT** | -16.9 | 4-2 | 44.5 (-110) | 43.5 | 44 ($1,500) | 57% / 61% | 782 | follow_move->home (247-261 fit · 165-159 fwd*); rlm_quiet->home (45-44 fit · 49-40 fwd*); money_level->away (315-326 fit · 187-177 fwd*); sharp_gap->away (323-310 fit · 183-178 fwd*); money_moving->away (320-313 fit · 183-178 fwd*); pin_value->away (159-148 fit · 112-103 fwd*) |
| Mon 20:00 | WSU@MURR | moneyline | away **SPLIT** | -32.4 | 3-2 | 390 (+390) | 385 | 399 ($500) | 3% / 7% | 1009 | money_delta->away (49-165 fit · 47-101 fwd*); follow_move->home (313-205 fit · 186-216 fwd*); money_level->home (416-157 fit · 284-146 fwd*); sharp_gap->away (201-326 fit · 156-236 fwd*); money_moving->away (209-316 fit · 164-226 fwd*) |
| Mon 20:00 | LINW@MOSU | moneyline | home **SPLIT** | -37.7 | 4-2 | -330 (-330) | -410 | -336 ($1,500) | 98% / 100% | 580 | follow_move->away (313-205 fit · 186-216 fwd*); rlm_quiet->away (52-110 fit · 65-141 fwd*); money_level->home (416-157 fit · 284-146 fwd*); sharp_gap->home (201-326 fit · 156-236 fwd*); money_moving->home (209-316 fit · 164-226 fwd*); consensus_gap->home (140-272 fit · 115-89 fwd*) |
| Mon 18:30 | RID@CONN | total | under | -0.1 | 3-1 | 138.5 (-110) | 138.5 | 138.5 ($750) | 18% / 27% | 782 | money_delta->under (145-132 fit · 89-77 fwd*); money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->under (321-339 fit · 219-215 fwd*); money_moving->under (317-346 fit · 224-216 fwd*) |
| Mon 19:00 | BING@FDU | total | under | -0.1 | 3-1 | 136.5 (-110) | 136.5 | 136.5 ($250) | 20% / 28% | 484 | money_delta->under (145-132 fit · 89-77 fwd*); money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->under (321-339 fit · 219-215 fwd*); money_moving->under (317-346 fit · 224-216 fwd*) |
| Mon 19:30 | SEMO@WICH | total | under | -5.8 | 6-1 | 150.5 (-105) | 151.5 |  | 27% / 40% | 615 | follow_move->under (296-297 fit · 205-212 fwd*); rlm_ratio->under (122-102 fit · 80-80 fwd*); rlm_quiet->under (85-102 fit · 104-120 fwd*); money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->under (321-339 fit · 219-215 fwd*); money_moving->under (317-346 fit · 224-216 fwd*); consensus_gap->under (105-101 fit · 57-43 fwd*) |
| Mon 20:00 | MTST@SDAK | total | under | -7.1 | 4-0 | 146.5 (-105) | 146.5 | 146.5 ($750) | 27% / 51% | 1060 | money_delta->under (145-132 fit · 89-77 fwd*); money_level->under (351-321 fit · 232-226 fwd*); sharp_gap->under (321-339 fit · 219-215 fwd*); money_moving->under (317-346 fit · 224-216 fwd*) |
| Mon 20:00 | MTST@SDAK | spread | away | -9.4 | 3-0 | -4.5 (-115) | -4.5 | -4.5 ($1,500) | 39% / 55% | 1060 | money_level->away (315-326 fit · 187-177 fwd*); sharp_gap->away (323-310 fit · 183-178 fwd*); money_moving->away (320-313 fit · 183-178 fwd*) |
| Mon 19:00 | FAMU@KENN | total | over | -11.4 | 2-1 | 155.5 (-110) | 154.5 | 155.5 ($250) | 56% / 56% | 373 | money_delta->under (145-132 fit · 89-77 fwd*); follow_move->over (296-297 fit · 205-212 fwd*); money_level->over (351-321 fit · 232-226 fwd*) |
| Mon 20:00 | CHS@EVAN | total | over | -11.6 | 4-0 | 132.5 (-110) | 132.5 | 133 ($250) | 83% / 89% | 565 | money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->over (321-339 fit · 219-215 fwd*); money_moving->over (317-346 fit · 224-216 fwd*); pin_value->over (178-158 fit · 125-118 fwd*) |
| Mon 19:00 | BING@FDU | spread | home | -11.7 | 4-0 | -3.5 (-106) | -1.5 | -3.5 ($500) | 59% / 74% | 429 | follow_move->home (247-261 fit · 165-159 fwd*); money_level->home (315-326 fit · 187-177 fwd*); sharp_gap->home (323-310 fit · 183-178 fwd*); money_moving->home (320-313 fit · 183-178 fwd*) |
| Mon 19:00 | FAMU@KENN | spread | home | -11.7 | 4-0 | -25.5 (-118) | -24.5 | -25.5 ($500) | 45% / 53% | 393 | follow_move->home (247-261 fit · 165-159 fwd*); money_level->home (315-326 fit · 187-177 fwd*); sharp_gap->home (323-310 fit · 183-178 fwd*); money_moving->home (320-313 fit · 183-178 fwd*) |
| Mon 19:30 | SEMO@WICH | spread | home | -11.7 | 4-0 | -20.5 (-106) | -19.5 |  | 60% / 65% | 651 | follow_move->home (247-261 fit · 165-159 fwd*); money_level->home (315-326 fit · 187-177 fwd*); sharp_gap->home (323-310 fit · 183-178 fwd*); money_moving->home (320-313 fit · 183-178 fwd*) |
| Mon 20:00 | CHS@EVAN | spread | home | -11.7 | 4-0 | -8.5 (-106) | -7.5 | -8.5 ($500) | 59% / 86% | 565 | follow_move->home (247-261 fit · 165-159 fwd*); money_level->home (315-326 fit · 187-177 fwd*); sharp_gap->home (323-310 fit · 183-178 fwd*); money_moving->home (320-313 fit · 183-178 fwd*) |
| Mon 20:00 | WSU@MURR | spread | home | -12.5 | 5-0 | -10.5 (-104) | -9.5 | -10.5 ($500) | 48% / 57% | 908 | follow_move->home (247-261 fit · 165-159 fwd*); money_level->home (315-326 fit · 187-177 fwd*); sharp_gap->home (323-310 fit · 183-178 fwd*); money_moving->home (320-313 fit · 183-178 fwd*); pin_move->home (194-208 fit · 134-124 fwd*) |
| Mon 20:00 | LINW@MOSU | total | over | -14 | 4-1 | 140.5 (-110) | 140.5 | 141 ($750) | 78% / 82% | 580 | money_delta->under (145-132 fit · 89-77 fwd*); money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->over (321-339 fit · 219-215 fwd*); money_moving->over (317-346 fit · 224-216 fwd*); pin_value->over (178-158 fit · 125-118 fwd*) |
| Mon 21:00 | MONT@ASU | total | over | -14 | 4-1 | 141.5 (-106) | 141.5 | 142 ($750) | 82% / 83% | 848 | money_delta->under (145-132 fit · 89-77 fwd*); money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->over (321-339 fit · 219-215 fwd*); money_moving->over (317-346 fit · 224-216 fwd*); pin_value->over (178-158 fit · 125-118 fwd*) |
| Mon 21:00 | MONT@ASU | spread | away | -14.7 | 3-1 | 22.5 (-102) | 22.5 | 23.5 ($1,500) | 49% / 50% | 802 | money_delta->away (122-125 fit · 38-46 fwd*); sharp_gap->away (323-310 fit · 183-178 fwd*); money_moving->away (320-313 fit · 183-178 fwd*); pin_value->home (159-148 fit · 112-103 fwd*) |
| Mon 20:00 | WIU@HCU | total | over | -21.3 | 4-1 | 136.5 (-110) | 135.5 |  | 89% / 90% | 403 | follow_move->over (296-297 fit · 205-212 fwd*); money_level->over (351-321 fit · 232-226 fwd*); sharp_gap->over (321-339 fit · 219-215 fwd*); money_moving->over (317-346 fit · 224-216 fwd*); consensus_gap->under (105-101 fit · 57-43 fwd*) |
| Mon 19:00 | FAMU@KENN | moneyline | home | -31.1 | 3-1 | -20000 (-20000) | -20000 |  | 95% / 100% | 373 | money_level->home (416-157 fit · 284-146 fwd*); sharp_gap->home (201-326 fit · 156-236 fwd*); money_moving->home (209-316 fit · 164-226 fwd*); consensus_gap->away (140-272 fit · 115-89 fwd*) |
| Mon 21:00 | MONT@ASU | moneyline | home | -46.3 | 4-0 | -8000 (-8000) | -8000 |  | 98% / 100% | 747 | money_level->home (416-157 fit · 284-146 fwd*); sharp_gap->home (201-326 fit · 156-236 fwd*); money_moving->home (209-316 fit · 164-226 fwd*); consensus_gap->home (140-272 fit · 115-89 fwd*) |
| Mon 20:00 | CHS@EVAN | moneyline | away | -48.9 | 6-1 | 280 (+280) | 320 | 316 ($500) | 5% / 13% | 565 | money_delta->away (49-165 fit · 47-101 fwd*); follow_move->away (313-205 fit · 186-216 fwd*); rlm_ratio->away (37-80 fit · 40-103 fwd*); rlm_quiet->away (52-110 fit · 65-141 fwd*); money_level->home (416-157 fit · 284-146 fwd*); sharp_gap->away (201-326 fit · 156-236 fwd*); money_moving->away (209-316 fit · 164-226 fwd*) |
| Mon 19:30 | SEMO@WICH | moneyline | away | -54.7 | 4-0 | 1600 (+1600) | 1400 |  | 4% / 60% | 651 | money_delta->away (49-165 fit · 47-101 fwd*); money_level->away (416-157 fit · 284-146 fwd*); sharp_gap->away (201-326 fit · 156-236 fwd*); money_moving->away (209-316 fit · 164-226 fwd*) |
| Mon 20:00 | MTST@SDAK | moneyline | home | -63.6 | 4-1 | 168 (+168) | 168 | 164 ($1,500) | 22% / 70% | 1060 | money_delta->home (49-165 fit · 47-101 fwd*); money_level->home (416-157 fit · 284-146 fwd*); sharp_gap->home (201-326 fit · 156-236 fwd*); money_moving->home (209-316 fit · 164-226 fwd*); pin_move->away (103-103 fit · 104-97 fwd*) |

