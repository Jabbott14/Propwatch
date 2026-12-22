# CBB board

Generated 2026-12-22 01:03 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | BEL@ILST | moneyline | away | Pinnacle | 291 -> 278 | — | 265 | 2% | 15.0 | 141-167 fit · 231-309 fwd |
| PINNACLE moved vs public | KENT@UTEP | moneyline | away | Pinnacle | 149 -> 138 | **+1.7** | 136 | 11% | 2.27 | 141-167 fit · 231-309 fwd |
| FanDuel moved vs public | CCAR@WM | moneyline | away | FanDuel | 245 -> 235 |  | 235 | 2% | 1.5 | 203-228 fit · 329-447 fwd |
| FanDuel moved vs public | KENT@UTEP | total | under | FanDuel | 142.5 -> 141.5 | — | 141.5 | 13% | 1.31 | 203-228 fit · 329-447 fwd |
| FanDuel moved vs public | KENT@UTEP | moneyline | away | FanDuel | 142 -> 136 | **+1.7** | 136 | 11% | 2.27 | 203-228 fit · 329-447 fwd |
| FanDuel moved vs public | WKU@TULN | moneyline | home | FanDuel | 420 -> 385 |  | 385 | 1% | 8.0 | 203-228 fit · 329-447 fwd |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 21:00 | KENT@UTEP | total | under | +11.9 | 7-1 | 141.5 (-110) | 142.5 | 141.5 ($1,500) | 13% / 17% | 732 | money_delta->under (147-135 fit · 231-195 fwd*); follow_move->under (301-305 fit · 519-498 fwd*); rlm_ratio->under (122-104 fit · 185-162 fwd*); rlm_quiet->under (88-108 fit · 220-218 fwd*); money_level->over (358-329 fit · 583-601 fwd*); sharp_gap->under (328-345 fit · 572-559 fwd*); money_moving->under (323-353 fit · 569-568 fwd*); consensus_gap->under (107-102 fit · 147-114 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 21:00 | BEL@ILST | total | under **SPLIT** | +7 | 4-2 | 140.5 (-115) | 138.5 | 139.5 ($1,500) | 5% / 7% | 1807 | money_delta->under (147-135 fit · 231-195 fwd*); follow_move->over (301-305 fit · 519-498 fwd*); money_level->over (358-329 fit · 583-601 fwd*); sharp_gap->under (328-345 fit · 572-559 fwd*); money_moving->under (323-353 fit · 569-568 fwd*); pin_value->under (181-161 fit · 336-281 fwd*) |
| Mon 21:00 | BEL@ILST | moneyline | away **SPLIT** | +3.4 | 4-2 | 265 (+265) | 255 | 278 ($3,000) | 2% / 30% | 1807 | follow_move->home (321-205 fit · 488-523 fwd*); money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->away (206-331 fit · 429-576 fwd*); money_moving->away (214-321 fit · 434-567 fwd*); pin_move->away (104-106 fit · 220-239 fwd*); pin_rlm->away (39-77 fit · 67-182 fwd*) |
| Mon 21:00 | NIU@ARIZ | spread | home **SPLIT** | +0.2 | 4-2 | -25.5 (-110) | -28.5 | -25.5 ($3,000) | 20% / 67% | 2261 | money_delta->home (125-128 fit · 163-170 fwd*); follow_move->away (250-266 fit · 421-407 fwd*); money_level->home (320-335 fit · 555-498 fwd*); sharp_gap->home (329-318 fit · 518-517 fwd*); money_moving->home (326-321 fit · 522-513 fwd*); pin_move->away (195-216 fit · 340-328 fwd*) |
| Tue 19:30 | UCSD@SJSU | total | under | +6 | 1-0 | 151.5 (-110) | 151.5 |  | 0% / 0% | 45 | consensus_gap->under (107-102 fit · 147-114 fwd*) |
| Tue 20:00 | CAN@DEP | total | over | +6 | 2-0 | 138.5 (-115) | 137.5 |  | 0% / 0% | 40 | follow_move->over (301-305 fit · 519-498 fwd*); consensus_gap->over (107-102 fit · 147-114 fwd*) |
| Mon 21:00 | KENT@UTEP | moneyline | away | +3.4 | 7-1 | 136 (+136) | 142 | 138 ($3,000) **retraced +1.7** | 11% / 25% | 767 | follow_move->away (321-205 fit · 488-523 fwd*); rlm_ratio->away (39-80 fit · 88-230 fwd*); rlm_quiet->away (54-110 fit · 138-348 fwd*); money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->away (206-331 fit · 429-576 fwd*); money_moving->away (214-321 fit · 434-567 fwd*); pin_move->away (104-106 fit · 220-239 fwd*); pin_rlm->away (39-77 fit · 67-182 fwd*) |
| Mon 21:00 | BEL@ILST | spread | away | +0.2 | 4-1 | 7.5 (-102) | 7.5 | 7.5 ($3,000) | 66% / 91% | 1807 | money_delta->home (125-128 fit · 163-170 fwd*); money_level->away (320-335 fit · 555-498 fwd*); sharp_gap->away (329-318 fit · 518-517 fwd*); money_moving->away (326-321 fit · 522-513 fwd*); pin_move->away (195-216 fit · 340-328 fwd*) |
| Mon 21:00 | KENT@UTEP | spread | away | +0.2 | 5-0 | 3.5 (-108) | 3.5 | 3 ($3,000) | 63% / 72% | 767 | money_level->away (320-335 fit · 555-498 fwd*); sharp_gap->away (329-318 fit · 518-517 fwd*); money_moving->away (326-321 fit · 522-513 fwd*); pin_value->away (163-150 fit · 283-264 fwd*); pin_move->away (195-216 fit · 340-328 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 14:00 | UTM@DAV | moneyline | home **SPLIT** | +0 | 2-2 | -465 (-465) | -430 |  | 100% / 98% | 90 | follow_move->home (321-205 fit · 488-523 fwd*); money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->away (206-331 fit · 429-576 fwd*); money_moving->away (214-321 fit · 434-567 fwd*) |
| Mon 21:00 | NIU@ARIZ | total | over | +0 | 5-0 | 151.5 (-115) | 150.5 | 151.5 ($1,500) **retraced +1.5** | 70% / 82% | 2261 | follow_move->over (301-305 fit · 519-498 fwd*); money_level->over (358-329 fit · 583-601 fwd*); sharp_gap->over (328-345 fit · 572-559 fwd*); money_moving->over (323-353 fit · 569-568 fwd*); pin_move->over (202-195 fit · 359-338 fwd*) |
| Mon 21:00 | NIU@ARIZ | moneyline | home | +0 | 4-1 | -20000 (-20000) | -10000 |  | 97% / 100% | 2155 | follow_move->home (321-205 fit · 488-523 fwd*); money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->home (206-331 fit · 429-576 fwd*); money_moving->home (214-321 fit · 434-567 fwd*); consensus_gap->away (141-279 fit · 298-239 fwd*) |
| Tue 12:00 | WKU@TULN | spread | home | +0 | 1-0 | 9.5 (-105) | 10.5 |  | 0% / 0% | 45 | follow_move->home (250-266 fit · 421-407 fwd*) |
| Tue 12:00 | WKU@TULN | total | over | +0 | 1-0 | 151.5 (-110) | 150.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 12:00 | WKU@TULN | moneyline | home | +0 | 5-1 | 385 (+385) | 420 |  | 1% / 8% | 45 | follow_move->home (321-205 fit · 488-523 fwd*); rlm_ratio->home (39-80 fit · 88-230 fwd*); rlm_quiet->home (54-110 fit · 138-348 fwd*); money_level->away (423-160 fit · 757-333 fwd*); sharp_gap->home (206-331 fit · 429-576 fwd*); money_moving->home (214-321 fit · 434-567 fwd*) |
| Tue 12:00 | CCAR@WM | spread | away | +0 | 1-0 | 6.5 (-105) | 7.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 12:00 | CCAR@WM | moneyline | away | +0 | 5-1 | 235 (+235) | 245 |  | 2% / 3% | 55 | follow_move->away (321-205 fit · 488-523 fwd*); rlm_ratio->away (39-80 fit · 88-230 fwd*); rlm_quiet->away (54-110 fit · 138-348 fwd*); money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->away (206-331 fit · 429-576 fwd*); money_moving->away (214-321 fit · 434-567 fwd*) |
| Tue 13:00 | SHU@UK | spread | away | +0 | 1-0 | 28.5 (-104) | 29.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 13:00 | SHU@UK | total | over | +0 | 1-0 | 155.5 (-110) | 154.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 13:00 | TOWS@UCF | moneyline | away | +0 | 2-1 | 390 (+390) | 390 |  | 1% / 2% | 60 | money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->away (206-331 fit · 429-576 fwd*); money_moving->away (214-321 fit · 434-567 fwd*) |
| Tue 14:00 | COLG@CLEM | moneyline | home | +0 | 1-0 | -1050 (-1050) | -900 |  | 0% / 0% | 60 | follow_move->home (321-205 fit · 488-523 fwd*) |
| Tue 14:00 | UTM@DAV | total | under | +0 | 1-0 | 137.5 (-105) | 138.5 |  | 0% / 0% | 60 | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 15:00 | UND@COLO | moneyline | home | +0 | 4-0 | -4000 (-4000) | -3500 |  | 99% / 100% | 40 | follow_move->home (321-205 fit · 488-523 fwd*); money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->home (206-331 fit · 429-576 fwd*); money_moving->home (214-321 fit · 434-567 fwd*) |
| Tue 16:00 | UCRV@UCLA | spread | away | +0 | 1-0 | 29.5 (-102) | 30.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 16:00 | UCRV@UCLA | total | under | +0 | 1-0 | 154.5 (-105) | 155.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 16:00 | CSB@USD | spread | away | +0 | 1-0 | 8.5 (-102) | 9.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 16:00 | CSB@USD | total | over | +0 | 1-0 | 146.5 (-115) | 145.5 |  | 0% / 0% |  | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 16:00 | CSB@USD | moneyline | away | +0 | 2-1 | 330 (+330) | 330 |  | 1% / 4% |  | money_level->home (423-160 fit · 757-333 fwd*); sharp_gap->away (206-331 fit · 429-576 fwd*); money_moving->away (214-321 fit · 434-567 fwd*) |
| Tue 16:00 | STON@BRWN | moneyline | home | +0 | 2-1 | 188 (+188) | 188 |  | 7% / 42% | 50 | money_level->away (423-160 fit · 757-333 fwd*); sharp_gap->home (206-331 fit · 429-576 fwd*); money_moving->home (214-321 fit · 434-567 fwd*) |
| Tue 16:00 | USM@MISS | spread | away | +0 | 1-0 | 28.5 (-110) | 29.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 17:00 | PORT@LBSU | total | over | +0 | 1-0 | 148.5 (-110) | 146.5 |  | 0% / 0% |  | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 17:00 | PORT@LBSU | moneyline | away | +0 | 1-0 | 102 (+102) | 104 |  | 0% / 0% |  | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 18:00 | OAK@MSU | spread | away | +0 | 1-0 | 26.5 (-102) | 27.5 |  | 0% / 0% | 60 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 18:00 | BUFF@URI | spread | away | +0 | 1-0 | 6.5 (-102) | 7.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 18:00 | BUFF@URI | total | under | +0 | 1-0 | 142.5 (-105) | 143.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 18:00 | WYO@LMU | spread | away | +0 | 1-0 | -7.5 (-102) | -7 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 18:00 | WCU@WOF | spread | away | +0 | 1-0 | -1.5 (-105) | 1.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 18:00 | WCU@WOF | moneyline | away | +0 | 1-0 | -115 (-115) | -104 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 18:00 | NCAT@CHAR | spread | away | +0 | 1-0 | 15.5 (-102) | 16.5 |  | 0% / 0% | 40 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 18:30 | PROV@VILL | total | over | +0 | 1-0 | 143.5 (-110) | 141.5 |  | 0% / 0% | 90 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 18:30 | PROV@VILL | moneyline | home | +0 | 1-0 | -132 (-132) | -122 |  | 0% / 0% | 90 | follow_move->home (321-205 fit · 488-523 fwd*) |
| Tue 19:00 | JOES@PSU | total | over | +0 | 1-0 | 148.5 (-115) | 147.5 |  | 0% / 0% | 50 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | USF@COFC | spread | away | +0 | 1-0 | -2.5 (-102) | -1.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:00 | USF@COFC | total | under | +0 | 1-0 | 171.5 (-105) | 173.5 |  | 0% / 0% | 50 | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | WRST@M-OH | spread | away | +0 | 1-0 | 3.5 (-102) | 4.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:00 | WRST@M-OH | total | under | +0 | 1-0 | 156.5 (-110) | 157.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | WRST@M-OH | moneyline | away | +0 | 1-0 | 142 (+142) | 170 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 19:00 | MRST@CIN | spread | away | +0 | 1-0 | 29.5 (-102) | 30 |  | 0% / 0% | 35 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:00 | MRST@CIN | total | under | +0 | 1-0 | 133.5 (-105) | 134 |  | 0% / 0% | 35 | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | SAM@CHAT | spread | away | +0 | 1-0 | 3.5 (-110) | 4.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:00 | SAM@CHAT | total | over | +0 | 1-0 | 150.5 (-110) | 148.5 |  | 0% / 0% | 50 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | SAM@CHAT | moneyline | away | +0 | 1-0 | 134 (+134) | 165 |  | 0% / 0% | 50 | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 19:00 | SIU@DRKE | spread | away | +0 | 1-0 | 3.5 (-115) | 4.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:00 | SIU@DRKE | total | over | +0 | 1-0 | 144.5 (-110) | 144 |  | 0% / 0% |  | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | SIU@DRKE | moneyline | away | +0 | 1-0 | 128 (+128) | 155 |  | 0% / 0% |  | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 19:00 | UCSB@FRES | spread | away | +0 | 1-0 | -7.5 (-110) | -6.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:00 | UCSB@FRES | total | over | +0 | 1-0 | 144.5 (-110) | 143.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | UCSB@FRES | moneyline | away | +0 | 1-0 | -310 (-310) | -285 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 19:00 | FUR@ETSU | spread | away | +0 | 1-0 | -1.5 (+100) | 1.5 |  | 0% / 0% | 35 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:00 | FUR@ETSU | total | over | +0 | 1-0 | 146.5 (-110) | 146 |  | 0% / 0% | 35 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 19:00 | FUR@ETSU | moneyline | away | +0 | 1-0 | -110 (-110) | -105 |  | 0% / 0% | 35 | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 19:30 | UCSD@SJSU | spread | away | +0 | 1-0 | 7.5 (-110) | 8.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:30 | UCSD@SJSU | moneyline | away | +0 | 1-0 | 260 (+260) | 300 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 488-523 fwd*) |
| Tue 19:30 | MER@TNTC | spread | away | +0 | 1-0 | 10.5 (-110) | 11.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 19:30 | MER@TNTC | total | under | +0 | 1-0 | 178.5 (-110) | 179.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 19:30 | MER@TNTC | moneyline | away | +0 | 1-1 | 440 (+440) | 425 |  | 0% / 0% |  | follow_move->away (321-205 fit · 488-523 fwd*); consensus_gap->home (141-279 fit · 298-239 fwd*) |
| Tue 20:00 | UST@STAN | spread | away | +0 | 1-1 | 9.5 (-102) | 11.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 421-407 fwd*); consensus_gap->home (86-75 fit · 101-90 fwd*) |
| Tue 20:00 | UST@STAN | total | under | +0 | 1-0 | 142.5 (-105) | 143.5 |  | 0% / 0% |  | follow_move->under (301-305 fit · 519-498 fwd*) |
| Tue 20:00 | UST@STAN | moneyline | away | +0 | 2-0 | 390 (+390) | 512 |  | 0% / 0% |  | follow_move->away (321-205 fit · 488-523 fwd*); consensus_gap->away (141-279 fit · 298-239 fwd*) |
| Tue 20:00 | UALR@MEM | total | over | +0 | 1-0 | 161.5 (-110) | 160.5 |  | 0% / 0% | 40 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 20:00 | UALR@MEM | moneyline | home | +0 | 1-1 | -2300 (-2300) | -1600 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 488-523 fwd*); consensus_gap->away (141-279 fit · 298-239 fwd*) |
| Tue 20:00 | PFW@WIS | spread | away | +0 | 1-0 | 25.5 (-104) | 26.5 |  | 0% / 0% | 35 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 20:00 | PFW@WIS | moneyline | home | +0 | 1-0 | -20000 (-20000) | -10000 |  | 0% / 0% | 35 | follow_move->home (321-205 fit · 488-523 fwd*) |
| Tue 20:30 | OKLA@SMU | total | over | +0 | 1-0 | 148.5 (-110) | 145.5 |  | 0% / 0% | 75 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 20:30 | OKLA@SMU | moneyline | home | +0 | 1-0 | -150 (-150) | -146 |  | 0% / 0% | 65 | follow_move->home (321-205 fit · 488-523 fwd*) |
| Tue 20:30 | CREI@XAV | spread | away | +0 | 1-0 | 3.5 (-105) | 4.5 |  | 0% / 0% | 90 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 20:30 | CREI@XAV | moneyline | away | +0 | 1-1 | 140 (+140) | 158 |  | 0% / 0% | 90 | follow_move->away (321-205 fit · 488-523 fwd*); consensus_gap->home (141-279 fit · 298-239 fwd*) |
| Tue 21:00 | LAS@BYU | total | over | +0 | 1-0 | 160.5 (-110) | 159.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 519-498 fwd*) |
| Tue 21:00 | SUU@UTAH | spread | away | +0 | 1-0 | 15.5 (-110) | 16.5 |  | 0% / 0% | 40 | follow_move->away (250-266 fit · 421-407 fwd*) |
| Tue 21:00 | SUU@UTAH | moneyline | home | +0 | 1-0 | -2000 (-2000) | -1600 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 488-523 fwd*) |

