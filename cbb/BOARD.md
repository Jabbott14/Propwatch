# CBB board

Generated 2026-12-14 05:55 UTC. Upcoming games with a FanDuel line. Every game is listed;
nothing is cut.

**FEED WARNING: Action Network has carried NO FanDuel (book 69) CBB rows since 2026-12-11T0457Z; newest snapshot 2026-12-14T0526Z. Games below use FanDuel's own lobby line + AN's consensus split (cbb/fdref.py).**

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
| FanDuel moved vs public | MCN@SCU | moneyline | away | FanDuel | 165 -> 150 |  | 150 | 12% | 3.33 | 203-228 fit · 271-351 fwd |
| FanDuel moved vs public | UNCO@STAN | moneyline | away | FanDuel | 1900 -> 2000 |  | 2000 | 7% | 13.57 | 203-228 fit · 271-351 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 22:00 | ASU@ORST | moneyline | away | +6.8 | 4-1 | -106 (-106) | -118 | -106 ($1,000) | 41% / 59% | 701 | follow_move->home (321-205 fit · 387-414 fwd*); money_level->away (423-160 fit · 590-275 fwd*); sharp_gap->away (206-331 fit · 330-462 fwd*); money_moving->away (214-321 fit · 338-452 fwd*); pin_move->away (104-106 fit · 187-190 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 11:00 | QUC@SHU | moneyline | home **SPLIT** | +0 | 3-2 | 188 (+188) | 155 |  | 10% / 20% | 732 | money_delta->home (50-169 fit · 95-206 fwd*); follow_move->away (321-205 fit · 387-414 fwd*); money_level->away (423-160 fit · 590-275 fwd*); sharp_gap->home (206-331 fit · 330-462 fwd*); money_moving->home (214-321 fit · 338-452 fwd*) |
| Mon 19:00 | STET@CIN | total | over **SPLIT** | +0 | 3-2 | 147.5 (-114) | 148.5 |  | 59% / 64% | 242 | follow_move->under (301-305 fit · 403-393 fwd*); rlm_quiet->under (88-108 fit · 182-180 fwd*); money_level->over (358-329 fit · 450-477 fwd*); sharp_gap->over (328-345 fit · 443-439 fwd*); money_moving->over (323-353 fit · 447-442 fwd*) |
| Mon 19:00 | TOWS@HOW | total | over **SPLIT** | +0 | 2-2 | 137.5 (-105) | 136.5 |  | 87% / 76% | 302 | follow_move->over (301-305 fit · 403-393 fwd*); money_level->over (358-329 fit · 450-477 fwd*); sharp_gap->under (328-345 fit · 443-439 fwd*); money_moving->under (323-353 fit · 447-442 fwd*) |
| Mon 19:30 | COFC@BEL | moneyline | away **SPLIT** | +0 | 3-3 | -115 (-115) | -105 |  | 31% / 24% | 499 | money_delta->away (50-169 fit · 95-206 fwd*); follow_move->away (321-205 fit · 387-414 fwd*); rlm_quiet->away (54-110 fit · 111-270 fwd*); money_level->home (423-160 fit · 590-275 fwd*); sharp_gap->home (206-331 fit · 330-462 fwd*); money_moving->home (214-321 fit · 338-452 fwd*) |
| Mon 21:00 | MCN@SCU | moneyline | away **SPLIT** | +0 | 5-2 | 150 (+150) | 165 |  | 12% / 40% | 338 | follow_move->away (321-205 fit · 387-414 fwd*); rlm_ratio->away (39-80 fit · 73-185 fwd*); rlm_quiet->away (54-110 fit · 111-270 fwd*); money_level->home (423-160 fit · 590-275 fwd*); sharp_gap->away (206-331 fit · 330-462 fwd*); money_moving->away (214-321 fit · 338-452 fwd*); consensus_gap->home (141-279 fit · 237-187 fwd*) |
| Mon 21:00 | DEN@UTU | total | under **SPLIT** | +0 | 3-2 | 146.5 (-115) | 145.5 | 146 ($500) | 23% / 24% | 307 | follow_move->over (301-305 fit · 403-393 fwd*); money_level->over (358-329 fit · 450-477 fwd*); sharp_gap->under (328-345 fit · 443-439 fwd*); money_moving->under (323-353 fit · 447-442 fwd*); pin_value->under (181-161 fit · 250-226 fwd*) |
| Mon 22:00 | UNCO@STAN | total | over **SPLIT** | +0 | 2-2 | 140.5 (-110) | 139.5 |  | 81% / 56% | 302 | follow_move->over (301-305 fit · 403-393 fwd*); money_level->over (358-329 fit · 450-477 fwd*); sharp_gap->under (328-345 fit · 443-439 fwd*); money_moving->under (323-353 fit · 447-442 fwd*) |
| Mon 21:00 | DEN@UTU | moneyline | home **SPLIT** | -6.8 | 4-3 | -134 (-134) | -145 | -135 ($1,000) | 80% / 81% | 307 | follow_move->away (321-205 fit · 387-414 fwd*); rlm_quiet->away (54-110 fit · 111-270 fwd*); money_level->home (423-160 fit · 590-275 fwd*); sharp_gap->home (206-331 fit · 330-462 fwd*); money_moving->home (214-321 fit · 338-452 fwd*); consensus_gap->home (141-279 fit · 237-187 fwd*); pin_move->away (104-106 fit · 187-190 fwd*) |
| Mon 11:00 | QUC@SHU | spread | away | +0 | 1-0 | -5.5 (-110) | -4.5 |  | 0% / 0% | 691 | follow_move->away (250-266 fit · 330-320 fwd*) |
| Mon 19:00 | STET@CIN | moneyline | home | +0 | 1-0 | -50000 (-50000) | -10000 |  | 0% / 0% | 242 | follow_move->home (321-205 fit · 387-414 fwd*) |
| Mon 19:00 | TOWS@HOW | moneyline | away | +0 | 1-1 | -115 (-115) | -110 |  | 0% / 0% | 302 | follow_move->away (321-205 fit · 387-414 fwd*); consensus_gap->home (141-279 fit · 237-187 fwd*) |
| Mon 19:30 | COFC@BEL | spread | away | +0 | 1-0 | 0.5 (-118) | 1.5 |  | 0% / 0% | 545 | follow_move->away (250-266 fit · 330-320 fwd*) |
| Mon 19:30 | COFC@BEL | total | under | +0 | 1-0 | 154.5 (-110) | 155.5 |  | 0% / 0% | 479 | follow_move->under (301-305 fit · 403-393 fwd*) |
| Mon 20:30 | WIN@WYO | total | over | +0 | 4-0 | 160.5 (-108) | 159.5 |  | 52% / 78% | 348 | follow_move->over (301-305 fit · 403-393 fwd*); money_level->over (358-329 fit · 450-477 fwd*); sharp_gap->over (328-345 fit · 443-439 fwd*); money_moving->over (323-353 fit · 447-442 fwd*) |
| Mon 20:30 | WIN@WYO | moneyline | home | +0 | 4-1 | -7000 (-7000) | -5000 |  | 95% / 100% | 348 | follow_move->home (321-205 fit · 387-414 fwd*); money_level->home (423-160 fit · 590-275 fwd*); sharp_gap->home (206-331 fit · 330-462 fwd*); money_moving->home (214-321 fit · 338-452 fwd*); consensus_gap->away (141-279 fit · 237-187 fwd*) |
| Mon 21:00 | CBU@UCD | spread | away | +0 | 2-1 | 3.5 (-120) | 1.5 | 3 ($1,000) | 0% / 0% | 338 | follow_move->home (250-266 fit · 330-320 fwd*); consensus_gap->away (86-75 fit · 81-74 fwd*); pin_value->away (163-150 fit · 223-199 fwd*) |
| Mon 21:00 | CBU@UCD | total | over | +0 | 5-0 | 142.5 (-114) | 140.5 | 142.5 ($500) | 85% / 88% | 338 | follow_move->over (301-305 fit · 403-393 fwd*); money_level->over (358-329 fit · 450-477 fwd*); sharp_gap->over (328-345 fit · 443-439 fwd*); money_moving->over (323-353 fit · 447-442 fwd*); pin_move->over (202-195 fit · 267-275 fwd*) |
| Mon 21:00 | CBU@UCD | moneyline | home | +0 | 5-0 | -152 (-152) | -130 | -154 ($1,000) | 87% / 92% | 338 | follow_move->home (321-205 fit · 387-414 fwd*); money_level->home (423-160 fit · 590-275 fwd*); sharp_gap->home (206-331 fit · 330-462 fwd*); money_moving->home (214-321 fit · 338-452 fwd*); consensus_gap->home (141-279 fit · 237-187 fwd*) |
| Mon 22:00 | UNCO@STAN | spread | away | +0 | 1-1 | 21.5 (-105) | 22.5 |  | 0% / 0% | 302 | follow_move->away (250-266 fit · 330-320 fwd*); consensus_gap->home (86-75 fit · 81-74 fwd*) |
| Mon 22:00 | UNCO@STAN | moneyline | away | +0 | 5-1 | 2000 (+2000) | 1900 |  | 7% / 95% | 302 | follow_move->away (321-205 fit · 387-414 fwd*); rlm_ratio->away (39-80 fit · 73-185 fwd*); money_level->away (423-160 fit · 590-275 fwd*); sharp_gap->away (206-331 fit · 330-462 fwd*); money_moving->away (214-321 fit · 338-452 fwd*); consensus_gap->home (141-279 fit · 237-187 fwd*) |
| Mon 22:00 | ASU@ORST | spread | home | +0 | 2-1 | -0.5 (-118) | 1.5 | -1 ($1,000) | 0% / 0% | 737 | follow_move->home (250-266 fit · 330-320 fwd*); pin_value->home (163-150 fit · 223-199 fwd*); pin_move->away (195-216 fit · 265-255 fwd*) |
| Mon 22:00 | ASU@ORST | total | over | +0 | 1-1 | 154.5 (-106) | 151.5 | 153.5 ($500) | 0% / 0% | 737 | follow_move->over (301-305 fit · 403-393 fwd*); pin_value->under (181-161 fit · 250-226 fwd*) |
| Mon 11:00 | QUC@SHU | total | over | -4.7 | 4-1 | 167.5 (-105) | 166.5 |  | 61% / 73% | 732 | money_delta->under (147-135 fit · 184-152 fwd*); follow_move->over (301-305 fit · 403-393 fwd*); money_level->over (358-329 fit · 450-477 fwd*); sharp_gap->over (328-345 fit · 443-439 fwd*); money_moving->over (323-353 fit · 447-442 fwd*) |

