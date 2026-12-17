# CBB board

Generated 2026-12-17 01:57 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | PORT@UTAH | moneyline | away | Pinnacle | 494 -> 508 | **+0.6** | 500 | 2% | 3.5 | 141-167 fit · 192-248 fwd |
| FanDuel moved vs public | LIU@LOU | total | under | FanDuel | 151.5 -> 148.5 |  | 148.5 | 19% | 4.63 | 203-228 fit · 282-360 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 21:00 | MEM@TEX | total | over **SPLIT** | +4.2 | 4-2 | 159.5 (-110) | 160.5 | 160 ($1,500) | 44% / 50% | 6088 | follow_move->under (301-305 fit · 426-412 fwd*); sharp_gap->over (328-345 fit · 466-463 fwd*); money_moving->over (323-353 fit · 467-468 fwd*); consensus_gap->over (107-102 fit · 120-98 fwd*); pin_value->over (181-161 fit · 263-234 fwd*); pin_move->under (202-195 fit · 281-288 fwd*) |
| Wed 21:00 | LIU@LOU | total | under | +4.1 | 5-0 | 148.5 (-110) | 151.5 |  | 19% / 88% | 1640 | follow_move->under (301-305 fit · 426-412 fwd*); rlm_ratio->under (122-104 fit · 158-132 fwd*); money_level->under (358-329 fit · 476-499 fwd*); sharp_gap->under (328-345 fit · 466-463 fwd*); money_moving->under (323-353 fit · 467-468 fwd*) |
| Thu 19:00 | MSM@NEB | total | over | +3.8 | 1-0 | 144.5 (-115) | 144.5 |  | 0% / 0% | 70 | consensus_gap->over (107-102 fit · 120-98 fwd*) |
| Wed 21:00 | UVU@BSU | total | over | +3.3 | 6-1 | 162.5 (-110) | 159.5 | 162 ($1,500) | 45% / 77% | 1681 | money_delta->over (147-135 fit · 187-158 fwd*); follow_move->over (301-305 fit · 426-412 fwd*); money_level->over (358-329 fit · 476-499 fwd*); sharp_gap->over (328-345 fit · 466-463 fwd*); money_moving->over (323-353 fit · 467-468 fwd*); pin_value->under (181-161 fit · 263-234 fwd*); pin_move->over (202-195 fit · 281-288 fwd*) |
| Wed 21:00 | PORT@UTAH | total | over | +0.4 | 6-0 | 151.5 (-110) | 147.5 | 152 ($1,500) | 71% / 85% | 3423 | follow_move->over (301-305 fit · 426-412 fwd*); money_level->over (358-329 fit · 476-499 fwd*); sharp_gap->over (328-345 fit · 466-463 fwd*); money_moving->over (323-353 fit · 467-468 fwd*); pin_value->over (181-161 fit · 263-234 fwd*); pin_move->over (202-195 fit · 281-288 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 21:00 | PORT@UTAH | spread | away **SPLIT** | +0 | 3-2 | 11.5 (-114) | 9.5 | 11.5 ($3,000) | 52% / 68% | 3423 | follow_move->home (250-266 fit · 353-337 fwd*); money_level->away (320-335 fit · 443-413 fwd*); sharp_gap->away (329-318 fit · 419-425 fwd*); money_moving->away (326-321 fit · 421-423 fwd*); pin_move->home (195-216 fit · 280-267 fwd*) |
| Wed 21:00 | PORT@UTAH | moneyline | away **SPLIT** | +0 | 4-2 | 500 (+500) | 360 | 508 ($3,000) | 2% / 7% | 3423 | money_delta->away (50-169 fit · 97-215 fwd*); follow_move->home (321-205 fit · 409-427 fwd*); money_level->home (423-160 fit · 620-283 fwd*); sharp_gap->away (206-331 fit · 348-479 fwd*); money_moving->away (214-321 fit · 356-470 fwd*); pin_rlm->away (39-77 fit · 57-143 fwd*) |
| Wed 21:00 | UVU@BSU | spread | home **SPLIT** | +0 | 3-2 | -16.5 (-118) | -14.5 | -16.5 ($3,000) | 63% / 51% | 1681 | follow_move->home (250-266 fit · 353-337 fwd*); money_level->home (320-335 fit · 443-413 fwd*); sharp_gap->away (329-318 fit · 419-425 fwd*); money_moving->away (326-321 fit · 421-423 fwd*); pin_move->home (195-216 fit · 280-267 fwd*) |
| Wed 21:00 | MEM@TEX | spread | away **SPLIT** | +0 | 3-2 | 15.5 (-105) | 15.5 | 16 ($3,000) | 46% / 52% | 6088 | money_level->away (320-335 fit · 443-413 fwd*); sharp_gap->away (329-318 fit · 419-425 fwd*); money_moving->away (326-321 fit · 421-423 fwd*); pin_value->home (163-150 fit · 233-208 fwd*); pin_move->home (195-216 fit · 280-267 fwd*) |
| Wed 21:00 | MEM@TEX | moneyline | away **SPLIT** | +0 | 3-2 | 1000 (+1000) | 890 | 1019 ($3,000) | 3% / 14% | 6088 | money_delta->away (50-169 fit · 97-215 fwd*); follow_move->home (321-205 fit · 409-427 fwd*); money_level->home (423-160 fit · 620-283 fwd*); sharp_gap->away (206-331 fit · 348-479 fwd*); money_moving->away (214-321 fit · 356-470 fwd*) |
| Wed 22:30 | SOU@ORE | total | under **SPLIT** | -7.9 | 4-3 | 152.5 (-105) | 155.5 | 153.5 ($500) **retraced +1** | 61% / 62% | 1257 | money_delta->over (147-135 fit · 187-158 fwd*); follow_move->under (301-305 fit · 426-412 fwd*); money_level->under (358-329 fit · 476-499 fwd*); sharp_gap->under (328-345 fit · 466-463 fwd*); money_moving->under (323-353 fit · 467-468 fwd*); consensus_gap->over (107-102 fit · 120-98 fwd*); pin_value->over (181-161 fit · 263-234 fwd*) |
| Wed 21:00 | UVU@BSU | moneyline | home | +0 | 2-1 | -2500 (-2500) | -1450 | -1946 ($1,500) | 99% / 99% | 1681 | follow_move->home (321-205 fit · 409-427 fwd*); money_level->home (423-160 fit · 620-283 fwd*); pin_value->away (18-55 fit · 24-52 fwd*) |
| Wed 21:00 | LIU@LOU | spread | home | +0 | 3-0 | -34.5 (-110) | -34.5 |  | 59% / 62% | 1640 | money_level->home (320-335 fit · 443-413 fwd*); sharp_gap->home (329-318 fit · 419-425 fwd*); money_moving->home (326-321 fit · 421-423 fwd*) |
| Wed 22:30 | SOU@ORE | spread | away | +0 | 7-0 | 27.5 (-110) | 27.5 | 27 ($1,000) | 42% / 71% | 1257 | money_delta->away (125-128 fit · 126-136 fwd*); money_level->away (320-335 fit · 443-413 fwd*); sharp_gap->away (329-318 fit · 419-425 fwd*); money_moving->away (326-321 fit · 421-423 fwd*); consensus_gap->away (86-75 fit · 86-75 fwd*); pin_value->away (163-150 fit · 233-208 fwd*); pin_move->away (195-216 fit · 280-267 fwd*) |
| Wed 22:30 | SOU@ORE | moneyline | home | +0 | 4-1 | -20000 (-20000) | -10000 |  | 94% / 100% | 1257 | follow_move->home (321-205 fit · 409-427 fwd*); money_level->home (423-160 fit · 620-283 fwd*); sharp_gap->home (206-331 fit · 348-479 fwd*); money_moving->home (214-321 fit · 356-470 fwd*); consensus_gap->away (141-279 fit · 252-197 fwd*) |
| Thu 18:00 | ILST@MURR | total | over | +0 | 1-0 | 150.5 (-115) | 148.5 |  | 0% / 0% | 141 | follow_move->over (301-305 fit · 426-412 fwd*) |
| Thu 18:00 | ILST@MURR | moneyline | home | +0 | 1-0 | -430 (-430) | -410 |  | 0% / 0% | 141 | follow_move->home (321-205 fit · 409-427 fwd*) |
| Thu 19:00 | MSM@NEB | spread | away | +0 | 1-1 | 33.5 (-104) | 34.5 |  | 0% / 0% | 70 | follow_move->away (250-266 fit · 353-337 fwd*); consensus_gap->home (86-75 fit · 86-75 fwd*) |
| Thu 19:30 | MTU@UAB | moneyline | home | +0 | 2-0 | -205 (-205) | -188 |  | 0% / 0% | 75 | follow_move->home (321-205 fit · 409-427 fwd*); consensus_gap->home (141-279 fit · 252-197 fwd*) |
| Thu 20:00 | GRAM@DUKE | total | under | +0 | 1-0 | 147.5 (-110) | 150.5 |  | 0% / 0% | 80 | follow_move->under (301-305 fit · 426-412 fwd*) |
| Thu 20:00 | GB@UND | spread | away | +0 | 1-0 | 1.5 (-122) | 2.5 |  | 0% / 0% | 75 | follow_move->away (250-266 fit · 353-337 fwd*) |
| Thu 20:00 | GB@UND | moneyline | away | +0 | 1-0 | -108 (-108) | 126 |  | 0% / 0% | 75 | follow_move->away (321-205 fit · 409-427 fwd*) |
| Thu 21:00 | IDST@UCD | spread | away | +0 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 75 | follow_move->away (250-266 fit · 353-337 fwd*) |
| Thu 21:00 | IDST@UCD | moneyline | away | +0 | 1-1 | 172 (+172) | 205 |  | 0% / 0% | 75 | follow_move->away (321-205 fit · 409-427 fwd*); consensus_gap->home (141-279 fit · 252-197 fwd*) |
| Thu 21:30 | CLEV@ORST | spread | away | +0 | 1-1 | 21.5 (-110) | 23.5 |  | 0% / 0% | 65 | follow_move->away (250-266 fit · 353-337 fwd*); consensus_gap->home (86-75 fit · 86-75 fwd*) |
| Thu 21:30 | CLEV@ORST | total | under | +0 | 1-0 | 155.5 (-105) | 156.5 |  | 0% / 0% | 65 | follow_move->under (301-305 fit · 426-412 fwd*) |
| Thu 21:30 | CLEV@ORST | moneyline | away | +0 | 1-1 | 2000 (+2000) | 1900 |  | 0% / 0% | 65 | follow_move->away (321-205 fit · 409-427 fwd*); consensus_gap->home (141-279 fit · 252-197 fwd*) |
| Thu 21:00 | IDST@UCD | total | under | -3.8 | 1-1 | 145.5 (-105) | 146.5 |  | 0% / 0% | 75 | follow_move->under (301-305 fit · 426-412 fwd*); consensus_gap->over (107-102 fit · 120-98 fwd*) |

