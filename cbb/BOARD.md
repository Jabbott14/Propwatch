# CBB board

Generated 2026-12-20 05:42 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | NKU@HARV | moneyline | away | Pinnacle | 224 -> 226 | — | 225 | 6% | 2.33 | 141-167 fit · 223-296 fwd |
| FanDuel moved vs public | COOK@UNT | moneyline | away | FanDuel | 525 -> 480 |  | 480 | 1% | 83.0 | 203-228 fit · 318-422 fwd |
| FanDuel moved vs public | ILL@MIZZ | moneyline | home | FanDuel | 2000 -> 1600 |  | 1600 | 2% | 4.0 | 203-228 fit · 318-422 fwd |
| FanDuel moved vs public | LEH@FIU | moneyline | away | FanDuel | 525 -> 420 |  | 420 | 4% | 15.25 | 203-228 fit · 318-422 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 14:00 | SHU@DART | moneyline | away **SPLIT** | +4.8 | 4-3 | 150 (+150) | 157 | 137 ($1,000) | 11% / 3% | 85 | follow_move->away (321-205 fit · 475-498 fwd*); rlm_quiet->away (54-110 fit · 135-333 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*); pin_value->away (18-55 fit · 26-60 fwd*); pin_move->away (104-106 fit · 217-228 fwd*) |
| Sun 14:00 | SHU@DART | total | under | +8.8 | 2-1 | 155.5 (-110) | 153.5 | 154.5 ($500) | 0% / 0% | 85 | follow_move->over (301-305 fit · 504-473 fwd*); consensus_gap->under (107-102 fit · 142-109 fwd*); pin_value->under (181-161 fit · 317-270 fwd*) |
| Sun 16:00 | MRST@TENN | total | over | +8.8 | 2-1 | 130.5 (-110) | 131.5 | 131 ($500) | 0% / 0% | 95 | follow_move->under (301-305 fit · 504-473 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*); pin_value->over (181-161 fit · 317-270 fwd*) |
| Sun 18:00 | UND@MTST | total | over | +8.8 | 2-0 | 150.5 (-110) | 150.5 | 151 ($500) | 0% / 0% | 90 | consensus_gap->over (107-102 fit · 142-109 fwd*); pin_value->over (181-161 fit · 317-270 fwd*) |
| Sun 13:00 | DEL@BRY | total | over | +6.5 | 1-0 | 135.5 (-115) | 135.5 |  | 0% / 0% | 171 | consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 22:00 | UCI@HAW | total | over | +6.5 | 2-0 | 141.5 (-110) | 140.5 |  | 0% / 0% | 111 | follow_move->over (301-305 fit · 504-473 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 14:00 | IDST@NDSU | moneyline | home | +4.8 | 5-0 | -350 (-350) | -332 | -343 ($1,000) | 96% / 97% | 100 | follow_move->home (321-205 fit · 475-498 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*); pin_move->home (104-106 fit · 217-228 fwd*) |
| Sun 17:00 | UTU@CSF | moneyline | home | +4.8 | 2-1 | -450 (-450) | -320 | -423 ($1,000) | 0% / 0% | 131 | follow_move->home (321-205 fit · 475-498 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*); pin_move->home (104-106 fit · 217-228 fwd*) |
| Sun 18:00 | UND@MTST | moneyline | away | +4.8 | 3-0 | 480 (+480) | 520 | 475 ($1,000) | 0% / 0% | 90 | follow_move->away (321-205 fit · 475-498 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*); pin_move->away (104-106 fit · 217-228 fwd*) |
| Sun 16:30 | PRST@ORE | total | over | +2.3 | 2-0 | 155.5 (-110) | 154.5 | 156 ($500) | 0% / 0% | 95 | follow_move->over (301-305 fit · 504-473 fwd*); pin_value->over (181-161 fit · 317-270 fwd*) |
| Sun 18:00 | FAU@CSU | total | under | +2.3 | 2-0 | 157.5 (-110) | 158 | 157 ($500) | 0% / 0% | 116 | follow_move->under (301-305 fit · 504-473 fwd*); pin_value->under (181-161 fit · 317-270 fwd*) |
| Sun 19:00 | USD@ASU | total | over | +2.3 | 1-0 | 140.5 (-110) | 140.5 | 141 ($500) | 0% / 0% | 116 | pin_value->over (181-161 fit · 317-270 fwd*) |
| Sun 12:00 | ARMY@RUTG | total | under | +2.2 | 3-1 | 149.5 (-110) | 149.5 |  | 15% / 27% | 85 | money_delta->under (147-135 fit · 215-188 fwd*); money_level->over (358-329 fit · 558-579 fwd*); sharp_gap->under (328-345 fit · 545-539 fwd*); money_moving->under (323-353 fit · 542-548 fwd*) |
| Sun 14:00 | NIAG@DUQ | spread | home | +1.6 | 2-1 | -16.5 (-120) | -17.5 | -17 ($1,000) | 0% / 0% | 85 | follow_move->away (250-266 fit · 402-389 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*); pin_value->home (163-150 fit · 272-246 fwd*) |
| Sun 16:30 | PRST@ORE | spread | home | +1.6 | 2-0 | -13.5 (-120) | -13.5 | -14.5 ($1,000) | 0% / 0% | 95 | consensus_gap->home (86-75 fit · 100-83 fwd*); pin_value->home (163-150 fit · 272-246 fwd*) |
| Sun 20:30 | NEV@L-IL | spread | home | +1.6 | 1-0 | 8.5 (-120) | 8.5 |  | 0% / 0% | 106 | consensus_gap->home (86-75 fit · 100-83 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 12:00 | ARMY@RUTG | moneyline | home **SPLIT** | +0 | 3-2 | -8000 (-8000) | -20000 |  | 96% / 100% | 85 | follow_move->away (321-205 fit · 475-498 fwd*); rlm_quiet->away (54-110 fit · 135-333 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 12:00 | NHC@BC | total | over **SPLIT** | +0 | 2-2 | 126.5 (-115) | 125.5 |  | 91% / 75% | 111 | follow_move->over (301-305 fit · 504-473 fwd*); money_level->over (358-329 fit · 558-579 fwd*); sharp_gap->under (328-345 fit · 545-539 fwd*); money_moving->under (323-353 fit · 542-548 fwd*) |
| Sun 13:00 | HOU@FSU | moneyline | away **SPLIT** | +0 | 2-2 | -950 (-950) | -720 | -926 ($1,000) | 97% / 91% | 272 | follow_move->away (321-205 fit · 475-498 fwd*); money_level->away (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 14:00 | CCSU@FOR | moneyline | home **SPLIT** | +0 | 3-2 | -2300 (-2300) | -2500 |  | 96% / 98% | 95 | follow_move->away (321-205 fit · 475-498 fwd*); rlm_quiet->away (54-110 fit · 135-333 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 15:00 | UVA@CONN | moneyline | away **SPLIT** | +0 | 3-2 | 125 (+125) | 106 |  | 21% / 35% | 368 | money_delta->away (50-169 fit · 113-248 fwd*); follow_move->home (321-205 fit · 475-498 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->away (206-331 fit · 412-556 fwd*); money_moving->away (214-321 fit · 416-548 fwd*) |
| Sun 15:00 | SOU@CAL | moneyline | home **SPLIT** | +0 | 3-2 | -8000 (-8000) | -10000 |  | 98% / 100% | 100 | follow_move->away (321-205 fit · 475-498 fwd*); rlm_quiet->away (54-110 fit · 135-333 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 12:00 | ARMY@RUTG | spread | away | +0 | 1-0 | 23.5 (-110) | 25.5 |  | 0% / 0% | 85 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 12:00 | NHC@BC | spread | away | +0 | 1-0 | 24.5 (-102) | 25.5 |  | 0% / 0% | 111 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 12:00 | NHC@BC | moneyline | home | +0 | 4-0 | -20000 (-20000) | -10000 |  | 97% / 100% | 111 | follow_move->home (321-205 fit · 475-498 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 12:00 | SIE@COLG | spread | home | +0 | 1-0 | 3.5 (-120) | 4.5 |  | 0% / 0% | 181 | follow_move->home (250-266 fit · 402-389 fwd*) |
| Sun 12:00 | SIE@COLG | total | under | +0 | 4-0 | 160.5 (-110) | 165.5 |  | 59% / 81% | 206 | follow_move->under (301-305 fit · 504-473 fwd*); money_level->under (358-329 fit · 558-579 fwd*); sharp_gap->under (328-345 fit · 545-539 fwd*); money_moving->under (323-353 fit · 542-548 fwd*) |
| Sun 12:00 | SIE@COLG | moneyline | away | +0 | 4-0 | -150 (-150) | -150 |  | 77% / 78% | 206 | follow_move->away (321-205 fit · 475-498 fwd*); money_level->away (423-160 fit · 730-321 fwd*); sharp_gap->away (206-331 fit · 412-556 fwd*); money_moving->away (214-321 fit · 416-548 fwd*) |
| Sun 13:00 | NW@OKST | spread | home | +0 | 2-0 | -15.5 (-110) | -14.5 | -16 ($1,000) | 0% / 0% | 171 | follow_move->home (250-266 fit · 402-389 fwd*); pin_value->home (163-150 fit · 272-246 fwd*) |
| Sun 13:00 | NW@OKST | moneyline | home | +0 | 4-1 | -1800 (-1800) | -1450 | -1759 ($1,000) | 97% / 100% | 171 | follow_move->home (321-205 fit · 475-498 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*) |
| Sun 13:00 | HOU@FSU | spread | away | +0 | 1-0 | -12.5 (-110) | -11.5 | -12.5 ($1,000) | 0% / 0% | 257 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 13:00 | HOU@FSU | total | under | +0 | 2-1 | 150.5 (-110) | 150.5 | 150.5 ($500) | 35% / 46% | 272 | money_level->over (358-329 fit · 558-579 fwd*); sharp_gap->under (328-345 fit · 545-539 fwd*); money_moving->under (323-353 fit · 542-548 fwd*) |
| Sun 13:00 | DEL@BRY | moneyline | away | +0 | 1-1 | -134 (-134) | -125 |  | 0% / 0% | 171 | follow_move->away (321-205 fit · 475-498 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 13:00 | MAN@UNH | moneyline | home | +0 | 4-0 | -137 (-137) | -120 |  | 82% / 99% | 151 | follow_move->home (321-205 fit · 475-498 fwd*); money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 13:00 | BU@MASSL | moneyline | home | +0 | 1-1 | -108 (-108) | 105 |  | 0% / 0% | 136 | follow_move->home (321-205 fit · 475-498 fwd*); consensus_gap->away (141-279 fit · 288-234 fwd*) |
| Sun 14:00 | SHU@DART | spread | away | +0 | 1-0 | 3.5 (-102) | 3.5 | 3.5 ($1,000) | 0% / 0% | 85 | pin_move->away (195-216 fit · 325-311 fwd*) |
| Sun 14:00 | IDST@NDSU | spread | away | +0 | 1-0 | 7.5 (-102) | 8.5 | 7.5 ($1,000) | 0% / 0% | 95 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 14:00 | NIAG@DUQ | total | over | +0 | 3-0 | 141.5 (-115) | 141.5 | 141.5 ($500) | 83% / 86% | 85 | money_level->over (358-329 fit · 558-579 fwd*); sharp_gap->over (328-345 fit · 545-539 fwd*); money_moving->over (323-353 fit · 542-548 fwd*) |
| Sun 14:00 | NIAG@DUQ | moneyline | home | +0 | 3-0 | -2800 (-2800) | -2800 |  | 97% / 100% | 85 | money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 14:00 | WEBB@UGA | spread | away | +0 | 1-0 | 30.5 (-110) | 31.5 |  | 0% / 0% | 80 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 14:00 | WEBB@UGA | total | under | +0 | 1-0 | 151.5 (-110) | 152.5 |  | 0% / 0% | 80 | follow_move->under (301-305 fit · 504-473 fwd*) |
| Sun 14:00 | ALCN@MINN | spread | away | +0 | 1-0 | 35.5 (-104) | 37.5 |  | 0% / 0% | 90 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 14:00 | ALCN@MINN | total | under | +0 | 1-0 | 149.5 (-105) | 152.5 |  | 0% / 0% | 90 | follow_move->under (301-305 fit · 504-473 fwd*) |
| Sun 14:00 | CCSU@FOR | spread | away | +0 | 1-0 | 16.5 (-110) | 17.5 |  | 0% / 0% | 90 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 14:00 | CCSU@FOR | total | over | +0 | 3-0 | 135.5 (-110) | 135.5 |  | 93% / 95% | 95 | money_level->over (358-329 fit · 558-579 fwd*); sharp_gap->over (328-345 fit · 545-539 fwd*); money_moving->over (323-353 fit · 542-548 fwd*) |
| Sun 14:00 | LEH@FIU | spread | away | +0 | 1-0 | 10.5 (-115) | 11.5 |  | 0% / 0% | 126 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 14:00 | LEH@FIU | moneyline | away | +0 | 4-1 | 420 (+420) | 525 |  | 4% / 61% | 131 | follow_move->away (321-205 fit · 475-498 fwd*); rlm_ratio->away (39-80 fit · 87-217 fwd*); money_level->away (423-160 fit · 730-321 fwd*); sharp_gap->away (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 14:00 | UVM@RMU | total | over | +0 | 1-0 | 133.5 (-110) | 132.5 |  | 0% / 0% | 90 | follow_move->over (301-305 fit · 504-473 fwd*) |
| Sun 14:00 | UVM@RMU | moneyline | away | +0 | 1-1 | -128 (-128) | -125 |  | 0% / 0% | 90 | follow_move->away (321-205 fit · 475-498 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 15:00 | JKST@SLU | total | under | +0 | 1-0 | 159.5 (-105) | 160.5 |  | 0% / 0% | 75 | follow_move->under (301-305 fit · 504-473 fwd*) |
| Sun 15:00 | SOU@CAL | spread | away | +0 | 1-0 | 23.5 (-110) | 24.5 |  | 0% / 0% | 100 | follow_move->away (250-266 fit · 402-389 fwd*) |
| Sun 15:00 | SOU@CAL | total | under | +0 | 1-0 | 155.5 (-110) | 157.5 |  | 0% / 0% | 100 | follow_move->under (301-305 fit · 504-473 fwd*) |
| Sun 16:00 | MRST@TENN | spread | home | +0 | 1-0 | -29.5 (-118) | -29.5 | -29.5 ($1,000) | 0% / 0% | 95 | pin_move->home (195-216 fit · 325-311 fwd*) |
| Sun 16:00 | NKU@HARV | spread | home | +0 | 1-0 | -6.5 (-110) | -5.5 | -6.5 ($1,000) | 0% / 0% | 80 | follow_move->home (250-266 fit · 402-389 fwd*) |
| Sun 16:00 | NKU@HARV | total | under | +0 | 1-0 | 138.5 (-110) | 140.5 | 138.5 ($500) | 0% / 0% | 80 | follow_move->under (301-305 fit · 504-473 fwd*) |
| Sun 16:00 | NKU@HARV | moneyline | away | +0 | 3-1 | 225 (+225) | 225 | 226 ($1,000) | 6% / 14% | 80 | money_level->home (423-160 fit · 730-321 fwd*); sharp_gap->away (206-331 fit · 412-556 fwd*); money_moving->away (214-321 fit · 416-548 fwd*); pin_rlm->away (39-77 fit · 66-173 fwd*) |
| Sun 16:00 | COOK@UNT | moneyline | away | +0 | 5-0 | 480 (+480) | 525 |  | 1% / 83% | 131 | follow_move->away (321-205 fit · 475-498 fwd*); rlm_ratio->away (39-80 fit · 87-217 fwd*); money_level->away (423-160 fit · 730-321 fwd*); sharp_gap->away (206-331 fit · 412-556 fwd*); money_moving->away (214-321 fit · 416-548 fwd*) |
| Sun 16:30 | PRST@ORE | moneyline | home | +0 | 1-0 | -1250 (-1250) | -1250 | -1385 ($1,000) | 100% / 100% | 111 | money_level->home (423-160 fit · 730-321 fwd*) |
| Sun 17:00 | UTU@CSF | spread | home | +0 | 3-0 | -8.5 (-120) | -7.5 | -9 ($1,000) | 0% / 0% | 131 | follow_move->home (250-266 fit · 402-389 fwd*); pin_value->home (163-150 fit · 272-246 fwd*); pin_move->home (195-216 fit · 325-311 fwd*) |
| Sun 18:00 | FAU@CSU | spread | home | +0 | 1-1 | -5.5 (-105) | -5 | -5 ($1,000) | 0% / 0% | 116 | follow_move->home (250-266 fit · 402-389 fwd*); pin_value->away (163-150 fit · 272-246 fwd*) |
| Sun 18:00 | FAU@CSU | moneyline | home | +0 | 2-0 | -220 (-220) | -214 | -219 ($1,000) | 0% / 0% | 116 | follow_move->home (321-205 fit · 475-498 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 18:00 | UND@MTST | spread | home | +0 | 2-0 | -10.5 (-120) | -9.5 | -11 ($1,000) | 0% / 0% | 90 | follow_move->home (250-266 fit · 402-389 fwd*); pin_value->home (163-150 fit · 272-246 fwd*) |
| Sun 19:00 | USD@ASU | spread | home | +0 | 2-0 | -13.5 (-110) | -11.5 | -13.5 ($1,000) | 0% / 0% | 131 | follow_move->home (250-266 fit · 402-389 fwd*); pin_move->home (195-216 fit · 325-311 fwd*) |
| Sun 19:00 | USD@ASU | moneyline | home | +0 | 1-0 | -1100 (-1100) | -780 | -1036 ($1,000) | 0% / 0% | 131 | follow_move->home (321-205 fit · 475-498 fwd*) |
| Sun 19:00 | KENT@NEOM | total | under | +0 | 1-0 | 144.5 (-105) | 145.5 |  | 0% / 0% | 85 | follow_move->under (301-305 fit · 504-473 fwd*) |
| Sun 19:00 | KENT@NEOM | moneyline | away | +0 | 1-0 | -450 (-450) | -450 |  | 0% / 0% | 85 | consensus_gap->away (141-279 fit · 288-234 fwd*) |
| Sun 19:30 | ILL@MIZZ | spread | home | +0 | 1-1 | 20.5 (-110) | 21.5 | 20.5 ($1,000) | 0% / 0% | 368 | follow_move->home (250-266 fit · 402-389 fwd*); pin_move->away (195-216 fit · 325-311 fwd*) |
| Sun 19:30 | ILL@MIZZ | moneyline | home | +0 | 5-1 | 1600 (+1600) | 2000 |  | 2% / 8% | 378 | follow_move->home (321-205 fit · 475-498 fwd*); rlm_ratio->home (39-80 fit · 87-217 fwd*); rlm_quiet->home (54-110 fit · 135-333 fwd*); money_level->away (423-160 fit · 730-321 fwd*); sharp_gap->home (206-331 fit · 412-556 fwd*); money_moving->home (214-321 fit · 416-548 fwd*) |
| Sun 20:30 | NEV@L-IL | total | under | +0 | 1-0 | 141.5 (-105) | 142.5 |  | 0% / 0% | 106 | follow_move->under (301-305 fit · 504-473 fwd*) |
| Sun 20:30 | NEV@L-IL | moneyline | away | +0 | 1-0 | -345 (-345) | -309 |  | 0% / 0% | 106 | follow_move->away (321-205 fit · 475-498 fwd*) |
| Sun 21:00 | HOW@UTEP | moneyline | home | +0 | 2-0 | -345 (-345) | -325 |  | 0% / 0% | 70 | follow_move->home (321-205 fit · 475-498 fwd*); consensus_gap->home (141-279 fit · 288-234 fwd*) |
| Sun 22:00 | UCI@HAW | moneyline | away | +0 | 1-0 | -113 (-113) | -108 |  | 0% / 0% | 111 | follow_move->away (321-205 fit · 475-498 fwd*) |
| Sun 13:00 | DEL@BRY | spread | away | -1.6 | 1-1 | -2.5 (-110) | -1.5 |  | 0% / 0% | 171 | follow_move->away (250-266 fit · 402-389 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 13:00 | MAN@UNH | spread | home | -1.6 | 1-1 | -2.5 (-110) | -1.5 |  | 0% / 0% | 136 | follow_move->home (250-266 fit · 402-389 fwd*); consensus_gap->away (86-75 fit · 100-83 fwd*) |
| Sun 14:00 | UVM@RMU | spread | away | -1.6 | 1-1 | -2.5 (-102) | -1.5 |  | 0% / 0% | 90 | follow_move->away (250-266 fit · 402-389 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 15:00 | JKST@SLU | spread | away | -1.6 | 1-1 | 29.5 (-102) | 30.5 |  | 0% / 0% | 75 | follow_move->away (250-266 fit · 402-389 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 16:00 | COOK@UNT | spread | away | -1.6 | 1-1 | 10.5 (-102) | 11.5 |  | 0% / 0% | 131 | follow_move->away (250-266 fit · 402-389 fwd*); consensus_gap->home (86-75 fit · 100-83 fwd*) |
| Sun 13:00 | NW@OKST | total | over | -2.3 | 4-1 | 148.5 (-110) | 147.5 | 148 ($500) | 67% / 68% | 156 | follow_move->over (301-305 fit · 504-473 fwd*); money_level->over (358-329 fit · 558-579 fwd*); sharp_gap->over (328-345 fit · 545-539 fwd*); money_moving->over (323-353 fit · 542-548 fwd*); pin_value->under (181-161 fit · 317-270 fwd*) |
| Sun 14:00 | IDST@NDSU | total | over | -2.3 | 1-1 | 153.5 (-110) | 152.5 | 153 ($500) | 0% / 0% | 95 | follow_move->over (301-305 fit · 504-473 fwd*); pin_value->under (181-161 fit · 317-270 fwd*) |
| Sun 17:00 | UTU@CSF | total | under | -2.3 | 1-1 | 166.5 (-110) | 168.5 | 167 ($500) | 0% / 0% | 131 | follow_move->under (301-305 fit · 504-473 fwd*); pin_value->over (181-161 fit · 317-270 fwd*) |
| Sun 19:30 | ILL@MIZZ | total | over | -2.3 | 2-1 | 170.5 (-110) | 169.5 | 169.5 ($500) | 0% / 0% | 368 | follow_move->over (301-305 fit · 504-473 fwd*); pin_value->under (181-161 fit · 317-270 fwd*); pin_move->over (202-195 fit · 344-327 fwd*) |
| Sun 13:00 | MAN@UNH | total | under | -6.5 | 1-1 | 142.5 (-105) | 144.5 |  | 0% / 0% | 136 | follow_move->under (301-305 fit · 504-473 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 13:00 | BU@MASSL | total | over | -6.5 | 1-1 | 140.5 (-115) | 138.5 |  | 0% / 0% | 136 | follow_move->over (301-305 fit · 504-473 fwd*); consensus_gap->under (107-102 fit · 142-109 fwd*) |
| Sun 15:00 | UVA@CONN | total | under | -6.5 | 1-1 | 143.5 (-110) | 145.5 |  | 0% / 0% | 353 | follow_move->under (301-305 fit · 504-473 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 16:00 | FDU@NEB | total | under | -6.5 | 1-1 | 148.5 (-110) | 150.5 |  | 0% / 0% | 100 | follow_move->under (301-305 fit · 504-473 fwd*); consensus_gap->over (107-102 fit · 142-109 fwd*) |
| Sun 16:00 | COOK@UNT | total | over | -6.5 | 1-1 | 143.5 (-110) | 141.5 |  | 0% / 0% | 131 | follow_move->over (301-305 fit · 504-473 fwd*); consensus_gap->under (107-102 fit · 142-109 fwd*) |

