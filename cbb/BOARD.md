# CBB board

Generated 2026-12-20 00:05 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | CLEM@CIN | moneyline | away | Pinnacle | 264 (other side moved) | — | 270 | 2% | 4.0 | 141-167 fit · 219-284 fwd |
| PINNACLE moved vs public | USU@TLSA | moneyline | home | Pinnacle | 567 -> 515 | — | 550 | 3% | 4.33 | 141-167 fit · 219-284 fwd |
| FanDuel moved vs public | BAY@WASH | moneyline | home | FanDuel | 270 -> 250 | — | 250 | 3% | 3.33 | 203-228 fit · 312-404 fwd |
| FanDuel moved vs public | BYU@SDSU | total | over | FanDuel | 156.5 -> 157.5 |  | 157.5 | 18% | 1.56 | 203-228 fit · 312-404 fwd |
| FanDuel moved vs public | CLEM@CIN | moneyline | away | FanDuel | 290 -> 270 | — | 270 | 2% | 4.0 | 203-228 fit · 312-404 fwd |
| FanDuel moved vs public | USU@TLSA | moneyline | home | FanDuel | 590 -> 550 | — | 550 | 3% | 4.33 | 203-228 fit · 312-404 fwd |
| FanDuel moved vs public | WSU@SEA | spread | away | FanDuel | 5.5 -> 4.5 |  | 4.5 | 32% | 1.59 | 203-228 fit · 312-404 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 20:00 | CARK@ORU | moneyline | away **SPLIT** | +5.6 | 4-2 | -130 (-130) | -135 | -137 ($1,000) | 75% / 95% | 999 | follow_move->home (321-205 fit · 460-479 fwd*); rlm_quiet->home (54-110 fit · 128-322 fwd*); money_level->away (423-160 fit · 710-305 fwd*); sharp_gap->away (206-331 fit · 399-534 fwd*); money_moving->away (214-321 fit · 404-526 fwd*); pin_move->away (104-106 fit · 212-221 fwd*) |
| Sat 20:00 | CARK@ORU | total | over **SPLIT** | +4.4 | 5-3 | 151.5 (-110) | 147.5 | 152.5 ($500) | 25% / 23% | 999 | money_delta->over (147-135 fit · 209-184 fwd*); follow_move->over (301-305 fit · 487-457 fwd*); rlm_quiet->over (88-108 fit · 208-202 fwd*); money_level->under (358-329 fit · 538-560 fwd*); sharp_gap->under (328-345 fit · 526-520 fwd*); money_moving->under (323-353 fit · 524-528 fwd*); pin_value->over (181-161 fit · 310-263 fwd*); pin_move->over (202-195 fit · 332-320 fwd*) |
| Sat 22:00 | BAY@WASH | total | over **SPLIT** | +2.5 | 4-2 | 148.5 (-106) | 146.5 | 149 ($1,500) | 93% / 89% | 1681 | follow_move->over (301-305 fit · 487-457 fwd*); money_level->over (358-329 fit · 538-560 fwd*); sharp_gap->under (328-345 fit · 526-520 fwd*); money_moving->under (323-353 fit · 524-528 fwd*); pin_value->over (181-161 fit · 310-263 fwd*); pin_move->over (202-195 fit · 332-320 fwd*) |
| Sat 20:30 | DEP@SJU | total | under **SPLIT** | +1.9 | 3-3 | 146.5 (-110) | 142.5 | 146.5 ($1,500) | 9% / 14% | 3296 | money_delta->under (147-135 fit · 209-184 fwd*); follow_move->over (301-305 fit · 487-457 fwd*); money_level->over (358-329 fit · 538-560 fwd*); sharp_gap->under (328-345 fit · 526-520 fwd*); money_moving->under (323-353 fit · 524-528 fwd*); pin_move->over (202-195 fit · 332-320 fwd*) |
| Sun 13:00 | NW@OKST | total | over | +6.3 | 1-0 | 147.5 (-115) | 147.5 |  | 0% / 0% | 40 | consensus_gap->over (107-102 fit · 139-107 fwd*) |
| Sun 13:00 | HOU@FSU | total | under | +6.3 | 1-0 | 150.5 (-110) | 150.5 |  | 0% / 0% | 65 | consensus_gap->under (107-102 fit · 139-107 fwd*) |
| Sun 18:00 | FAU@CSU | total | under | +6.3 | 2-0 | 157.5 (-110) | 158 |  | 0% / 0% | 40 | follow_move->under (301-305 fit · 487-457 fwd*); consensus_gap->under (107-102 fit · 139-107 fwd*) |
| Sun 19:00 | USD@ASU | total | over | +6.3 | 1-0 | 140.5 (-110) | 140.5 |  | 0% / 0% |  | consensus_gap->over (107-102 fit · 139-107 fwd*) |
| Sun 22:00 | UCI@HAW | total | over | +6.3 | 2-0 | 141.5 (-106) | 140.5 |  | 0% / 0% |  | follow_move->over (301-305 fit · 487-457 fwd*); consensus_gap->over (107-102 fit · 139-107 fwd*) |
| Sat 20:30 | USU@TLSA | moneyline | home | +5.6 | 9-1 | 550 (+550) | 590 | 515 ($1,000) | 3% / 13% | 3296 | money_delta->home (50-169 fit · 107-236 fwd*); follow_move->home (321-205 fit · 460-479 fwd*); rlm_ratio->home (39-80 fit · 84-207 fwd*); rlm_quiet->home (54-110 fit · 128-322 fwd*); money_level->away (423-160 fit · 710-305 fwd*); sharp_gap->home (206-331 fit · 399-534 fwd*); money_moving->home (214-321 fit · 404-526 fwd*); pin_value->home (18-55 fit · 24-59 fwd*); pin_move->home (104-106 fit · 212-221 fwd*); pin_rlm->home (39-77 fit · 64-163 fwd*) |
| Sat 22:00 | BYU@SDSU | total | over | +3.6 | 5-1 | 157.5 (-110) | 156.5 |  | 18% / 28% | 3241 | follow_move->over (301-305 fit · 487-457 fwd*); rlm_ratio->over (122-104 fit · 176-149 fwd*); rlm_quiet->over (88-108 fit · 208-202 fwd*); money_level->under (358-329 fit · 538-560 fwd*); sharp_gap->over (328-345 fit · 526-520 fwd*); money_moving->over (323-353 fit · 524-528 fwd*) |
| Sun 15:00 | UVA@CONN | spread | home | +1.3 | 1-0 | -2.5 (-120) | -2.5 |  | 0% / 0% | 111 | consensus_gap->home (86-75 fit · 97-81 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 19:30 | WSU@SEA | total | over **SPLIT** | +0 | 3-2 | 141.5 (-115) | 142.5 |  | 96% / 98% | 1135 | follow_move->under (301-305 fit · 487-457 fwd*); rlm_quiet->under (88-108 fit · 208-202 fwd*); money_level->over (358-329 fit · 538-560 fwd*); sharp_gap->over (328-345 fit · 526-520 fwd*); money_moving->over (323-353 fit · 524-528 fwd*) |
| Sat 20:00 | VILL@CREI | spread | home **SPLIT** | +0 | 5-2 | -5.5 (-115) | -6.5 | -6 ($1,500) | 51% / 60% | 3089 | money_delta->away (125-128 fit · 146-154 fwd*); follow_move->away (250-266 fit · 395-376 fwd*); money_level->home (320-335 fit · 512-464 fwd*); sharp_gap->home (329-318 fit · 479-481 fwd*); money_moving->home (326-321 fit · 483-477 fwd*); pin_value->home (163-150 fit · 265-237 fwd*); pin_move->home (195-216 fit · 317-304 fwd*) |
| Sat 20:00 | VILL@CREI | moneyline | home **SPLIT** | +0 | 2-2 | -245 (-245) | -240 | -253 ($1,500) | 94% / 92% | 3089 | follow_move->home (321-205 fit · 460-479 fwd*); money_level->home (423-160 fit · 710-305 fwd*); sharp_gap->away (206-331 fit · 399-534 fwd*); money_moving->away (214-321 fit · 404-526 fwd*) |
| Sat 20:00 | CARK@ORU | spread | away **SPLIT** | +0 | 3-2 | -2.5 (-102) | -2.5 | -2 ($1,000) | 35% / 46% | 999 | money_delta->away (125-128 fit · 146-154 fwd*); money_level->home (320-335 fit · 512-464 fwd*); sharp_gap->away (329-318 fit · 479-481 fwd*); money_moving->away (326-321 fit · 483-477 fwd*); pin_value->home (163-150 fit · 265-237 fwd*) |
| Sat 20:30 | DEP@SJU | spread | home **SPLIT** | +0 | 4-2 | -10.5 (-120) | -12.5 | -11.5 ($3,000) | 80% / 86% | 3296 | follow_move->away (250-266 fit · 395-376 fwd*); rlm_quiet->away (47-47 fit · 98-96 fwd*); money_level->home (320-335 fit · 512-464 fwd*); sharp_gap->home (329-318 fit · 479-481 fwd*); money_moving->home (326-321 fit · 483-477 fwd*); pin_value->home (163-150 fit · 265-237 fwd*) |
| Sat 20:30 | DEP@SJU | moneyline | away **SPLIT** | +0 | 2-2 | 480 (+480) | 570 | 515 ($3,000) | 1% / 1% | 3115 | follow_move->away (321-205 fit · 460-479 fwd*); rlm_quiet->away (54-110 fit · 128-322 fwd*); money_level->home (423-160 fit · 710-305 fwd*); consensus_gap->home (141-279 fit · 280-226 fwd*) |
| Sat 21:00 | CLEM@CIN | moneyline | away **SPLIT** | +0 | 7-2 | 270 (+270) | 290 | 264 ($3,000) | 2% / 8% | 2529 | money_delta->away (50-169 fit · 107-236 fwd*); follow_move->away (321-205 fit · 460-479 fwd*); rlm_ratio->away (39-80 fit · 84-207 fwd*); rlm_quiet->away (54-110 fit · 128-322 fwd*); money_level->home (423-160 fit · 710-305 fwd*); sharp_gap->away (206-331 fit · 399-534 fwd*); money_moving->away (214-321 fit · 404-526 fwd*); consensus_gap->home (141-279 fit · 280-226 fwd*); pin_rlm->away (39-77 fit · 64-163 fwd*) |
| Sat 21:00 | CSB@LMU | spread | away **SPLIT** | +0 | 3-2 | 6.5 (-102) | 6.5 | 7 ($1,000) | 46% / 54% | 807 | money_level->away (320-335 fit · 512-464 fwd*); sharp_gap->away (329-318 fit · 479-481 fwd*); money_moving->away (326-321 fit · 483-477 fwd*); pin_value->home (163-150 fit · 265-237 fwd*); pin_move->home (195-216 fit · 317-304 fwd*) |
| Sat 22:00 | BAY@WASH | moneyline | home **SPLIT** | +0 | 6-2 | 250 (+250) | 270 | 289 ($3,000) | 3% / 10% | 1544 | money_delta->home (50-169 fit · 107-236 fwd*); follow_move->home (321-205 fit · 460-479 fwd*); rlm_ratio->home (39-80 fit · 84-207 fwd*); rlm_quiet->home (54-110 fit · 128-322 fwd*); money_level->away (423-160 fit · 710-305 fwd*); sharp_gap->home (206-331 fit · 399-534 fwd*); money_moving->home (214-321 fit · 404-526 fwd*); consensus_gap->away (141-279 fit · 280-226 fwd*) |
| Sat 22:00 | BYU@SDSU | moneyline | home **SPLIT** | +0 | 3-2 | 202 (+202) | 160 |  | 5% / 7% | 3064 | money_delta->home (50-169 fit · 107-236 fwd*); follow_move->away (321-205 fit · 460-479 fwd*); money_level->away (423-160 fit · 710-305 fwd*); sharp_gap->home (206-331 fit · 399-534 fwd*); money_moving->home (214-321 fit · 404-526 fwd*) |
| Sun 13:00 | HOU@FSU | moneyline | away **SPLIT** | +0 | 2-2 | -950 (-950) | -720 |  | 96% / 70% | 75 | follow_move->away (321-205 fit · 460-479 fwd*); money_level->away (423-160 fit · 710-305 fwd*); sharp_gap->home (206-331 fit · 399-534 fwd*); money_moving->home (214-321 fit · 404-526 fwd*) |
| Sat 21:00 | CLEM@CIN | total | under **SPLIT** | -0.6 | 3-3 | 139.5 (-110) | 139.5 | 140.5 ($1,500) | 9% / 44% | 2680 | money_delta->under (147-135 fit · 209-184 fwd*); money_level->over (358-329 fit · 538-560 fwd*); sharp_gap->under (328-345 fit · 526-520 fwd*); money_moving->under (323-353 fit · 524-528 fwd*); pin_value->over (181-161 fit · 310-263 fwd*); pin_move->over (202-195 fit · 332-320 fwd*) |
| Sat 20:00 | VILL@CREI | total | over **SPLIT** | -2.5 | 4-2 | 148.5 (-110) | 147.5 | 147.5 ($750) | 71% / 76% | 3089 | follow_move->over (301-305 fit · 487-457 fwd*); money_level->over (358-329 fit · 538-560 fwd*); sharp_gap->over (328-345 fit · 526-520 fwd*); money_moving->over (323-353 fit · 524-528 fwd*); pin_value->under (181-161 fit · 310-263 fwd*); pin_move->under (202-195 fit · 332-320 fwd*) |
| Sat 21:00 | CSB@LMU | moneyline | away **SPLIT** | -5.6 | 3-3 | 240 (+240) | 225 | 250 ($1,000) | 2% / 18% | 807 | money_delta->away (50-169 fit · 107-236 fwd*); follow_move->home (321-205 fit · 460-479 fwd*); money_level->home (423-160 fit · 710-305 fwd*); sharp_gap->away (206-331 fit · 399-534 fwd*); money_moving->away (214-321 fit · 404-526 fwd*); pin_move->home (104-106 fit · 212-221 fwd*) |
| Sat 19:30 | WSU@SEA | spread | away | +0 | 6-0 | 4.5 (-110) | 5.5 |  | 32% / 51% | 1135 | money_delta->away (125-128 fit · 146-154 fwd*); follow_move->away (250-266 fit · 395-376 fwd*); rlm_ratio->away (42-44 fit · 52-48 fwd*); money_level->away (320-335 fit · 512-464 fwd*); sharp_gap->away (329-318 fit · 479-481 fwd*); money_moving->away (326-321 fit · 483-477 fwd*) |
| Sat 19:30 | WSU@SEA | moneyline | away | +0 | 3-1 | 160 (+160) | 188 |  | 10% / 10% | 1135 | money_delta->away (50-169 fit · 107-236 fwd*); follow_move->away (321-205 fit · 460-479 fwd*); rlm_quiet->away (54-110 fit · 128-322 fwd*); money_level->home (423-160 fit · 710-305 fwd*) |
| Sat 20:00 | WYO@PORT | spread | away | +0 | 4-1 | -10.5 (-102) | -8.5 | -9.5 ($1,000) **retraced +1** | 45% / 64% | 1176 | follow_move->away (250-266 fit · 395-376 fwd*); money_level->away (320-335 fit · 512-464 fwd*); sharp_gap->away (329-318 fit · 479-481 fwd*); money_moving->away (326-321 fit · 483-477 fwd*); pin_value->home (163-150 fit · 265-237 fwd*) |
| Sat 20:00 | WYO@PORT | moneyline | away | +0 | 3-1 | -520 (-520) | -425 | -499 ($1,000) **retraced +1.7** | 97% / 98% | 1176 | follow_move->away (321-205 fit · 460-479 fwd*); money_level->away (423-160 fit · 710-305 fwd*); sharp_gap->away (206-331 fit · 399-534 fwd*); money_moving->home (214-321 fit · 404-526 fwd*) |
| Sat 20:30 | USU@TLSA | spread | home | +0 | 2-1 | 12.5 (-120) | 12.5 | 11 ($1,000) | 35% / 35% | 3296 | money_level->away (320-335 fit · 512-464 fwd*); pin_value->home (163-150 fit · 265-237 fwd*); pin_move->home (195-216 fit · 317-304 fwd*) |
| Sat 20:30 | USU@TLSA | total | over | +0 | 4-1 | 154.5 (-115) | 150.5 | 154.5 ($500) **retraced +2.5** | 68% / 76% | 3296 | follow_move->over (301-305 fit · 487-457 fwd*); money_level->over (358-329 fit · 538-560 fwd*); sharp_gap->over (328-345 fit · 526-520 fwd*); money_moving->over (323-353 fit · 524-528 fwd*); pin_move->under (202-195 fit · 332-320 fwd*) |
| Sat 21:00 | CLEM@CIN | spread | away | +0 | 4-1 | 7.5 (-102) | 8.5 | 7.5 ($3,000) | 43% / 47% | 2680 | money_delta->away (125-128 fit · 146-154 fwd*); follow_move->away (250-266 fit · 395-376 fwd*); money_level->home (320-335 fit · 512-464 fwd*); sharp_gap->away (329-318 fit · 479-481 fwd*); money_moving->away (326-321 fit · 483-477 fwd*) |
| Sat 21:00 | CSB@LMU | total | under | +0 | 3-1 | 148.5 (-110) | 151.5 | 148.5 ($500) | 14% / 14% | 807 | follow_move->under (301-305 fit · 487-457 fwd*); rlm_quiet->under (88-108 fit · 208-202 fwd*); money_level->over (358-329 fit · 538-560 fwd*); pin_move->under (202-195 fit · 332-320 fwd*) |
| Sat 22:00 | BAY@WASH | spread | away | +0 | 5-0 | -7.5 (-110) | -7.5 | -8 ($3,000) | 37% / 69% | 1681 | money_delta->away (125-128 fit · 146-154 fwd*); money_level->away (320-335 fit · 512-464 fwd*); sharp_gap->away (329-318 fit · 479-481 fwd*); money_moving->away (326-321 fit · 483-477 fwd*); pin_value->away (163-150 fit · 265-237 fwd*) |
| Sat 22:00 | BYU@SDSU | spread | away | +0 | 4-1 | -6.5 (-102) | -4.5 |  | 68% / 69% | 3241 | money_delta->home (125-128 fit · 146-154 fwd*); follow_move->away (250-266 fit · 395-376 fwd*); money_level->away (320-335 fit · 512-464 fwd*); sharp_gap->away (329-318 fit · 479-481 fwd*); money_moving->away (326-321 fit · 483-477 fwd*) |
| Sun 12:00 | ARMY@RUTG | spread | away | +0 | 1-0 | 24.5 (-110) | 25.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 395-376 fwd*) |
| Sun 12:00 | ARMY@RUTG | moneyline | away | +0 | 1-0 | 2200 (+2200) | 2500 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 460-479 fwd*) |
| Sun 13:00 | HOU@FSU | spread | away | +0 | 1-0 | -12.5 (-110) | -11.5 |  | 0% / 0% | 65 | follow_move->away (250-266 fit · 395-376 fwd*) |
| Sun 14:00 | SHU@DART | moneyline | home | +0 | 1-1 | -194 (-194) | -191 |  | 0% / 0% |  | follow_move->home (321-205 fit · 460-479 fwd*); consensus_gap->away (141-279 fit · 280-226 fwd*) |
| Sun 14:00 | IDST@NDSU | spread | away | +0 | 1-0 | 7.5 (-102) | 8.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 395-376 fwd*) |
| Sun 15:00 | UVA@CONN | total | under | +0 | 1-0 | 143.5 (-110) | 145.5 |  | 0% / 0% | 90 | follow_move->under (301-305 fit · 487-457 fwd*) |
| Sun 15:00 | UVA@CONN | moneyline | home | +0 | 1-1 | -150 (-150) | -128 |  | 0% / 0% | 111 | follow_move->home (321-205 fit · 460-479 fwd*); consensus_gap->away (141-279 fit · 280-226 fwd*) |
| Sun 18:00 | FAU@CSU | spread | home | +0 | 1-0 | -5.5 (-105) | -5 |  | 0% / 0% | 40 | follow_move->home (250-266 fit · 395-376 fwd*) |
| Sun 18:00 | FAU@CSU | moneyline | home | +0 | 2-0 | -220 (-220) | -214 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 460-479 fwd*); consensus_gap->home (141-279 fit · 280-226 fwd*) |
| Sun 18:00 | UND@MTST | spread | home | +0 | 1-0 | -11.5 (-110) | -9.5 |  | 0% / 0% |  | follow_move->home (250-266 fit · 395-376 fwd*) |
| Sun 19:00 | KENT@NEOM | total | under | +0 | 1-0 | 144.5 (-105) | 145.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 487-457 fwd*) |
| Sun 19:30 | ILL@MIZZ | spread | home | +0 | 1-0 | 20.5 (-110) | 21.5 |  | 0% / 0% | 111 | follow_move->home (250-266 fit · 395-376 fwd*) |
| Sun 19:30 | ILL@MIZZ | total | under | +0 | 1-0 | 168.5 (-105) | 169.5 |  | 0% / 0% | 75 | follow_move->under (301-305 fit · 487-457 fwd*) |
| Sun 19:30 | ILL@MIZZ | moneyline | home | +0 | 1-0 | 1600 (+1600) | 2000 |  | 0% / 0% | 75 | follow_move->home (321-205 fit · 460-479 fwd*) |
| Sun 20:30 | NEV@L-IL | spread | home | +0 | 1-0 | 7.5 (-110) | 8.5 |  | 0% / 0% |  | follow_move->home (250-266 fit · 395-376 fwd*) |
| Sun 20:30 | NEV@L-IL | total | under | +0 | 1-0 | 141.5 (-105) | 142.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 487-457 fwd*) |
| Sun 20:30 | NEV@L-IL | moneyline | away | +0 | 1-1 | -315 (-315) | -309 |  | 0% / 0% |  | follow_move->away (321-205 fit · 460-479 fwd*); consensus_gap->home (141-279 fit · 280-226 fwd*) |
| Sun 22:00 | UCI@HAW | moneyline | away | +0 | 1-0 | -113 (-113) | -108 |  | 0% / 0% |  | follow_move->away (321-205 fit · 460-479 fwd*) |
| Sun 14:00 | SHU@DART | spread | home | -1.3 | 1-1 | -4.5 (-110) | -3.5 |  | 0% / 0% |  | follow_move->home (250-266 fit · 395-376 fwd*); consensus_gap->away (86-75 fit · 97-81 fwd*) |
| Sun 14:00 | NIAG@DUQ | spread | away | -1.3 | 1-1 | 16.5 (-102) | 17.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 395-376 fwd*); consensus_gap->home (86-75 fit · 97-81 fwd*) |
| Sun 16:00 | MRST@TENN | spread | away | -1.3 | 1-1 | 28.5 (-110) | 29.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 395-376 fwd*); consensus_gap->home (86-75 fit · 97-81 fwd*) |
| Sun 16:00 | NKU@HARV | spread | home | -1.3 | 1-1 | -6.5 (-110) | -5.5 |  | 0% / 0% |  | follow_move->home (250-266 fit · 395-376 fwd*); consensus_gap->away (86-75 fit · 97-81 fwd*) |
| Sat 20:00 | WYO@PORT | total | over | -1.9 | 4-1 | 150.5 (-110) | 149.5 | 150.5 ($500) | 52% / 62% | 1176 | money_delta->under (147-135 fit · 209-184 fwd*); follow_move->over (301-305 fit · 487-457 fwd*); money_level->over (358-329 fit · 538-560 fwd*); sharp_gap->over (328-345 fit · 526-520 fwd*); money_moving->over (323-353 fit · 524-528 fwd*) |
| Sun 14:00 | SHU@DART | total | over | -6.3 | 1-1 | 154.5 (-115) | 153.5 |  | 0% / 0% |  | follow_move->over (301-305 fit · 487-457 fwd*); consensus_gap->under (107-102 fit · 139-107 fwd*) |
| Sun 16:00 | MRST@TENN | total | under | -6.3 | 1-1 | 130.5 (-110) | 131.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 487-457 fwd*); consensus_gap->over (107-102 fit · 139-107 fwd*) |
| Sun 16:00 | NKU@HARV | total | under | -6.3 | 1-1 | 139.5 (-105) | 140.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 487-457 fwd*); consensus_gap->over (107-102 fit · 139-107 fwd*) |
| Sun 17:00 | UTU@CSF | total | under | -6.3 | 1-1 | 166.5 (-110) | 168.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 487-457 fwd*); consensus_gap->over (107-102 fit · 139-107 fwd*) |

