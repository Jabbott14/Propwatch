# CBB board

Generated 2026-12-20 12:55 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | FAU@CSU | moneyline | away | Pinnacle | 183 -> 184 | — | 184 | 7% | 1.57 | 141-167 fit · 223-297 fwd |
| PINNACLE moved vs public | NKU@HARV | moneyline | away | Pinnacle | 224 -> 227 | — | 225 | 6% | 6.83 | 141-167 fit · 223-297 fwd |
| PINNACLE moved vs public | UND@MTST | moneyline | away | Pinnacle | 503 -> 474 | — | 470 | 3% | 4.67 | 141-167 fit · 223-297 fwd |
| PINNACLE moved vs public | USD@ASU | moneyline | away | Pinnacle | 672 -> 690 | — | 720 | 4% | 16.0 | 141-167 fit · 223-297 fwd |
| FanDuel moved vs public | BU@MASSL | moneyline | home | FanDuel | 105 -> -110 |  | -110 | 42% | 1.6 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | COOK@UNT | moneyline | away | FanDuel | 525 -> 470 |  | 470 | 1% | 65.0 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | FDU@NEB | total | under | FanDuel | 150.5 -> 148.5 |  | 148.5 | 32% | 1.25 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | ILL@MIZZ | moneyline | home | FanDuel | 2000 -> 1600 |  | 1600 | 2% | 3.0 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | JKST@SLU | total | under | FanDuel | 160.5 -> 158.5 |  | 158.5 | 21% | 2.52 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | LEH@FIU | moneyline | away | FanDuel | 525 -> 420 |  | 420 | 2% | 26.0 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | MAN@UNH | total | under | FanDuel | 144.5 -> 142.5 |  | 142.5 | 14% | 3.29 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | UND@MTST | moneyline | away | FanDuel | 520 -> 470 | — | 470 | 3% | 4.67 | 203-228 fit · 318-424 fwd |
| FanDuel moved vs public | UVA@CONN | total | under | FanDuel | 145.5 -> 143.5 |  | 143.5 | 12% | 2.25 | 203-228 fit · 318-424 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | BU@MASSL | total | under **SPLIT** | +6.5 | 3-2 | 140.5 (-105) | 138.5 |  | 8% / 11% | 348 | follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); consensus_gap->under (107-102 fit · 142-109 fwd*) |
| Sun 14:00 | SHU@DART | moneyline | away **SPLIT** | +4.6 | 4-3 | 150 (+150) | 157 | 136 ($1,000) | 7% / 4% | 272 | follow_move->away (321-205 fit · 475-500 fwd*); rlm_quiet->away (54-110 fit · 135-334 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); pin_value->away (18-55 fit · 26-60 fwd*); pin_move->away (104-106 fit · 217-229 fwd*) |
| Sun 17:00 | UTU@CSF | moneyline | home **SPLIT** | +4.6 | 3-2 | -450 (-450) | -320 | -449 ($1,000) | 93% / 86% | 282 | follow_move->home (321-205 fit · 475-500 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*); pin_move->home (104-106 fit · 217-229 fwd*) |
| Sun 15:00 | SOU@CAL | total | over **SPLIT** | +4.3 | 4-3 | 155.5 (-110) | 157.5 |  | 70% / 74% | 227 | money_delta->under (147-135 fit · 215-188 fwd*); follow_move->under (301-305 fit · 505-474 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 13:00 | NW@OKST | total | under **SPLIT** | +2.5 | 3-2 | 148.5 (-110) | 147.5 | 148 ($500) | 11% / 13% | 439 | follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); pin_value->under (181-161 fit · 318-270 fwd*) |
| Sun 14:00 | SHU@DART | total | under **SPLIT** | +2.5 | 3-2 | 155.5 (-110) | 153.5 | 154.5 ($500) | 32% / 34% | 272 | follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); pin_value->under (181-161 fit · 318-270 fwd*) |
| Sun 13:00 | DEL@BRY | total | over | +6.5 | 4-0 | 135.5 (-115) | 135.5 |  | 89% / 92% | 590 | money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 21:00 | HOW@UTEP | total | under | +6.5 | 3-1 | 141.5 (-110) | 141.5 |  | 2% / 6% | 191 | money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); consensus_gap->under (107-102 fit · 142-109 fwd*) |
| Sun 18:00 | UND@MTST | moneyline | away | +4.6 | 7-1 | 470 (+470) | 520 | 474 ($1,000) | 3% / 14% | 222 | follow_move->away (321-205 fit · 475-500 fwd*); rlm_ratio->away (39-80 fit · 87-218 fwd*); rlm_quiet->away (54-110 fit · 135-334 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*); pin_move->away (104-106 fit · 217-229 fwd*); pin_rlm->away (39-77 fit · 66-174 fwd*) |
| Sun 15:00 | UVA@CONN | total | under | +4.3 | 6-1 | 143.5 (-110) | 145.5 |  | 12% / 27% | 1100 | money_delta->under (147-135 fit · 215-188 fwd*); follow_move->under (301-305 fit · 505-474 fwd*); rlm_ratio->under (122-104 fit · 178-156 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*) |
| Sun 15:00 | JKST@SLU | total | under | +4.3 | 6-0 | 158.5 (-105) | 160.5 |  | 21% / 53% | 227 | money_delta->under (147-135 fit · 215-188 fwd*); follow_move->under (301-305 fit · 505-474 fwd*); rlm_ratio->under (122-104 fit · 178-156 fwd*); money_level->under (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*) |
| Sun 16:00 | MRST@TENN | total | under | +2.5 | 3-1 | 131.5 (-110) | 131.5 | 131 ($500) | 9% / 10% | 222 | money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); pin_value->under (181-161 fit · 318-270 fwd*) |
| Sun 16:30 | PRST@ORE | total | over | +2.5 | 5-0 | 155.5 (-110) | 154.5 | 156 ($500) | 67% / 68% | 302 | follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*); pin_value->over (181-161 fit · 318-270 fwd*) |
| Sun 19:00 | USD@ASU | total | over | +2.5 | 4-0 | 140.5 (-110) | 140.5 | 141 ($500) | 93% / 95% | 252 | money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*); pin_value->over (181-161 fit · 318-270 fwd*) |
| Sun 12:00 | SIE@COLG | spread | home | +1.6 | 1-0 | 4.5 (-120) | 4.5 |  | 0% / 0% | 555 | consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 14:00 | ALCN@MINN | spread | home | +1.6 | 4-1 | -35.5 (-118) | -37.5 |  | 49% / 59% | 212 | follow_move->away (250-266 fit · 402-390 fwd*); money_level->home (320-335 fit · 527-480 fwd*); sharp_gap->home (329-318 fit · 494-496 fwd*); money_moving->home (326-321 fit · 498-492 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 16:30 | PRST@ORE | spread | home | +1.6 | 2-0 | -13.5 (-120) | -13.5 | -14.5 ($1,000) | 0% / 0% | 302 | consensus_gap->home (86-75 fit · 100-83 fwd*); pin_value->home (163-150 fit · 272-247 fwd*) |
| Sun 17:00 | UTU@CSF | spread | home | +1.6 | 4-0 | -8.5 (-120) | -7.5 | -10 ($1,000) | 0% / 0% | 282 | follow_move->home (250-266 fit · 402-390 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*); pin_value->home (163-150 fit · 272-247 fwd*); pin_move->home (195-216 fit · 325-312 fwd*) |
| Sun 20:30 | NEV@L-IL | spread | home | +1.6 | 1-0 | 8.5 (-120) | 8.5 |  | 0% / 0% | 292 | consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 14:00 | IDST@NDSU | total | over | +0.3 | 6-1 | 153.5 (-110) | 152.5 | 154 ($500) | 66% / 72% | 252 | money_delta->under (147-135 fit · 215-188 fwd*); follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*); pin_value->over (181-161 fit · 318-270 fwd*); pin_move->over (202-195 fit · 345-327 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 12:00 | ARMY@RUTG | moneyline | home **SPLIT** | +0 | 4-2 | -8000 (-8000) | -20000 |  | 96% / 100% | 252 | follow_move->away (321-205 fit · 475-500 fwd*); rlm_quiet->away (54-110 fit · 135-334 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 12:00 | NHC@BC | total | over **SPLIT** | +0 | 2-2 | 126.5 (-115) | 125.5 |  | 95% / 92% | 262 | follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*) |
| Sun 13:00 | MAN@UNH | moneyline | home **SPLIT** | +0 | 4-3 | -115 (-115) | -120 |  | 80% / 86% | 403 | money_delta->away (50-169 fit · 114-249 fwd*); follow_move->away (321-205 fit · 475-500 fwd*); rlm_quiet->away (54-110 fit · 135-334 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 14:00 | LEH@FIU | moneyline | away **SPLIT** | +0 | 4-2 | 420 (+420) | 525 |  | 2% / 52% | 237 | follow_move->away (321-205 fit · 475-500 fwd*); rlm_ratio->away (39-80 fit · 87-218 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 14:00 | UVM@RMU | moneyline | home **SPLIT** | +0 | 3-3 | -104 (-104) | 105 |  | 41% / 17% | 302 | money_delta->home (50-169 fit · 114-249 fwd*); follow_move->home (321-205 fit · 475-500 fwd*); rlm_quiet->home (54-110 fit · 135-334 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*) |
| Sun 15:00 | UVA@CONN | moneyline | away **SPLIT** | +0 | 4-2 | 136 (+136) | 106 |  | 16% / 60% | 1040 | money_delta->away (50-169 fit · 114-249 fwd*); follow_move->home (321-205 fit · 475-500 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 15:00 | SOU@CAL | moneyline | home **SPLIT** | +0 | 4-2 | -8000 (-8000) | -10000 |  | 99% / 100% | 227 | follow_move->away (321-205 fit · 475-500 fwd*); rlm_quiet->away (54-110 fit · 135-334 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 16:00 | NKU@HARV | total | over **SPLIT** | +0 | 3-2 | 138.5 (-110) | 140.5 | 138.5 ($500) | 85% / 89% | 201 | follow_move->under (301-305 fit · 505-474 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*) |
| Sun 18:00 | FAU@CSU | moneyline | home **SPLIT** | +0 | 3-3 | -220 (-220) | -214 | -218 ($1,000) | 93% / 89% | 302 | follow_move->home (321-205 fit · 475-500 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*); pin_rlm->away (39-77 fit · 66-174 fwd*) |
| Sun 19:00 | KENT@NEOM | total | over **SPLIT** | +0 | 3-2 | 144.5 (-115) | 145.5 |  | 86% / 93% | 186 | follow_move->under (301-305 fit · 505-474 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*) |
| Sun 19:30 | ILL@MIZZ | total | over **SPLIT** | +0 | 3-3 | 170.5 (-110) | 169.5 | 170.5 ($500) | 33% / 29% | 939 | follow_move->over (301-305 fit · 505-474 fwd*); rlm_quiet->over (88-108 fit · 215-209 fwd*); money_level->under (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); pin_move->over (202-195 fit · 345-327 fwd*) |
| Sun 13:00 | MAN@UNH | total | under **SPLIT** | -2.2 | 5-2 | 142.5 (-105) | 144.5 |  | 14% / 46% | 403 | money_delta->under (147-135 fit · 215-188 fwd*); follow_move->under (301-305 fit · 505-474 fwd*); rlm_ratio->under (122-104 fit · 178-156 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 13:00 | HOU@FSU | total | under **SPLIT** | -2.5 | 4-2 | 149.5 (-114) | 150.5 | 150.5 ($500) | 24% / 26% | 757 | follow_move->under (301-305 fit · 505-474 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); pin_value->over (181-161 fit · 318-270 fwd*) |
| Sun 18:00 | FAU@CSU | total | over **SPLIT** | -2.5 | 3-2 | 157.5 (-110) | 158 | 157 ($500) | 52% / 67% | 302 | follow_move->under (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*); pin_value->under (181-161 fit · 318-270 fwd*) |
| Sun 12:00 | ARMY@RUTG | total | under **SPLIT** | -4.3 | 3-2 | 149.5 (-110) | 149.5 |  | 14% / 23% | 252 | money_delta->under (147-135 fit · 215-188 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 16:00 | FDU@NEB | total | under **SPLIT** | -4.4 | 5-2 | 148.5 (-110) | 150.5 |  | 32% / 40% | 222 | follow_move->under (301-305 fit · 505-474 fwd*); rlm_ratio->under (122-104 fit · 178-156 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 14:00 | ALCN@MINN | total | under **SPLIT** | -6.5 | 4-2 | 149.5 (-105) | 152.5 |  | 19% / 21% | 212 | follow_move->under (301-305 fit · 505-474 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 16:00 | COOK@UNT | total | over **SPLIT** | -8.7 | 4-2 | 143.5 (-110) | 141.5 |  | 78% / 80% | 297 | money_delta->under (147-135 fit · 215-188 fwd*); follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*); consensus_gap->under (107-102 fit · 142-109 fwd*) |
| Sun 12:00 | ARMY@RUTG | spread | away | +0 | 4-0 | 22.5 (-110) | 25.5 |  | 60% / 66% | 252 | follow_move->away (250-266 fit · 402-390 fwd*); money_level->away (320-335 fit · 527-480 fwd*); sharp_gap->away (329-318 fit · 494-496 fwd*); money_moving->away (326-321 fit · 498-492 fwd*) |
| Sun 12:00 | NHC@BC | spread | home | +0 | 3-1 | -24.5 (-120) | -25.5 |  | 50% / 69% | 262 | follow_move->away (250-266 fit · 402-390 fwd*); money_level->home (320-335 fit · 527-480 fwd*); sharp_gap->home (329-318 fit · 494-496 fwd*); money_moving->home (326-321 fit · 498-492 fwd*) |
| Sun 12:00 | NHC@BC | moneyline | home | +0 | 4-1 | -20000 (-20000) | -10000 |  | 95% / 100% | 262 | follow_move->home (321-205 fit · 475-500 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*) |
| Sun 12:00 | SIE@COLG | total | under | +0 | 4-0 | 160.5 (-110) | 165.5 |  | 47% / 60% | 555 | follow_move->under (301-305 fit · 505-474 fwd*); money_level->under (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*) |
| Sun 12:00 | SIE@COLG | moneyline | away | +0 | 4-0 | -178 (-178) | -150 |  | 83% / 89% | 555 | follow_move->away (321-205 fit · 475-500 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*) |
| Sun 13:00 | NW@OKST | spread | home | +0 | 2-0 | -15.5 (-110) | -14.5 | -16 ($1,000) | 0% / 0% | 439 | follow_move->home (250-266 fit · 402-390 fwd*); pin_value->home (163-150 fit · 272-247 fwd*) |
| Sun 13:00 | NW@OKST | moneyline | home | +0 | 4-1 | -2000 (-2000) | -1450 | -1653 ($1,000) | 97% / 99% | 439 | follow_move->home (321-205 fit · 475-500 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); pin_value->away (18-55 fit · 26-60 fwd*) |
| Sun 13:00 | HOU@FSU | spread | away | +0 | 4-1 | -12.5 (-110) | -11.5 | -12.5 ($1,000) | 69% / 75% | 732 | money_delta->home (125-128 fit · 150-163 fwd*); follow_move->away (250-266 fit · 402-390 fwd*); money_level->away (320-335 fit · 527-480 fwd*); sharp_gap->away (329-318 fit · 494-496 fwd*); money_moving->away (326-321 fit · 498-492 fwd*) |
| Sun 13:00 | HOU@FSU | moneyline | away | +0 | 4-0 | -900 (-900) | -720 | -926 ($1,000) | 96% / 98% | 757 | follow_move->away (321-205 fit · 475-500 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*) |
| Sun 13:00 | DEL@BRY | spread | away | +0 | 1-0 | -2.5 (-110) | -1.5 |  | 0% / 0% | 590 | follow_move->away (250-266 fit · 402-390 fwd*) |
| Sun 13:00 | DEL@BRY | moneyline | away | +0 | 4-0 | -138 (-138) | -125 |  | 74% / 95% | 590 | follow_move->away (321-205 fit · 475-500 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*) |
| Sun 13:00 | BU@MASSL | moneyline | home | +0 | 5-1 | -110 (-110) | 105 |  | 42% / 67% | 348 | follow_move->home (321-205 fit · 475-500 fwd*); rlm_ratio->home (39-80 fit · 87-218 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*) |
| Sun 14:00 | SHU@DART | spread | away | +0 | 1-0 | 3.5 (-102) | 3.5 | 3.5 ($1,000) | 0% / 0% | 272 | pin_move->away (195-216 fit · 325-312 fwd*) |
| Sun 14:00 | IDST@NDSU | spread | away | +0 | 1-0 | 7.5 (-102) | 8.5 | 7.5 ($1,000) | 0% / 0% | 252 | follow_move->away (250-266 fit · 402-390 fwd*) |
| Sun 14:00 | IDST@NDSU | moneyline | home | +0 | 4-0 | -350 (-350) | -332 | -338 ($1,000) | 96% / 97% | 252 | follow_move->home (321-205 fit · 475-500 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*) |
| Sun 14:00 | NIAG@DUQ | spread | away | +0 | 1-1 | 16.5 (-102) | 17.5 | 17 ($1,000) | 0% / 0% | 196 | follow_move->away (250-266 fit · 402-390 fwd*); pin_value->home (163-150 fit · 272-247 fwd*) |
| Sun 14:00 | NIAG@DUQ | total | over | +0 | 3-0 | 141.5 (-115) | 141.5 | 141.5 ($500) | 87% / 89% | 196 | money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*) |
| Sun 14:00 | NIAG@DUQ | moneyline | home | +0 | 3-1 | -2800 (-2800) | -2800 |  | 98% / 99% | 196 | money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*) |
| Sun 14:00 | WEBB@UGA | spread | away | +0 | 1-0 | 30.5 (-110) | 31.5 |  | 0% / 0% | 206 | follow_move->away (250-266 fit · 402-390 fwd*) |
| Sun 14:00 | WEBB@UGA | total | under | +0 | 2-1 | 151.5 (-110) | 152.5 |  | 10% / 10% | 206 | follow_move->under (301-305 fit · 505-474 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*) |
| Sun 14:00 | CCSU@FOR | total | over | +0 | 3-0 | 135.5 (-110) | 135.5 |  | 90% / 93% | 222 | money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*) |
| Sun 14:00 | CCSU@FOR | moneyline | home | +0 | 1-0 | -2500 (-2500) | -2500 |  | 98% / 98% | 222 | money_level->home (423-160 fit · 731-322 fwd*) |
| Sun 14:00 | LEH@FIU | spread | away | +0 | 1-0 | 10.5 (-115) | 11.5 |  | 0% / 0% | 237 | follow_move->away (250-266 fit · 402-390 fwd*) |
| Sun 14:00 | LEH@FIU | total | over | +0 | 3-0 | 156.5 (-115) | 156.5 |  | 68% / 79% | 237 | money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*) |
| Sun 14:00 | UVM@RMU | total | over | +0 | 4-0 | 133.5 (-110) | 132.5 |  | 81% / 88% | 302 | follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->over (328-345 fit · 546-540 fwd*); money_moving->over (323-353 fit · 543-549 fwd*) |
| Sun 15:00 | UVA@CONN | spread | home | +0 | 1-0 | -3.5 (-110) | -2.5 |  | 0% / 0% | 1040 | follow_move->home (250-266 fit · 402-390 fwd*) |
| Sun 15:00 | JKST@SLU | spread | home | +0 | 3-1 | -29.5 (-118) | -30.5 |  | 45% / 57% | 217 | follow_move->away (250-266 fit · 402-390 fwd*); money_level->home (320-335 fit · 527-480 fwd*); sharp_gap->home (329-318 fit · 494-496 fwd*); money_moving->home (326-321 fit · 498-492 fwd*) |
| Sun 15:00 | SOU@CAL | spread | away | +0 | 1-0 | 23.5 (-110) | 24.5 |  | 0% / 0% | 227 | follow_move->away (250-266 fit · 402-390 fwd*) |
| Sun 16:00 | MRST@TENN | spread | away | +0 | 1-1 | 29.5 (-110) | 29.5 | 29 ($1,000) | 0% / 0% | 222 | pin_value->away (163-150 fit · 272-247 fwd*); pin_move->home (195-216 fit · 325-312 fwd*) |
| Sun 16:00 | NKU@HARV | spread | home | +0 | 1-0 | -6.5 (-110) | -5.5 | -6.5 ($1,000) | 0% / 0% | 201 | follow_move->home (250-266 fit · 402-390 fwd*) |
| Sun 16:00 | NKU@HARV | moneyline | away | +0 | 4-1 | 225 (+225) | 225 | 227 ($1,000) | 6% / 41% | 201 | money_delta->away (50-169 fit · 114-249 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*); pin_rlm->away (39-77 fit · 66-174 fwd*) |
| Sun 16:00 | FDU@NEB | spread | away | +0 | 3-0 | 33.5 (-110) | 33.5 |  | 55% / 64% | 222 | money_level->away (320-335 fit · 527-480 fwd*); sharp_gap->away (329-318 fit · 494-496 fwd*); money_moving->away (326-321 fit · 498-492 fwd*) |
| Sun 16:00 | COOK@UNT | spread | away | +0 | 1-0 | 10.5 (-105) | 11.5 |  | 0% / 0% | 297 | follow_move->away (250-266 fit · 402-390 fwd*) |
| Sun 16:00 | COOK@UNT | moneyline | away | +0 | 5-0 | 470 (+470) | 525 |  | 1% / 65% | 297 | follow_move->away (321-205 fit · 475-500 fwd*); rlm_ratio->away (39-80 fit · 87-218 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*) |
| Sun 16:30 | PRST@ORE | moneyline | home | +0 | 3-0 | -1250 (-1250) | -1250 | -1385 ($1,000) | 98% / 100% | 302 | money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*) |
| Sun 18:00 | FAU@CSU | spread | home | +0 | 1-1 | -5.5 (-105) | -5 | -5 ($1,000) | 0% / 0% | 302 | follow_move->home (250-266 fit · 402-390 fwd*); pin_value->away (163-150 fit · 272-247 fwd*) |
| Sun 18:00 | UND@MTST | spread | home | +0 | 2-0 | -10.5 (-120) | -9.5 | -11 ($1,000) | 0% / 0% | 222 | follow_move->home (250-266 fit · 402-390 fwd*); pin_value->home (163-150 fit · 272-247 fwd*) |
| Sun 18:00 | UND@MTST | total | under | +0 | 2-0 | 149.5 (-105) | 150.5 | 149.5 ($500) | 0% / 0% | 222 | follow_move->under (301-305 fit · 505-474 fwd*); pin_move->under (202-195 fit · 345-327 fwd*) |
| Sun 19:00 | USD@ASU | spread | home | +0 | 2-0 | -13.5 (-110) | -11.5 | -13.5 ($1,000) | 0% / 0% | 252 | follow_move->home (250-266 fit · 402-390 fwd*); pin_move->home (195-216 fit · 325-312 fwd*) |
| Sun 19:00 | USD@ASU | moneyline | away | +0 | 6-1 | 720 (+720) | 570 | 690 ($1,000) | 4% / 64% | 252 | money_delta->away (50-169 fit · 114-249 fwd*); follow_move->home (321-205 fit · 475-500 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*); pin_rlm->away (39-77 fit · 66-174 fwd*) |
| Sun 19:00 | KENT@NEOM | moneyline | away | +0 | 1-0 | -450 (-450) | -450 |  | 99% / 99% | 186 | money_level->away (423-160 fit · 731-322 fwd*) |
| Sun 19:30 | ILL@MIZZ | spread | home | +0 | 1-1 | 20.5 (-110) | 21.5 | 20.5 ($1,000) | 0% / 0% | 939 | follow_move->home (250-266 fit · 402-390 fwd*); pin_move->away (195-216 fit · 325-312 fwd*) |
| Sun 19:30 | ILL@MIZZ | moneyline | home | +0 | 5-1 | 1600 (+1600) | 2000 |  | 2% / 6% | 939 | follow_move->home (321-205 fit · 475-500 fwd*); rlm_ratio->home (39-80 fit · 87-218 fwd*); rlm_quiet->home (54-110 fit · 135-334 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*) |
| Sun 20:30 | NEV@L-IL | total | under | +0 | 4-1 | 141.5 (-105) | 142.5 |  | 12% / 14% | 292 | follow_move->under (301-305 fit · 505-474 fwd*); rlm_quiet->under (88-108 fit · 215-209 fwd*); money_level->over (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*) |
| Sun 20:30 | NEV@L-IL | moneyline | away | +0 | 5-0 | -345 (-345) | -309 |  | 93% / 99% | 292 | follow_move->away (321-205 fit · 475-500 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*) |
| Sun 21:00 | HOW@UTEP | moneyline | home | +0 | 5-0 | -345 (-345) | -325 |  | 98% / 100% | 191 | follow_move->home (321-205 fit · 475-500 fwd*); money_level->home (423-160 fit · 731-322 fwd*); sharp_gap->home (206-331 fit · 413-557 fwd*); money_moving->home (214-321 fit · 417-549 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 22:00 | UCI@HAW | total | over | +0 | 2-0 | 141.5 (-110) | 140.5 |  | 88% / 88% | 378 | follow_move->over (301-305 fit · 505-474 fwd*); money_level->over (358-329 fit · 559-580 fwd*) |
| Sun 22:00 | UCI@HAW | moneyline | away | +0 | 4-0 | -113 (-113) | -108 |  | 55% / 89% | 378 | follow_move->away (321-205 fit · 475-500 fwd*); money_level->away (423-160 fit · 731-322 fwd*); sharp_gap->away (206-331 fit · 413-557 fwd*); money_moving->away (214-321 fit · 417-549 fwd*) |
| Sun 14:00 | CCSU@FOR | spread | away | -1.6 | 1-1 | 16.5 (-102) | 17.5 |  | 0% / 0% | 222 | follow_move->away (250-266 fit · 402-390 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 17:00 | UTU@CSF | total | under | -2.5 | 4-1 | 166.5 (-110) | 168.5 | 167 ($500) | 56% / 65% | 282 | follow_move->under (301-305 fit · 505-474 fwd*); money_level->under (358-329 fit · 559-580 fwd*); sharp_gap->under (328-345 fit · 546-540 fwd*); money_moving->under (323-353 fit · 543-549 fwd*); pin_value->over (181-161 fit · 318-270 fwd*) |

