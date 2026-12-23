# CBB board

Generated 2026-12-23 10:58 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | MARQ@BUT | moneyline | home | Pinnacle | 299 -> 296 | — | 280 | 4% | 2.5 | 141-167 fit · 251-333 fwd |
| FanDuel moved vs public | GTWN@CONN | total | under | FanDuel | 151.5 -> 148.5 | — | 148.5 | 23% | 1.65 | 203-228 fit · 351-483 fwd |
| FanDuel moved vs public | IDHO@ASU | total | under | FanDuel | 149.5 -> 145.5 | — | 145.5 | 11% | 1.27 | 203-228 fit · 351-483 fwd |
| FanDuel moved vs public | OHIO@RMU | moneyline | home | FanDuel | 240 -> 205 | — | 205 | 7% | 1.29 | 203-228 fit · 351-483 fwd |
| FanDuel moved vs public | SCU@ORST | moneyline | away | FanDuel | 116 -> 114 |  | 114 | 9% | 4.44 | 203-228 fit · 351-483 fwd |
| FanDuel moved vs public | SELA@DAY | total | under | FanDuel | 142.5 -> 141.5 |  | 141.5 | 23% | 1.39 | 203-228 fit · 351-483 fwd |
| FanDuel moved vs public | SJU@HALL | total | under | FanDuel | 143.5 -> 142.5 |  | 142.5 | 23% | 1.43 | 203-228 fit · 351-483 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 14:00 | OHIO@RMU | total | over **SPLIT** | +3.3 | 2-2 | 147.5 (-114) | 147.5 | 148 ($500) | 76% / 75% | 590 | money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*); pin_value->over (181-161 fit · 363-303 fwd*) |
| Wed 18:00 | SCU@ORST | total | under | +7.4 | 4-1 | 168.5 (-105) | 168.5 |  | 42% / 43% | 883 | money_delta->under (147-135 fit · 244-217 fwd*); money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*); consensus_gap->under (107-102 fit · 161-125 fwd*) |
| Wed 15:00 | GTWN@CONN | total | under | +2.4 | 6-1 | 148.5 (-110) | 151.5 | 148.5 ($500) | 23% / 38% | 1014 | money_delta->under (147-135 fit · 244-217 fwd*); follow_move->under (301-305 fit · 569-542 fwd*); rlm_ratio->under (122-104 fit · 195-175 fwd*); rlm_quiet->under (88-108 fit · 238-231 fwd*); money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*) |
| Wed 15:30 | BSU@UNM | total | under | +1.4 | 5-1 | 163.5 (-110) | 164.5 |  | 35% / 37% | 974 | money_delta->under (147-135 fit · 244-217 fwd*); follow_move->under (301-305 fit · 569-542 fwd*); rlm_quiet->under (88-108 fit · 238-231 fwd*); money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*) |
| Wed 20:00 | SJU@HALL | total | under | +1 | 5-1 | 142.5 (-110) | 143.5 |  | 23% / 33% | 1393 | follow_move->under (301-305 fit · 569-542 fwd*); rlm_ratio->under (122-104 fit · 195-175 fwd*); rlm_quiet->under (88-108 fit · 238-231 fwd*); money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 14:00 | OHIO@RMU | moneyline | home **SPLIT** | +0 | 5-2 | 205 (+205) | 240 | 212 ($1,000) | 7% / 9% | 590 | follow_move->home (321-205 fit · 543-551 fwd*); rlm_ratio->home (39-80 fit · 96-244 fwd*); rlm_quiet->home (54-110 fit · 149-371 fwd*); money_level->away (423-160 fit · 824-355 fwd*); sharp_gap->home (206-331 fit · 472-619 fwd*); money_moving->home (214-321 fit · 474-612 fwd*); consensus_gap->away (141-279 fit · 319-262 fwd*) |
| Wed 15:30 | BSU@UNM | moneyline | away **SPLIT** | +0 | 3-3 | 122 (+122) | 110 |  | 10% / 20% | 974 | money_delta->away (50-169 fit · 125-279 fwd*); follow_move->home (321-205 fit · 543-551 fwd*); money_level->home (423-160 fit · 824-355 fwd*); sharp_gap->away (206-331 fit · 472-619 fwd*); money_moving->away (214-321 fit · 474-612 fwd*); consensus_gap->home (141-279 fit · 319-262 fwd*) |
| Wed 18:00 | SCU@ORST | moneyline | away **SPLIT** | +0 | 5-2 | 114 (+114) | 116 |  | 9% / 40% | 883 | follow_move->away (321-205 fit · 543-551 fwd*); rlm_ratio->away (39-80 fit · 96-244 fwd*); rlm_quiet->away (54-110 fit · 149-371 fwd*); money_level->home (423-160 fit · 824-355 fwd*); sharp_gap->away (206-331 fit · 472-619 fwd*); money_moving->away (214-321 fit · 474-612 fwd*); consensus_gap->home (141-279 fit · 319-262 fwd*) |
| Wed 18:00 | MARQ@BUT | total | over **SPLIT** | +0 | 2-2 | 146.5 (-110) | 143.5 | 146.5 ($500) | 82% / 69% | 721 | follow_move->over (301-305 fit · 569-542 fwd*); money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*) |
| Wed 18:00 | MARQ@BUT | moneyline | home **SPLIT** | +0 | 5-2 | 280 (+280) | 215 | 296 ($1,000) | 4% / 10% | 721 | money_delta->home (50-169 fit · 125-279 fwd*); follow_move->away (321-205 fit · 543-551 fwd*); money_level->away (423-160 fit · 824-355 fwd*); sharp_gap->home (206-331 fit · 472-619 fwd*); money_moving->home (214-321 fit · 474-612 fwd*); consensus_gap->home (141-279 fit · 319-262 fwd*); pin_rlm->home (39-77 fit · 74-195 fwd*) |
| Wed 19:00 | SELA@DAY | moneyline | away **SPLIT** | +0 | 3-2 | 1100 (+1100) | 1100 |  | 3% / 24% | 338 | money_delta->away (50-169 fit · 125-279 fwd*); money_level->home (423-160 fit · 824-355 fwd*); sharp_gap->away (206-331 fit · 472-619 fwd*); money_moving->away (214-321 fit · 474-612 fwd*); consensus_gap->home (141-279 fit · 319-262 fwd*) |
| Wed 20:00 | SJU@HALL | moneyline | home **SPLIT** | +0 | 4-2 | 320 (+320) | 220 |  | 3% / 21% | 1393 | money_delta->home (50-169 fit · 125-279 fwd*); follow_move->away (321-205 fit · 543-551 fwd*); money_level->away (423-160 fit · 824-355 fwd*); sharp_gap->home (206-331 fit · 472-619 fwd*); money_moving->home (214-321 fit · 474-612 fwd*); consensus_gap->home (141-279 fit · 319-262 fwd*) |
| Wed 20:00 | IDHO@ASU | total | under **SPLIT** | -2.3 | 5-2 | 145.5 (-110) | 149.5 | 146 ($500) | 11% / 14% | 413 | follow_move->under (301-305 fit · 569-542 fwd*); rlm_ratio->under (122-104 fit · 195-175 fwd*); rlm_quiet->under (88-108 fit · 238-231 fwd*); money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*); pin_value->over (181-161 fit · 363-303 fwd*) |
| Wed 19:00 | SELA@DAY | total | under **SPLIT** | -5 | 5-2 | 141.5 (-105) | 142.5 |  | 23% / 32% | 338 | follow_move->under (301-305 fit · 569-542 fwd*); rlm_ratio->under (122-104 fit · 195-175 fwd*); rlm_quiet->under (88-108 fit · 238-231 fwd*); money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*); consensus_gap->over (107-102 fit · 161-125 fwd*) |
| Wed 13:00 | NJIT@WAG | spread | home | +0 | 3-0 | -2.5 (-120) | -2.5 |  | 54% / 63% | 595 | money_level->home (320-335 fit · 602-560 fwd*); sharp_gap->home (329-318 fit · 563-577 fwd*); money_moving->home (326-321 fit · 567-573 fwd*) |
| Wed 13:00 | NJIT@WAG | total | under | +0 | 2-1 | 131.5 (-114) | 131.5 |  | 16% / 38% | 595 | money_level->over (358-329 fit · 632-660 fwd*); sharp_gap->under (328-345 fit · 614-617 fwd*); money_moving->under (323-353 fit · 611-627 fwd*) |
| Wed 13:00 | NJIT@WAG | moneyline | away | +0 | 3-1 | 125 (+125) | 114 |  | 11% / 52% | 595 | follow_move->home (321-205 fit · 543-551 fwd*); money_level->away (423-160 fit · 824-355 fwd*); sharp_gap->away (206-331 fit · 472-619 fwd*); money_moving->away (214-321 fit · 474-612 fwd*) |
| Wed 14:00 | OHIO@RMU | spread | away | +0 | 3-1 | -6.5 (-102) | -6.5 | -6 ($1,000) | 69% / 84% | 590 | money_level->away (320-335 fit · 602-560 fwd*); sharp_gap->away (329-318 fit · 563-577 fwd*); money_moving->away (326-321 fit · 567-573 fwd*); pin_value->home (163-150 fit · 310-272 fwd*) |
| Wed 15:00 | GTWN@CONN | spread | home | +0 | 4-1 | -15.5 (-106) | -13.5 | -15 ($1,000) | 60% / 68% | 1055 | follow_move->home (250-266 fit · 461-445 fwd*); money_level->home (320-335 fit · 602-560 fwd*); sharp_gap->home (329-318 fit · 563-577 fwd*); money_moving->home (326-321 fit · 567-573 fwd*); pin_value->away (163-150 fit · 310-272 fwd*) |
| Wed 15:00 | GTWN@CONN | moneyline | away | +0 | 4-1 | 920 (+920) | 760 | 926 ($1,000) | 4% / 58% | 1055 | money_delta->away (50-169 fit · 125-279 fwd*); follow_move->home (321-205 fit · 543-551 fwd*); money_level->away (423-160 fit · 824-355 fwd*); sharp_gap->away (206-331 fit · 472-619 fwd*); money_moving->away (214-321 fit · 474-612 fwd*) |
| Wed 15:30 | BSU@UNM | spread | home | +0 | 3-1 | -2.5 (-115) | -1.5 |  | 46% / 49% | 974 | follow_move->home (250-266 fit · 461-445 fwd*); money_level->away (320-335 fit · 602-560 fwd*); sharp_gap->home (329-318 fit · 563-577 fwd*); money_moving->home (326-321 fit · 567-573 fwd*) |
| Wed 18:00 | MARQ@BUT | spread | away | +0 | 1-1 | -8.5 (-102) | -6.5 | -8 ($1,000) | 0% / 0% | 721 | follow_move->away (250-266 fit · 461-445 fwd*); pin_value->home (163-150 fit · 310-272 fwd*) |
| Wed 19:00 | SELA@DAY | spread | home | +0 | 1-0 | -16.5 (-110) | -16.5 |  | 0% / 0% | 338 | consensus_gap->home (86-75 fit · 108-98 fwd*) |
| Wed 20:00 | SJU@HALL | spread | home | +0 | 4-1 | 8.5 (-104) | 6.5 |  | 49% / 59% | 1393 | money_delta->home (125-128 fit · 183-187 fwd*); follow_move->away (250-266 fit · 461-445 fwd*); money_level->home (320-335 fit · 602-560 fwd*); sharp_gap->home (329-318 fit · 563-577 fwd*); money_moving->home (326-321 fit · 567-573 fwd*) |
| Wed 20:00 | IDHO@ASU | moneyline | home | +0 | 4-1 | -7000 (-7000) | -4500 |  | 97% / 100% | 413 | follow_move->home (321-205 fit · 543-551 fwd*); money_level->home (423-160 fit · 824-355 fwd*); sharp_gap->home (206-331 fit · 472-619 fwd*); money_moving->home (214-321 fit · 474-612 fwd*); consensus_gap->away (141-279 fit · 319-262 fwd*) |

