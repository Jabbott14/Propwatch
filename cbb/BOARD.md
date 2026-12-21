# CBB board

Generated 2026-12-21 00:46 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | HOW@UTEP | spread | away | Pinnacle | 7.5 -> 7 | — | 6.5 | 29% | 2.1 | 141-167 fit · 229-303 fwd |
| PINNACLE moved vs public | HOW@UTEP | moneyline | away | Pinnacle | 269 -> 247 | — | 225 | 4% | 2.75 | 141-167 fit · 229-303 fwd |
| FanDuel moved vs public | HOW@UTEP | spread | away | FanDuel | 7.5 -> 6.5 | — | 6.5 | 29% | 2.1 | 203-228 fit · 326-434 fwd |
| FanDuel moved vs public | HOW@UTEP | moneyline | away | FanDuel | 260 -> 225 | — | 225 | 4% | 2.75 | 203-228 fit · 326-434 fwd |
| FanDuel moved vs public | NEV@L-IL | total | under | FanDuel | 142.5 -> 141.5 |  | 141.5 | 32% | 1.28 | 203-228 fit · 326-434 fwd |
| FanDuel moved vs public | NEV@L-IL | moneyline | home | FanDuel | 248 -> 220 |  | 220 | 6% | 2.0 | 203-228 fit · 326-434 fwd |
| FanDuel moved vs public | TLSA@SF | moneyline | home | FanDuel | 142 -> 134 |  | 134 | 14% | 2.21 | 203-228 fit · 326-434 fwd |
| FanDuel moved vs public | UIC@MOSU | moneyline | home | FanDuel | 330 -> 310 |  | 310 | 5% | 10.6 | 203-228 fit · 326-434 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 19:00 | TTU@DUKE | total | under | +6.3 | 1-0 | 141.5 (-110) | 141.5 |  | 0% / 0% | 141 | consensus_gap->under (107-102 fit · 144-111 fwd*) |
| Mon 19:00 | QUIN@PEPP | total | over | +6.3 | 2-0 | 144.5 (-115) | 143.5 |  | 0% / 0% | 60 | follow_move->over (301-305 fit · 513-485 fwd*); consensus_gap->over (107-102 fit · 144-111 fwd*) |
| Sun 21:00 | HOW@UTEP | spread | away | +5.9 | 8-1 | 6.5 (-106) | 7.5 | 7 ($1,000) | 29% / 61% | 1060 | money_delta->away (125-128 fit · 155-166 fwd*); follow_move->away (250-266 fit · 408-402 fwd*); rlm_ratio->away (42-44 fit · 55-54 fwd*); money_level->away (320-335 fit · 541-489 fwd*); sharp_gap->away (329-318 fit · 505-507 fwd*); money_moving->away (326-321 fit · 509-503 fwd*); pin_value->home (163-150 fit · 278-261 fwd*); pin_move->away (195-216 fit · 332-323 fwd*); pin_rlm->away (25-24 fit · 43-33 fwd*) |
| Sun 21:00 | HOW@UTEP | moneyline | away | +4.4 | 8-1 | 225 (+225) | 260 | 247 ($1,000) | 4% / 11% | 1060 | money_delta->away (50-169 fit · 118-251 fwd*); follow_move->away (321-205 fit · 482-511 fwd*); rlm_ratio->away (39-80 fit · 88-222 fwd*); rlm_quiet->away (54-110 fit · 138-340 fwd*); money_level->home (423-160 fit · 742-329 fwd*); sharp_gap->away (206-331 fit · 423-564 fwd*); money_moving->away (214-321 fit · 428-555 fwd*); pin_move->away (104-106 fit · 218-234 fwd*); pin_rlm->away (39-77 fit · 67-177 fwd*) |
| Mon 17:30 | SCU@BSU | spread | away | +0.6 | 1-0 | 4.5 (-110) | 4.5 |  | 0% / 0% | 45 | consensus_gap->away (86-75 fit · 100-85 fwd*) |
| Mon 19:00 | COR@MONM | spread | home | +0.6 | 1-0 | 1.5 (-118) | 1.5 |  | 0% / 0% | 65 | consensus_gap->home (86-75 fit · 100-85 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 22:00 | UCI@HAW | moneyline | away **SPLIT** | +0 | 3-2 | 102 (+102) | -108 |  | 32% / 73% | 2625 | follow_move->home (321-205 fit · 482-511 fwd*); money_level->away (423-160 fit · 742-329 fwd*); sharp_gap->away (206-331 fit · 423-564 fwd*); money_moving->away (214-321 fit · 428-555 fwd*); consensus_gap->home (141-279 fit · 288-235 fwd*) |
| Mon 15:00 | SIUE@UMKC | moneyline | home **SPLIT** | +0 | 3-2 | -138 (-138) | -140 |  | 93% / 95% | 55 | follow_move->away (321-205 fit · 482-511 fwd*); rlm_quiet->away (54-110 fit · 138-340 fwd*); money_level->home (423-160 fit · 742-329 fwd*); sharp_gap->home (206-331 fit · 423-564 fwd*); money_moving->home (214-321 fit · 428-555 fwd*) |
| Mon 15:00 | EKY@AFA | moneyline | home **SPLIT** | +0 | 2-2 | -330 (-330) | -320 |  | 98% / 91% | 55 | follow_move->home (321-205 fit · 482-511 fwd*); money_level->home (423-160 fit · 742-329 fwd*); sharp_gap->away (206-331 fit · 423-564 fwd*); money_moving->away (214-321 fit · 428-555 fwd*) |
| Sun 20:30 | NEV@L-IL | total | under **SPLIT** | -0.5 | 6-2 | 141.5 (-105) | 142.5 |  | 32% / 41% | 1716 | money_delta->under (147-135 fit · 224-192 fwd*); follow_move->under (301-305 fit · 513-485 fwd*); rlm_ratio->under (122-104 fit · 183-158 fwd*); rlm_quiet->under (88-108 fit · 218-213 fwd*); money_level->over (358-329 fit · 570-592 fwd*); sharp_gap->under (328-345 fit · 561-547 fwd*); money_moving->under (323-353 fit · 558-556 fwd*); consensus_gap->over (107-102 fit · 144-111 fwd*) |
| Sun 21:00 | HOW@UTEP | total | under **SPLIT** | -6.5 | 3-3 | 140.5 (-105) | 141.5 | 141 ($500) **retraced +1** | 22% / 22% | 1060 | money_delta->under (147-135 fit · 224-192 fwd*); follow_move->under (301-305 fit · 513-485 fwd*); rlm_quiet->under (88-108 fit · 218-213 fwd*); money_level->over (358-329 fit · 570-592 fwd*); consensus_gap->over (107-102 fit · 144-111 fwd*); pin_value->over (181-161 fit · 329-275 fwd*) |
| Sun 20:30 | NEV@L-IL | spread | away | +0 | 3-1 | -6.5 (-112) | -8.5 |  | 33% / 55% | 1772 | follow_move->home (250-266 fit · 408-402 fwd*); money_level->away (320-335 fit · 541-489 fwd*); sharp_gap->away (329-318 fit · 505-507 fwd*); money_moving->away (326-321 fit · 509-503 fwd*) |
| Sun 20:30 | NEV@L-IL | moneyline | home | +0 | 6-1 | 220 (+220) | 248 |  | 6% / 12% | 1772 | money_delta->home (50-169 fit · 118-251 fwd*); follow_move->home (321-205 fit · 482-511 fwd*); rlm_ratio->home (39-80 fit · 88-222 fwd*); rlm_quiet->home (54-110 fit · 138-340 fwd*); money_level->away (423-160 fit · 742-329 fwd*); sharp_gap->home (206-331 fit · 423-564 fwd*); money_moving->home (214-321 fit · 428-555 fwd*) |
| Sun 22:00 | UCI@HAW | spread | away | +0 | 3-1 | 1.5 (-106) | -1.5 |  | 43% / 74% | 2625 | follow_move->home (250-266 fit · 408-402 fwd*); money_level->away (320-335 fit · 541-489 fwd*); sharp_gap->away (329-318 fit · 505-507 fwd*); money_moving->away (326-321 fit · 509-503 fwd*) |
| Sun 22:00 | UCI@HAW | total | over | +0 | 3-0 | 140.5 (-115) | 140.5 |  | 74% / 95% | 2625 | money_level->over (358-329 fit · 570-592 fwd*); sharp_gap->over (328-345 fit · 561-547 fwd*); money_moving->over (323-353 fit · 558-556 fwd*) |
| Mon 12:00 | LSUNO@IW | spread | away | +0 | 1-0 | 2.5 (-106) | 3.5 |  | 0% / 0% |  | follow_move->away (250-266 fit · 408-402 fwd*) |
| Mon 12:00 | LSUNO@IW | moneyline | away | +0 | 1-1 | 120 (+120) | 135 |  | 0% / 0% |  | follow_move->away (321-205 fit · 482-511 fwd*); consensus_gap->home (141-279 fit · 288-235 fwd*) |
| Mon 13:00 | SCUS@MIA | spread | away | +0 | 1-0 | 41.5 (-118) | 42.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 408-402 fwd*) |
| Mon 14:00 | MRMK@ME | spread | away | +0 | 1-0 | -7.5 (-106) | -6.5 |  | 0% / 0% | 35 | follow_move->away (250-266 fit · 408-402 fwd*) |
| Mon 14:00 | UNF@TXAM | total | over | +0 | 1-0 | 178.5 (-112) | 173.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 513-485 fwd*) |
| Mon 15:00 | UIC@MOSU | spread | home | +0 | 1-0 | 8.5 (-110) | 9.5 |  | 0% / 0% | 40 | follow_move->home (250-266 fit · 408-402 fwd*) |
| Mon 15:00 | UIC@MOSU | total | over | +0 | 3-0 | 133.5 (-115) | 133.5 |  | 83% / 86% | 40 | money_level->over (358-329 fit · 570-592 fwd*); sharp_gap->over (328-345 fit · 561-547 fwd*); money_moving->over (323-353 fit · 558-556 fwd*) |
| Mon 15:00 | UIC@MOSU | moneyline | home | +0 | 5-0 | 310 (+310) | 330 |  | 5% / 53% | 40 | follow_move->home (321-205 fit · 482-511 fwd*); rlm_ratio->home (39-80 fit · 88-222 fwd*); money_level->home (423-160 fit · 742-329 fwd*); sharp_gap->home (206-331 fit · 423-564 fwd*); money_moving->home (214-321 fit · 428-555 fwd*) |
| Mon 15:00 | SIUE@UMKC | total | over | +0 | 3-0 | 138.5 (-110) | 138.5 |  | 78% / 86% | 55 | money_level->over (358-329 fit · 570-592 fwd*); sharp_gap->over (328-345 fit · 561-547 fwd*); money_moving->over (323-353 fit · 558-556 fwd*) |
| Mon 15:00 | EKY@AFA | spread | home | +0 | 1-0 | -7.5 (-110) | -5.5 |  | 0% / 0% | 55 | follow_move->home (250-266 fit · 408-402 fwd*) |
| Mon 15:00 | EKY@AFA | total | over | +0 | 3-0 | 167.5 (-110) | 167.5 |  | 37% / 60% | 55 | money_level->over (358-329 fit · 570-592 fwd*); sharp_gap->over (328-345 fit · 561-547 fwd*); money_moving->over (323-353 fit · 558-556 fwd*) |
| Mon 16:00 | DET@MICH | spread | away | +0 | 1-0 | 36.5 (-110) | 37.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 408-402 fwd*) |
| Mon 16:00 | DET@MICH | total | under | +0 | 1-0 | 161.5 (-105) | 162.5 |  | 0% / 0% | 50 | follow_move->under (301-305 fit · 513-485 fwd*) |
| Mon 16:00 | TLSA@SF | total | over | +0 | 3-0 | 136.5 (-115) | 136.5 |  | 69% / 70% | 55 | money_level->over (358-329 fit · 570-592 fwd*); sharp_gap->over (328-345 fit · 561-547 fwd*); money_moving->over (323-353 fit · 558-556 fwd*) |
| Mon 16:00 | TLSA@SF | moneyline | home | +0 | 5-1 | 134 (+134) | 142 |  | 14% / 31% | 55 | follow_move->home (321-205 fit · 482-511 fwd*); rlm_ratio->home (39-80 fit · 88-222 fwd*); rlm_quiet->home (54-110 fit · 138-340 fwd*); money_level->away (423-160 fit · 742-329 fwd*); sharp_gap->home (206-331 fit · 423-564 fwd*); money_moving->home (214-321 fit · 428-555 fwd*) |
| Mon 17:30 | SCU@BSU | total | over | +0 | 1-0 | 166.5 (-115) | 165.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 513-485 fwd*) |
| Mon 18:00 | VMI@VT | spread | home | +0 | 1-0 | -25.5 (-110) | -24.5 |  | 0% / 0% | 50 | follow_move->home (250-266 fit · 408-402 fwd*) |
| Mon 18:00 | VMI@VT | moneyline | home | +0 | 1-0 | -20000 (-20000) | -10000 |  | 0% / 0% | 50 | follow_move->home (321-205 fit · 482-511 fwd*) |
| Mon 18:00 | CBU@PUR | moneyline | away | +0 | 1-0 | 2400 (+2400) | 2400 |  | 0% / 0% | 60 | consensus_gap->away (141-279 fit · 288-235 fwd*) |
| Mon 18:00 | NAU@ISU | spread | home | +0 | 1-0 | -29.5 (-110) | -28.5 |  | 0% / 0% | 60 | follow_move->home (250-266 fit · 408-402 fwd*) |
| Mon 18:30 | GW@USU | moneyline | home | +0 | 3-0 | -410 (-410) | -410 |  | 97% / 100% | 100 | money_level->home (423-160 fit · 742-329 fwd*); sharp_gap->home (206-331 fit · 423-564 fwd*); money_moving->home (214-321 fit · 428-555 fwd*) |
| Mon 19:00 | CLEV@PITT | total | under | +0 | 1-0 | 148.5 (-110) | 149.5 |  | 0% / 0% | 50 | follow_move->under (301-305 fit · 513-485 fwd*) |
| Mon 19:00 | ALA@IOWA | total | over | +0 | 1-0 | 155.5 (-115) | 154.5 |  | 0% / 0% | 75 | follow_move->over (301-305 fit · 513-485 fwd*) |
| Mon 19:00 | ALA@IOWA | moneyline | home | +0 | 1-1 | 110 (+110) | 132 |  | 0% / 0% | 75 | follow_move->home (321-205 fit · 482-511 fwd*); consensus_gap->away (141-279 fit · 288-235 fwd*) |
| Mon 19:00 | TTU@DUKE | spread | home | +0 | 1-0 | -3.5 (-110) | -1.5 |  | 0% / 0% | 141 | follow_move->home (250-266 fit · 408-402 fwd*) |
| Mon 19:00 | TTU@DUKE | moneyline | home | +0 | 4-0 | -160 (-160) | -144 |  | 92% / 99% | 141 | follow_move->home (321-205 fit · 482-511 fwd*); money_level->home (423-160 fit · 742-329 fwd*); sharp_gap->home (206-331 fit · 423-564 fwd*); money_moving->home (214-321 fit · 428-555 fwd*) |
| Mon 19:00 | JVST@WICH | spread | home | +0 | 1-0 | -16.5 (-120) | -15.5 |  | 0% / 0% | 40 | follow_move->home (250-266 fit · 408-402 fwd*) |
| Mon 19:00 | JVST@WICH | total | over | +0 | 1-0 | 144.5 (-110) | 143.5 |  | 0% / 0% | 40 | follow_move->over (301-305 fit · 513-485 fwd*) |
| Mon 19:00 | JVST@WICH | moneyline | home | +0 | 1-0 | -2800 (-2800) | -2500 |  | 0% / 0% | 40 | follow_move->home (321-205 fit · 482-511 fwd*) |
| Mon 19:00 | COR@MONM | total | under | +0 | 1-0 | 155.5 (-110) | 156.5 |  | 0% / 0% | 65 | follow_move->under (301-305 fit · 513-485 fwd*) |
| Mon 19:00 | COR@MONM | moneyline | home | +0 | 1-0 | -106 (-106) | 102 |  | 0% / 0% | 65 | follow_move->home (321-205 fit · 482-511 fwd*) |
| Mon 19:00 | BRAD@UNI | spread | away | +0 | 1-0 | 4.5 (-110) | 5.5 |  | 0% / 0% | 50 | follow_move->away (250-266 fit · 408-402 fwd*) |
| Mon 19:00 | BRAD@UNI | total | under | +0 | 1-0 | 135.5 (-110) | 136.5 |  | 0% / 0% | 50 | follow_move->under (301-305 fit · 513-485 fwd*) |
| Mon 19:00 | QUIN@PEPP | moneyline | away | +0 | 1-0 | 920 (+920) | 920 |  | 0% / 0% | 60 | follow_move->away (321-205 fit · 482-511 fwd*) |
| Mon 20:00 | LINW@KSU | moneyline | away | +0 | 1-0 | 1280 (+1280) | 1280 |  | 0% / 0% | 45 | follow_move->away (321-205 fit · 482-511 fwd*) |
| Mon 20:00 | GB@SDST | spread | away | +0 | 1-0 | 7.5 (-115) | 8.5 |  | 0% / 0% | 45 | follow_move->away (250-266 fit · 408-402 fwd*) |
| Mon 20:00 | UNM@ORST | moneyline | away | +0 | 1-0 | -115 (-115) | -115 |  | 0% / 0% | 95 | consensus_gap->away (141-279 fit · 288-235 fwd*) |
| Mon 20:00 | CIT@UNC | total | under | +0 | 1-0 | 151.5 (-110) | 152.5 |  | 0% / 0% | 55 | follow_move->under (301-305 fit · 513-485 fwd*) |
| Mon 21:00 | NIU@ARIZ | spread | away | +0 | 1-0 | 27.5 (-110) | 28.5 |  | 0% / 0% | 60 | follow_move->away (250-266 fit · 408-402 fwd*) |
| Mon 21:00 | BEL@ILST | moneyline | away | +0 | 1-0 | 255 (+255) | 255 |  | 0% / 0% | 45 | consensus_gap->away (141-279 fit · 288-235 fwd*) |
| Mon 17:00 | MILW@VAN | total | under | -6.3 | 1-1 | 154.5 (-110) | 155.5 |  | 0% / 0% | 75 | follow_move->under (301-305 fit · 513-485 fwd*); consensus_gap->over (107-102 fit · 144-111 fwd*) |
| Mon 18:30 | GW@USU | total | under | -6.3 | 1-1 | 155.5 (-105) | 157.5 |  | 0% / 0% | 100 | follow_move->under (301-305 fit · 513-485 fwd*); consensus_gap->over (107-102 fit · 144-111 fwd*) |
| Mon 20:00 | LINW@KSU | total | under | -6.3 | 1-1 | 153.5 (-110) | 155.5 |  | 0% / 0% | 45 | follow_move->under (301-305 fit · 513-485 fwd*); consensus_gap->over (107-102 fit · 144-111 fwd*) |
| Mon 20:00 | GB@SDST | total | over | -6.3 | 1-1 | 144.5 (-110) | 143.5 |  | 0% / 0% | 45 | follow_move->over (301-305 fit · 513-485 fwd*); consensus_gap->under (107-102 fit · 144-111 fwd*) |

