# CBB board

Generated 2026-12-10 18:58 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | AFA@PEAY | total | over | Pinnacle | 164.5 -> 168 | — | 167.5 | 31% | 1.81 | 141-167 fit · 176-231 fwd |
| PINNACLE moved vs public | LBSU@ILST | moneyline | away | Pinnacle | 855 -> 784 | — | 860 | 3% | 5.67 | 141-167 fit · 176-231 fwd |
| PINNACLE moved vs public | MSM@COPP | moneyline | home | Pinnacle | -103 -> -105 | **+0.5** | -106 | 35% | 1.31 | 141-167 fit · 176-231 fwd |
| FanDuel moved vs public | AFA@PEAY | total | over | FanDuel | 164.5 -> 167.5 | — | 167.5 | 31% | 1.81 | 203-228 fit · 257-338 fwd |
| FanDuel moved vs public | CSF@IDST | total | over | FanDuel | 164.5 -> 166.5 | — | 166.5 | 39% | 1.54 | 203-228 fit · 257-338 fwd |
| FanDuel moved vs public | MSM@COPP | moneyline | home | FanDuel | 105 -> -106 | **+0.5** | -106 | 35% | 1.31 | 203-228 fit · 257-338 fwd |
| FanDuel moved vs public | UNCA@UST | moneyline | away | FanDuel | 550 -> 530 |  | 530 | 3% | 3.33 | 203-228 fit · 257-338 fwd |
| FanDuel moved vs public | USM@MCN | moneyline | away | FanDuel | 810 -> 530 | — | 530 | 3% | 2.67 | 203-228 fit · 257-338 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:00 | AFA@PEAY | total | over | +11.9 | 9-0 | 167.5 (-110) | 164.5 | 168 ($750) | 31% / 56% | 2080 | money_delta->over (147-135 fit · 177-144 fwd*); follow_move->over (301-305 fit · 380-378 fwd*); rlm_ratio->over (122-104 fit · 144-124 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->over (328-345 fit · 420-416 fwd*); money_moving->over (323-353 fit · 425-418 fwd*); pin_value->over (181-161 fit · 232-214 fwd*); pin_move->over (202-195 fit · 253-263 fwd*); pin_rlm->over (77-66 fit · 88-74 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 19:00 | LBSU@ILST | moneyline | away **SPLIT** | +7.6 | 6-2 | 860 (+860) | 720 | 784 ($1,500) | 3% / 17% | 1479 | money_delta->away (50-169 fit · 91-197 fwd*); follow_move->home (321-205 fit · 364-395 fwd*); money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); pin_value->away (18-55 fit · 22-45 fwd*); pin_move->away (104-106 fit · 176-181 fwd*); pin_rlm->away (39-77 fit · 55-133 fwd*) |
| Thu 19:00 | UVM@MRMK | moneyline | home **SPLIT** | +7.6 | 2-2 | -200 (-200) | -200 | -200 ($500) | 90% / 88% | 1257 | money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); pin_move->home (104-106 fit · 176-181 fwd*) |
| Thu 20:00 | AFA@PEAY | moneyline | home **SPLIT** | +7.6 | 3-2 | -320 (-320) | -255 | -353 ($1,500) | 92% / 88% | 2080 | follow_move->home (321-205 fit · 364-395 fwd*); money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); pin_move->home (104-106 fit · 176-181 fwd*) |
| Thu 21:00 | CSF@IDST | moneyline | home **SPLIT** | +7.6 | 5-3 | 110 (+110) | 116 | -101 ($1,500) | 37% / 29% | 1630 | money_delta->home (50-169 fit · 91-197 fwd*); follow_move->home (321-205 fit · 364-395 fwd*); rlm_quiet->home (54-110 fit · 106-258 fwd*); money_level->away (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); pin_value->home (18-55 fit · 22-45 fwd*); pin_move->home (104-106 fit · 176-181 fwd*) |
| Thu 19:00 | MSM@COPP | total | under **SPLIT** | +5.4 | 5-2 | 134.5 (-110) | 135.5 | 135.5 ($250) | 27% / 30% | 1423 | money_delta->under (147-135 fit · 177-144 fwd*); follow_move->under (301-305 fit · 380-378 fwd*); rlm_quiet->under (88-108 fit · 172-175 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*); pin_value->over (181-161 fit · 232-214 fwd*) |
| Thu 20:00 | L-IL@HOW | total | under **SPLIT** | +5.4 | 3-2 | 145.5 (-110) | 142.5 |  | 18% / 31% | 1277 | money_delta->under (147-135 fit · 177-144 fwd*); follow_move->over (301-305 fit · 380-378 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*) |
| Thu 19:00 | UVM@MRMK | total | over **SPLIT** | +2.8 | 5-2 | 125.5 (-114) | 127.5 | 126.5 ($250) | 83% / 90% | 1257 | follow_move->under (301-305 fit · 380-378 fwd*); rlm_quiet->under (88-108 fit · 172-175 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->over (328-345 fit · 420-416 fwd*); money_moving->over (323-353 fit · 425-418 fwd*); consensus_gap->over (107-102 fit · 102-85 fwd*); pin_value->over (181-161 fit · 232-214 fwd*) |
| Thu 19:00 | BRY@FOR | total | under **SPLIT** | +2.6 | 5-4 | 137.5 (-108) | 138.5 | 139 ($250) | 24% / 25% | 893 | money_delta->under (147-135 fit · 177-144 fwd*); follow_move->under (301-305 fit · 380-378 fwd*); rlm_quiet->under (88-108 fit · 172-175 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*); consensus_gap->over (107-102 fit · 102-85 fwd*); pin_value->over (181-161 fit · 232-214 fwd*); pin_move->over (202-195 fit · 253-263 fwd*) |
| Thu 20:00 | NICH@RICE | total | under **SPLIT** | +2.6 | 3-3 | 146.5 (-106) | 146.5 | 147.5 ($250) | 23% / 42% | 1050 | money_delta->under (147-135 fit · 177-144 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*); consensus_gap->over (107-102 fit · 102-85 fwd*); pin_value->over (181-161 fit · 232-214 fwd*) |
| Thu 21:00 | CSF@IDST | total | over | +8.2 | 7-0 | 166.5 (-115) | 164.5 | 167 ($750) | 39% / 60% | 1630 | money_delta->over (147-135 fit · 177-144 fwd*); follow_move->over (301-305 fit · 380-378 fwd*); rlm_ratio->over (122-104 fit · 144-124 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->over (328-345 fit · 420-416 fwd*); money_moving->over (323-353 fit · 425-418 fwd*); pin_value->over (181-161 fit · 232-214 fwd*) |
| Thu 16:00 | LAM@PORT | moneyline | away | +7.6 | 6-0 | -115 (-115) | -110 | -121 ($1,000) | 48% / 76% | 3135 | money_delta->away (50-169 fit · 91-197 fwd*); follow_move->away (321-205 fit · 364-395 fwd*); money_level->away (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); pin_move->away (104-106 fit · 176-181 fwd*) |
| Thu 19:00 | LBSU@ILST | total | under | +2.8 | 5-1 | 140.5 (-114) | 141.5 | 140.5 ($750) **retraced +1.5** | 16% / 19% | 1479 | follow_move->under (301-305 fit · 380-378 fwd*); rlm_quiet->under (88-108 fit · 172-175 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*); consensus_gap->under (107-102 fit · 102-85 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 16:00 | LAM@PORT | total | over **SPLIT** | +0 | 4-2 | 161.5 (-110) | 160.5 | 163 ($500) | 64% / 61% | 3135 | follow_move->over (301-305 fit · 380-378 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*); pin_value->over (181-161 fit · 232-214 fwd*); pin_move->over (202-195 fit · 253-263 fwd*) |
| Thu 19:00 | ISU@IOWA | total | over **SPLIT** | +0 | 3-2 | 133.5 (-110) | 132.5 | 133.5 ($750) | 80% / 79% | 4473 | follow_move->over (301-305 fit · 380-378 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*); pin_move->over (202-195 fit · 253-263 fwd*) |
| Thu 19:00 | ISU@IOWA | moneyline | away **SPLIT** | +0 | 4-2 | -120 (-120) | -122 | -118 ($1,500) | 68% / 90% | 4473 | follow_move->home (321-205 fit · 364-395 fwd*); rlm_quiet->home (54-110 fit · 106-258 fwd*); money_level->away (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); consensus_gap->away (141-279 fit · 231-177 fwd*) |
| Thu 19:00 | WM@DEL | spread | away **SPLIT** | +0 | 3-3 | -2.5 (-110) | 1.5 | -2.5 ($3,000) | 40% / 29% | 2847 | follow_move->away (250-266 fit · 311-304 fwd*); rlm_quiet->away (47-47 fit · 75-71 fwd*); money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->home (329-318 fit · 374-377 fwd*); money_moving->home (326-321 fit · 374-377 fwd*); pin_move->away (195-216 fit · 249-243 fwd*) |
| Thu 19:00 | BRY@FOR | moneyline | away **SPLIT** | +0 | 3-2 | 720 (+720) | 650 | 678 ($500) | 3% / 8% | 893 | follow_move->home (321-205 fit · 364-395 fwd*); money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); pin_value->away (18-55 fit · 22-45 fwd*) |
| Thu 19:00 | UVM@MRMK | spread | away **SPLIT** | +0 | 3-3 | 4.5 (-102) | 4.5 | 5 ($500) | 47% / 51% | 1257 | money_level->away (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*); consensus_gap->home (86-75 fit · 75-70 fwd*); pin_value->home (163-150 fit · 211-190 fwd*); pin_move->home (195-216 fit · 249-243 fwd*) |
| Thu 19:30 | USM@MCN | spread | home **SPLIT** | +0 | 6-2 | -11.5 (-114) | -14.5 | -12 ($500) | 59% / 75% | 1171 | follow_move->away (250-266 fit · 311-304 fwd*); rlm_quiet->away (47-47 fit · 75-71 fwd*); money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->home (329-318 fit · 374-377 fwd*); money_moving->home (326-321 fit · 374-377 fwd*); consensus_gap->home (86-75 fit · 75-70 fwd*); pin_value->home (163-150 fit · 211-190 fwd*); pin_move->home (195-216 fit · 249-243 fwd*) |
| Thu 19:30 | USM@MCN | total | under **SPLIT** | +0 | 4-3 | 152.5 (-105) | 154.5 | 150.5 ($250) | 35% / 25% | 1171 | follow_move->under (301-305 fit · 380-378 fwd*); rlm_quiet->under (88-108 fit · 172-175 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->over (328-345 fit · 420-416 fwd*); money_moving->over (323-353 fit · 425-418 fwd*); pin_value->under (181-161 fit · 232-214 fwd*); pin_move->under (202-195 fit · 253-263 fwd*) |
| Thu 20:00 | AFA@PEAY | spread | home **SPLIT** | +0 | 4-3 | -7.5 (-110) | -6.5 | -8 ($1,500) | 44% / 42% | 2080 | follow_move->home (250-266 fit · 311-304 fwd*); rlm_quiet->home (47-47 fit · 75-71 fwd*); money_level->away (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*); pin_value->home (163-150 fit · 211-190 fwd*); pin_move->home (195-216 fit · 249-243 fwd*) |
| Thu 20:00 | NICH@RICE | spread | home **SPLIT** | +0 | 3-2 | -11.5 (-110) | -11.5 | -12 ($500) | 63% / 58% | 1050 | money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*); pin_value->home (163-150 fit · 211-190 fwd*); pin_move->home (195-216 fit · 249-243 fwd*) |
| Thu 20:00 | NICH@RICE | moneyline | home **SPLIT** | +0 | 2-2 | -690 (-690) | -690 | -771 ($500) | 98% / 97% | 1050 | money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); consensus_gap->home (141-279 fit · 231-177 fwd*) |
| Thu 20:00 | L-IL@HOW | spread | home **SPLIT** | +0 | 4-2 | 2.5 (-122) | 1.5 |  | 54% / 64% | 1277 | money_delta->away (125-128 fit · 109-117 fwd*); follow_move->away (250-266 fit · 311-304 fwd*); money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->home (329-318 fit · 374-377 fwd*); money_moving->home (326-321 fit · 374-377 fwd*); consensus_gap->home (86-75 fit · 75-70 fwd*) |
| Thu 20:00 | L-IL@HOW | moneyline | away **SPLIT** | +0 | 4-3 | -125 (-125) | -130 |  | 65% / 72% | 1277 | money_delta->home (50-169 fit · 91-197 fwd*); follow_move->home (321-205 fit · 364-395 fwd*); rlm_quiet->home (54-110 fit · 106-258 fwd*); money_level->away (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); consensus_gap->away (141-279 fit · 231-177 fwd*) |
| Thu 19:00 | WM@DEL | moneyline | home **SPLIT** | -7.6 | 3-3 | 114 (+114) | -111 | 118 ($3,000) **retraced +1.8** | 35% / 40% | 2847 | money_delta->home (50-169 fit · 91-197 fwd*); follow_move->away (321-205 fit · 364-395 fwd*); money_level->away (423-160 fit · 557-262 fwd*); sharp_gap->home (206-331 fit · 310-440 fwd*); money_moving->home (214-321 fit · 317-430 fwd*); pin_move->away (104-106 fit · 176-181 fwd*) |
| Thu 16:00 | LAM@PORT | spread | away | +0 | 3-1 | -1.5 (-105) | -1.5 | -1 ($1,000) | 59% / 71% | 3135 | money_level->away (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*); pin_value->home (163-150 fit · 211-190 fwd*) |
| Thu 19:00 | ISU@IOWA | spread | away | +0 | 3-1 | -1.5 (-110) | -1.5 | -1.5 ($1,500) | 52% / 59% | 4473 | money_delta->home (125-128 fit · 109-117 fwd*); money_level->away (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*) |
| Thu 19:00 | WM@DEL | total | under | +0 | 4-0 | 155.5 (-114) | 155.5 | 155 ($1,500) **retraced +1** | 48% / 51% | 2847 | money_level->under (358-329 fit · 427-451 fwd*); sharp_gap->under (328-345 fit · 420-416 fwd*); money_moving->under (323-353 fit · 425-418 fwd*); pin_value->under (181-161 fit · 232-214 fwd*) |
| Thu 19:00 | LBSU@ILST | spread | away | +0 | 6-1 | 14.5 (-110) | 13.5 | 14 ($1,500) | 50% / 59% | 1479 | follow_move->home (250-266 fit · 311-304 fwd*); money_level->away (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*); consensus_gap->away (86-75 fit · 75-70 fwd*); pin_value->away (163-150 fit · 211-190 fwd*); pin_move->away (195-216 fit · 249-243 fwd*) |
| Thu 19:00 | MSM@COPP | spread | away | +0 | 3-1 | -1.5 (-104) | -1.5 | -1 ($500) | 48% / 55% | 1423 | money_level->away (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*); pin_value->home (163-150 fit · 211-190 fwd*) |
| Thu 19:00 | MSM@COPP | moneyline | home | +0 | 7-1 | -106 (-106) | 105 | -105 ($500) | 35% / 46% | 1423 | money_delta->home (50-169 fit · 91-197 fwd*); follow_move->home (321-205 fit · 364-395 fwd*); rlm_ratio->home (39-80 fit · 72-178 fwd*); money_level->away (423-160 fit · 557-262 fwd*); sharp_gap->home (206-331 fit · 310-440 fwd*); money_moving->home (214-321 fit · 317-430 fwd*); consensus_gap->home (141-279 fit · 231-177 fwd*); pin_rlm->home (39-77 fit · 55-133 fwd*) |
| Thu 19:00 | BRY@FOR | spread | home | +0 | 5-0 | -12.5 (-118) | -12.5 | -13 ($500) | 61% / 67% | 893 | money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->home (329-318 fit · 374-377 fwd*); money_moving->home (326-321 fit · 374-377 fwd*); consensus_gap->home (86-75 fit · 75-70 fwd*); pin_value->home (163-150 fit · 211-190 fwd*) |
| Thu 19:00 | UMES@VT | spread | home | +0 | 3-1 | -34.5 (-120) | -36.5 |  | 45% / 61% | 610 | follow_move->away (250-266 fit · 311-304 fwd*); money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->home (329-318 fit · 374-377 fwd*); money_moving->home (326-321 fit · 374-377 fwd*) |
| Thu 19:30 | USM@MCN | moneyline | away | +0 | 6-1 | 530 (+530) | 810 | 538 ($500) | 3% / 8% | 1171 | money_delta->away (50-169 fit · 91-197 fwd*); follow_move->away (321-205 fit · 364-395 fwd*); rlm_ratio->away (39-80 fit · 72-178 fwd*); rlm_quiet->away (54-110 fit · 106-258 fwd*); money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*) |
| Thu 20:00 | UNCA@UST | spread | away | +0 | 4-0 | 11.5 (-108) | 11.5 |  | 56% / 73% | 898 | money_level->away (320-335 fit · 389-367 fwd*); sharp_gap->away (329-318 fit · 374-377 fwd*); money_moving->away (326-321 fit · 374-377 fwd*); consensus_gap->away (86-75 fit · 75-70 fwd*) |
| Thu 20:00 | UNCA@UST | moneyline | away | +0 | 6-1 | 530 (+530) | 550 |  | 3% / 10% | 898 | follow_move->away (321-205 fit · 364-395 fwd*); rlm_ratio->away (39-80 fit · 72-178 fwd*); rlm_quiet->away (54-110 fit · 106-258 fwd*); money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->away (206-331 fit · 310-440 fwd*); money_moving->away (214-321 fit · 317-430 fwd*); consensus_gap->away (141-279 fit · 231-177 fwd*) |
| Thu 21:00 | CSF@IDST | spread | home | +0 | 6-0 | 2.5 (-120) | 2.5 | 1.5 ($1,500) | 42% / 71% | 1630 | money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->home (329-318 fit · 374-377 fwd*); money_moving->home (326-321 fit · 374-377 fwd*); consensus_gap->home (86-75 fit · 75-70 fwd*); pin_value->home (163-150 fit · 211-190 fwd*); pin_move->home (195-216 fit · 249-243 fwd*) |
| Thu 22:00 | SELA@CAL | spread | home | +0 | 4-1 | -20.5 (-106) | -18.5 |  | 63% / 82% | 868 | follow_move->home (250-266 fit · 311-304 fwd*); money_level->home (320-335 fit · 389-367 fwd*); sharp_gap->home (329-318 fit · 374-377 fwd*); money_moving->home (326-321 fit · 374-377 fwd*); consensus_gap->away (86-75 fit · 75-70 fwd*) |
| Thu 22:00 | SELA@CAL | moneyline | home | +0 | 4-1 | -4500 (-4500) | -3500 |  | 98% / 100% | 868 | follow_move->home (321-205 fit · 364-395 fwd*); money_level->home (423-160 fit · 557-262 fwd*); sharp_gap->home (206-331 fit · 310-440 fwd*); money_moving->home (214-321 fit · 317-430 fwd*); consensus_gap->away (141-279 fit · 231-177 fwd*) |
| Thu 19:00 | UMES@VT | total | over | -2.8 | 3-1 | 132.5 (-110) | 132.5 |  | 74% / 93% | 610 | money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->over (328-345 fit · 420-416 fwd*); money_moving->over (323-353 fit · 425-418 fwd*); consensus_gap->under (107-102 fit · 102-85 fwd*) |
| Thu 22:00 | SELA@CAL | total | over | -2.8 | 1-1 | 143.5 (-110) | 143.5 |  | 79% / 79% | 868 | money_level->over (358-329 fit · 427-451 fwd*); consensus_gap->under (107-102 fit · 102-85 fwd*) |
| Thu 20:00 | UNCA@UST | total | over | -5.4 | 3-1 | 151.5 (-108) | 151.5 |  | 66% / 68% | 898 | money_delta->under (147-135 fit · 177-144 fwd*); money_level->over (358-329 fit · 427-451 fwd*); sharp_gap->over (328-345 fit · 420-416 fwd*); money_moving->over (323-353 fit · 425-418 fwd*) |

