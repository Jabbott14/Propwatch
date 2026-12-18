# CBB board

Generated 2026-12-18 05:57 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | CSU@NEV | moneyline | away | Pinnacle | 176 -> 174 | — | 160 | 8% | 2.25 | 141-167 fit · 202-263 fwd |
| PINNACLE moved vs public | SIUE@VALP | moneyline | away | Pinnacle | 652 -> 630 | — | 610 | 4% | 1.5 | 141-167 fit · 202-263 fwd |
| PINNACLE moved vs public | SJSU@STAN | moneyline | away | Pinnacle | 542 -> 523 | — | 500 | 4% | 18.0 | 141-167 fit · 202-263 fwd |
| FanDuel moved vs public | BEL@BRAD | total | under | FanDuel | 130.5 -> 129.5 | — | 129.5 | 7% | 3.14 | 203-228 fit · 295-377 fwd |
| FanDuel moved vs public | DAV@DRKE | moneyline | home | FanDuel | 158 -> 146 |  | 146 | 11% | 1.27 | 203-228 fit · 295-377 fwd |
| FanDuel moved vs public | MIZZ@IND | moneyline | away | FanDuel | 440 -> 350 | — | 350 | 4% | 1.5 | 203-228 fit · 295-377 fwd |
| FanDuel moved vs public | SIUE@VALP | moneyline | away | FanDuel | 640 -> 610 | — | 610 | 4% | 1.5 | 203-228 fit · 295-377 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 19:00 | WM@RICH | moneyline | away **SPLIT** | +6.1 | 3-3 | 205 (+205) | 240 | 216 ($1,000) | 8% / 2% | 232 | follow_move->away (321-205 fit · 427-445 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); pin_move->away (104-106 fit · 201-202 fwd*) |
| Fri 14:00 | L-IL@FAU | total | under **SPLIT** | +4.2 | 3-3 | 149.5 (-115) | 150.5 |  | 6% / 5% | 368 | follow_move->under (301-305 fit · 451-432 fwd*); rlm_quiet->under (88-108 fit · 194-193 fwd*); money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->over (328-345 fit · 489-487 fwd*); money_moving->over (323-353 fit · 490-493 fwd*); consensus_gap->under (107-102 fit · 124-100 fwd*) |
| Fri 17:30 | MIZZ@IND | total | over **SPLIT** | +2.4 | 4-2 | 149.5 (-110) | 150.5 | 150 ($500) | 77% / 92% | 656 | follow_move->under (301-305 fit · 451-432 fwd*); rlm_quiet->under (88-108 fit · 194-193 fwd*); money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->over (328-345 fit · 489-487 fwd*); money_moving->over (323-353 fit · 490-493 fwd*); pin_value->over (181-161 fit · 287-244 fwd*) |
| Fri 19:00 | WM@RICH | total | over | +6.6 | 3-0 | 162.5 (-115) | 162.5 | 163.5 ($500) | 0% / 0% | 232 | consensus_gap->over (107-102 fit · 124-100 fwd*); pin_value->over (181-161 fit · 287-244 fwd*); pin_move->over (202-195 fit · 302-305 fwd*) |
| Fri 19:00 | CAMP@ECU | total | over | +6.6 | 2-0 | 147.5 (-115) | 147.5 | 148 ($500) | 0% / 0% | 201 | consensus_gap->over (107-102 fit · 124-100 fwd*); pin_value->over (181-161 fit · 287-244 fwd*) |
| Fri 20:00 | UNI@SIU | total | over | +6.6 | 2-1 | 154.5 (-115) | 156.5 | 155 ($500) | 0% / 0% | 186 | follow_move->under (301-305 fit · 451-432 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*); pin_value->over (181-161 fit · 287-244 fwd*) |
| Fri 22:00 | SJSU@STAN | total | over | +6.6 | 4-0 | 143.5 (-110) | 142.5 | 144.5 ($500) | 0% / 0% | 171 | follow_move->over (301-305 fit · 451-432 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*); pin_value->over (181-161 fit · 287-244 fwd*); pin_move->over (202-195 fit · 302-305 fwd*) |
| Fri 20:00 | BEL@BRAD | moneyline | away | +6.1 | 1-0 | -150 (-150) | -150 | -150 ($1,000) | 0% / 0% | 343 | pin_move->away (104-106 fit · 201-202 fwd*) |
| Fri 17:00 | USI@VAN | total | over | +4.2 | 5-0 | 149.5 (-115) | 147.5 | 149.5 ($500) | 81% / 85% | 186 | follow_move->over (301-305 fit · 451-432 fwd*); money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->over (328-345 fit · 489-487 fwd*); money_moving->over (323-353 fit · 490-493 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*) |
| Fri 18:30 | BING@NIAG | total | over | +4.2 | 2-0 | 139.5 (-115) | 138.5 |  | 0% / 0% | 116 | follow_move->over (301-305 fit · 451-432 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*) |
| Fri 18:31 | NHC@STON | total | over | +4.2 | 1-0 | 128.5 (-110) | 128.5 |  | 0% / 0% | 121 | consensus_gap->over (107-102 fit · 124-100 fwd*) |
| Fri 21:00 | PEPP@MONT | total | over | +4.2 | 1-1 | 138.5 (-115) | 138.5 | 138.5 ($500) | 0% / 0% | 212 | consensus_gap->over (107-102 fit · 124-100 fwd*); pin_move->under (202-195 fit · 302-305 fwd*) |
| Fri 21:00 | WEB@UCSB | total | over | +4.2 | 2-0 | 148.5 (-115) | 147.5 |  | 0% / 0% | 171 | follow_move->over (301-305 fit · 451-432 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*) |
| Fri 16:30 | CSU@NEV | total | over | +2.4 | 4-0 | 149.5 (-115) | 149.5 | 150 ($500) | 82% / 92% | 388 | money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->over (328-345 fit · 489-487 fwd*); money_moving->over (323-353 fit · 490-493 fwd*); pin_value->over (181-161 fit · 287-244 fwd*) |
| Fri 17:00 | USI@VAN | spread | home | +1 | 2-0 | -38.5 (-110) | -38.5 | -39 ($1,000) | 0% / 0% | 186 | consensus_gap->home (86-75 fit · 89-75 fwd*); pin_value->home (163-150 fit · 245-218 fwd*) |
| Fri 19:00 | DAV@DRKE | spread | home | +1 | 1-0 | 4.5 (-120) | 4.5 |  | 0% / 0% | 287 | consensus_gap->home (86-75 fit · 89-75 fwd*) |
| Fri 20:00 | BEL@BRAD | spread | home | +1 | 2-0 | 3.5 (-120) | 3.5 | 2.5 ($1,000) | 0% / 0% | 343 | consensus_gap->home (86-75 fit · 89-75 fwd*); pin_value->home (163-150 fit · 245-218 fwd*) |
| Fri 20:30 | ALST@AFA | spread | home | +1 | 1-0 | -8.5 (-120) | -8.5 |  | 0% / 0% | 126 | consensus_gap->home (86-75 fit · 89-75 fwd*) |
| Fri 21:00 | PEPP@MONT | spread | home | +1 | 2-1 | 4.5 (-120) | 3.5 | 4 ($1,000) | 0% / 0% | 212 | follow_move->away (250-266 fit · 368-351 fwd*); consensus_gap->home (86-75 fit · 89-75 fwd*); pin_value->home (163-150 fit · 245-218 fwd*) |
| Fri 21:30 | ISU@MOSU | spread | home | +1 | 3-0 | 31.5 (-120) | 31.5 | 30.5 ($1,000) | 0% / 0% | 287 | consensus_gap->home (86-75 fit · 89-75 fwd*); pin_value->home (163-150 fit · 245-218 fwd*); pin_move->home (195-216 fit · 297-283 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 12:00 | CHAR@UIC | moneyline | away **SPLIT** | +0 | 3-2 | 102 (+102) | -100 |  | 24% / 52% | 504 | follow_move->home (321-205 fit · 427-445 fwd*); money_level->away (423-160 fit · 654-289 fwd*); sharp_gap->away (206-331 fit · 372-495 fwd*); money_moving->away (214-321 fit · 380-486 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 14:00 | L-IL@FAU | moneyline | home **SPLIT** | +0 | 3-3 | 114 (+114) | 108 |  | 20% / 29% | 368 | money_delta->home (50-169 fit · 100-223 fwd*); follow_move->away (321-205 fit · 427-445 fwd*); money_level->away (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 16:30 | CSU@NEV | moneyline | home **SPLIT** | +0 | 3-3 | -192 (-192) | -188 | -206 ($1,000) | 92% / 82% | 388 | follow_move->home (321-205 fit · 427-445 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->away (206-331 fit · 372-495 fwd*); money_moving->away (214-321 fit · 380-486 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*); pin_rlm->away (39-77 fit · 59-150 fwd*) |
| Fri 17:30 | MIZZ@IND | spread | away **SPLIT** | +0 | 4-2 | 9.5 (-110) | 10.5 | 9 ($1,000) | 40% / 47% | 656 | follow_move->away (250-266 fit · 368-351 fwd*); money_level->home (320-335 fit · 468-439 fwd*); sharp_gap->away (329-318 fit · 441-452 fwd*); money_moving->away (326-321 fit · 445-448 fwd*); pin_value->away (163-150 fit · 245-218 fwd*); pin_move->home (195-216 fit · 297-283 fwd*) |
| Fri 18:00 | GC@FLA | total | over **SPLIT** | +0 | 3-2 | 149.5 (-105) | 151.5 | 149.5 ($500) | 77% / 91% | 560 | follow_move->under (301-305 fit · 451-432 fwd*); rlm_quiet->under (88-108 fit · 194-193 fwd*); money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->over (328-345 fit · 489-487 fwd*); money_moving->over (323-353 fit · 490-493 fwd*) |
| Fri 18:00 | GC@FLA | moneyline | home **SPLIT** | +0 | 3-2 | -650 (-650) | -820 | -612 ($1,000) | 98% / 100% | 560 | follow_move->away (321-205 fit · 427-445 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*) |
| Fri 19:00 | GAST@PITT | moneyline | away **SPLIT** | +0 | 3-3 | 1400 (+1400) | 1400 |  | 1% / 0% | 217 | follow_move->away (321-205 fit · 427-445 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 19:00 | DAV@DRKE | moneyline | home **SPLIT** | +0 | 5-2 | 146 (+146) | 158 |  | 11% / 14% | 287 | follow_move->home (321-205 fit · 427-445 fwd*); rlm_ratio->home (39-80 fit · 78-193 fwd*); rlm_quiet->home (54-110 fit · 118-295 fwd*); money_level->away (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 19:00 | CAMP@ECU | moneyline | home **SPLIT** | +0 | 4-2 | -111 (-111) | -118 | -109 ($1,000) | 71% / 76% | 201 | follow_move->away (321-205 fit · 427-445 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 19:00 | SIUE@VALP | moneyline | away **SPLIT** | +0 | 6-2 | 610 (+610) | 640 | 630 ($1,000) | 4% / 6% | 141 | follow_move->away (321-205 fit · 427-445 fwd*); rlm_ratio->away (39-80 fit · 78-193 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->away (206-331 fit · 372-495 fwd*); money_moving->away (214-321 fit · 380-486 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*); pin_rlm->away (39-77 fit · 59-150 fwd*) |
| Fri 19:00 | UNCO@COFC | moneyline | home **SPLIT** | +0 | 2-2 | -800 (-800) | -800 |  | 97% / 91% | 196 | money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->away (206-331 fit · 372-495 fwd*); money_moving->away (214-321 fit · 380-486 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 20:00 | UALR@KSU | moneyline | away **SPLIT** | +0 | 3-3 | 760 (+760) | 810 |  | 1% / 0% | 131 | follow_move->away (321-205 fit · 427-445 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 20:00 | UTU@UCRV | moneyline | home **SPLIT** | +0 | 3-2 | -176 (-176) | -220 |  | 83% / 99% | 368 | follow_move->away (321-205 fit · 427-445 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*) |
| Fri 22:00 | IONA@SMC | total | over **SPLIT** | +0 | 2-2 | 144.5 (-110) | 143.5 |  | 99% / 98% | 196 | follow_move->over (301-305 fit · 451-432 fwd*); money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->under (328-345 fit · 489-487 fwd*); money_moving->under (323-353 fit · 490-493 fwd*) |
| Fri 18:00 | GC@FLA | spread | home **SPLIT** | -0.2 | 3-2 | -10.5 (-120) | -11.5 | -10.5 ($1,000) | 88% / 89% | 560 | follow_move->away (250-266 fit · 368-351 fwd*); rlm_quiet->away (47-47 fit · 91-84 fwd*); money_level->home (320-335 fit · 468-439 fwd*); sharp_gap->home (329-318 fit · 441-452 fwd*); money_moving->home (326-321 fit · 445-448 fwd*) |
| Fri 20:00 | BEL@BRAD | total | under **SPLIT** | -0.2 | 6-4 | 129.5 (-105) | 130.5 | 130.5 ($500) | 7% / 22% | 343 | money_delta->under (147-135 fit · 196-167 fwd*); follow_move->under (301-305 fit · 451-432 fwd*); rlm_ratio->under (122-104 fit · 166-142 fwd*); rlm_quiet->under (88-108 fit · 194-193 fwd*); money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->under (328-345 fit · 489-487 fwd*); money_moving->under (323-353 fit · 490-493 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*); pin_value->over (181-161 fit · 287-244 fwd*); pin_move->over (202-195 fit · 302-305 fwd*) |
| Fri 19:00 | WM@RICH | spread | away **SPLIT** | -1 | 2-2 | 5.5 (-102) | 6.5 | 6 ($1,000) | 0% / 0% | 232 | follow_move->away (250-266 fit · 368-351 fwd*); consensus_gap->home (86-75 fit · 89-75 fwd*); pin_value->home (163-150 fit · 245-218 fwd*); pin_move->away (195-216 fit · 297-283 fwd*) |
| Fri 19:00 | DAV@DRKE | total | under **SPLIT** | -4.2 | 2-2 | 136.5 (-110) | 137.5 |  | 4% / 4% | 287 | follow_move->under (301-305 fit · 451-432 fwd*); rlm_quiet->under (88-108 fit · 194-193 fwd*); money_level->over (358-329 fit · 502-522 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*) |
| Fri 12:00 | CHAR@UIC | total | under | +0 | 2-1 | 141.5 (-105) | 141.5 |  | 5% / 6% | 504 | money_level->over (358-329 fit · 502-522 fwd*); sharp_gap->under (328-345 fit · 489-487 fwd*); money_moving->under (323-353 fit · 490-493 fwd*) |
| Fri 16:30 | CSU@NEV | spread | home | +0 | 1-0 | -4.5 (-110) | -4.5 | -5 ($1,000) | 0% / 0% | 388 | pin_value->home (163-150 fit · 245-218 fwd*) |
| Fri 17:30 | MIZZ@IND | moneyline | away | +0 | 6-1 | 350 (+350) | 440 | 345 ($1,000) | 4% / 6% | 656 | money_delta->away (50-169 fit · 100-223 fwd*); follow_move->away (321-205 fit · 427-445 fwd*); rlm_ratio->away (39-80 fit · 78-193 fwd*); rlm_quiet->away (54-110 fit · 118-295 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->away (206-331 fit · 372-495 fwd*); money_moving->away (214-321 fit · 380-486 fwd*) |
| Fri 18:30 | BING@NIAG | moneyline | home | +0 | 2-0 | -137 (-137) | -134 |  | 0% / 0% | 116 | follow_move->home (321-205 fit · 427-445 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 18:31 | NHC@STON | spread | home | +0 | 1-0 | -15.5 (-110) | -14.5 |  | 0% / 0% | 121 | follow_move->home (250-266 fit · 368-351 fwd*) |
| Fri 18:31 | NHC@STON | moneyline | home | +0 | 1-1 | -2000 (-2000) | -1600 |  | 0% / 0% | 121 | follow_move->home (321-205 fit · 427-445 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 19:00 | GAST@PITT | total | under | +0 | 2-0 | 148.5 (-105) | 150.5 | 148.5 ($500) | 0% / 0% | 217 | follow_move->under (301-305 fit · 451-432 fwd*); pin_move->under (202-195 fit · 302-305 fwd*) |
| Fri 19:00 | CAMP@ECU | spread | away | +0 | 1-0 | 1.5 (-122) | 1.5 | 1 ($1,000) | 0% / 0% | 201 | pin_value->away (163-150 fit · 245-218 fwd*) |
| Fri 19:00 | SIUE@VALP | spread | away | +0 | 1-0 | 12.5 (-110) | 12.5 | 12.5 ($1,000) | 0% / 0% | 141 | pin_move->away (195-216 fit · 297-283 fwd*) |
| Fri 19:00 | SIUE@VALP | total | under | +0 | 2-1 | 138.5 (-110) | 139.5 | 138.5 ($500) | 1% / 1% | 141 | follow_move->under (301-305 fit · 451-432 fwd*); rlm_quiet->under (88-108 fit · 194-193 fwd*); money_level->over (358-329 fit · 502-522 fwd*) |
| Fri 19:00 | UNCO@COFC | total | over | +0 | 1-0 | 162.5 (-110) | 159.5 |  | 0% / 0% | 196 | follow_move->over (301-305 fit · 451-432 fwd*) |
| Fri 19:00 | SDST@EKY | total | over | +0 | 1-0 | 150.5 (-115) | 149.5 | 150.5 ($500) | 0% / 0% | 191 | follow_move->over (301-305 fit · 451-432 fwd*) |
| Fri 19:00 | SDST@EKY | moneyline | away | +0 | 3-0 | -150 (-150) | -150 | -170 ($1,000) | 0% / 0% | 191 | follow_move->away (321-205 fit · 427-445 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*); pin_value->away (18-55 fit · 24-53 fwd*) |
| Fri 19:00 | FDU@L-MD | moneyline | away | +0 | 1-0 | -150 (-150) | -148 |  | 0% / 0% | 141 | follow_move->away (321-205 fit · 427-445 fwd*) |
| Fri 19:00 | LMC@SPC | spread | home | +0 | 1-0 | -5.5 (-105) | -3.5 |  | 0% / 0% | 121 | follow_move->home (250-266 fit · 368-351 fwd*) |
| Fri 19:00 | LMC@SPC | total | under | +0 | 1-0 | 130.5 (-105) | 131.5 |  | 0% / 0% | 121 | follow_move->under (301-305 fit · 451-432 fwd*) |
| Fri 19:00 | LMC@SPC | moneyline | home | +0 | 2-0 | -215 (-215) | -210 |  | 0% / 0% | 121 | follow_move->home (321-205 fit · 427-445 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 19:30 | MVSU@TULN | spread | home | +0 | 1-0 | -15.5 (-120) | -14.5 |  | 0% / 0% | 126 | follow_move->home (250-266 fit · 368-351 fwd*) |
| Fri 19:30 | MVSU@TULN | moneyline | away | +0 | 1-0 | 1060 (+1060) | 850 |  | 0% / 0% | 126 | consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 19:30 | SCST@WICH | spread | home | +0 | 1-0 | -26.5 (-120) | -25.5 |  | 0% / 0% | 111 | follow_move->home (250-266 fit · 368-351 fwd*) |
| Fri 19:30 | SCST@WICH | moneyline | home | +0 | 1-1 | -20000 (-20000) | -10000 |  | 0% / 0% | 111 | follow_move->home (321-205 fit · 427-445 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 20:00 | HP@LSU | spread | away | +0 | 1-0 | 8.5 (-102) | 9.5 |  | 0% / 0% | 691 | follow_move->away (250-266 fit · 368-351 fwd*) |
| Fri 20:00 | HP@LSU | moneyline | home | +0 | 4-1 | -430 (-430) | -415 |  | 97% / 98% | 691 | follow_move->home (321-205 fit · 427-445 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 20:00 | UNI@SIU | spread | away | +0 | 1-1 | 7.5 (-102) | 8.5 | 8 ($1,000) | 0% / 0% | 186 | follow_move->away (250-266 fit · 368-351 fwd*); pin_value->home (163-150 fit · 245-218 fwd*) |
| Fri 20:00 | UNI@SIU | moneyline | home | +0 | 5-0 | -345 (-345) | -310 | -360 ($1,000) | 98% / 99% | 186 | follow_move->home (321-205 fit · 427-445 fwd*); money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 20:30 | ALST@AFA | total | over | +0 | 1-0 | 156.5 (-110) | 153.5 |  | 0% / 0% | 126 | follow_move->over (301-305 fit · 451-432 fwd*) |
| Fri 20:30 | ALST@AFA | moneyline | away | +0 | 1-1 | 320 (+320) | 350 |  | 0% / 0% | 126 | follow_move->away (321-205 fit · 427-445 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 21:00 | PEPP@MONT | moneyline | away | +0 | 1-1 | -176 (-176) | -160 | -168 ($1,000) | 0% / 0% | 212 | follow_move->away (321-205 fit · 427-445 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 21:00 | WEB@UCSB | moneyline | home | +0 | 3-1 | -4000 (-4000) | -4000 |  | 99% / 100% | 171 | money_level->home (423-160 fit · 654-289 fwd*); sharp_gap->home (206-331 fit · 372-495 fwd*); money_moving->home (214-321 fit · 380-486 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 22:00 | SJSU@STAN | moneyline | away | +0 | 4-0 | 500 (+500) | 500 | 523 ($1,000) | 4% / 72% | 171 | money_level->away (423-160 fit · 654-289 fwd*); sharp_gap->away (206-331 fit · 372-495 fwd*); money_moving->away (214-321 fit · 380-486 fwd*); pin_rlm->away (39-77 fit · 59-150 fwd*) |
| Fri 22:00 | IONA@SMC | spread | away | +0 | 1-0 | 21.5 (-110) | 23.5 |  | 0% / 0% | 196 | follow_move->away (250-266 fit · 368-351 fwd*) |
| Fri 22:00 | IONA@SMC | moneyline | away | +0 | 1-1 | 2000 (+2000) | 2200 |  | 0% / 0% | 196 | follow_move->away (321-205 fit · 427-445 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 22:00 | UNM@UCI | total | over | +0 | 1-0 | 152.5 (-110) | 151.5 |  | 0% / 0% | 454 | follow_move->over (301-305 fit · 451-432 fwd*) |
| Fri 22:00 | UNM@UCI | moneyline | home | +0 | 1-1 | 146 (+146) | 168 |  | 0% / 0% | 454 | follow_move->home (321-205 fit · 427-445 fwd*); consensus_gap->away (141-279 fit · 262-204 fwd*) |
| Fri 23:00 | SOU@PAC | spread | away | +0 | 1-0 | 13.5 (-102) | 14.5 |  | 0% / 0% | 100 | follow_move->away (250-266 fit · 368-351 fwd*) |
| Fri 23:00 | SOU@PAC | moneyline | away | +0 | 1-1 | 760 (+760) | 850 |  | 0% / 0% | 100 | follow_move->away (321-205 fit · 427-445 fwd*); consensus_gap->home (141-279 fit · 262-204 fwd*) |
| Fri 19:00 | FDU@L-MD | spread | away | -1 | 1-1 | -3.5 (-102) | -2.5 |  | 0% / 0% | 141 | follow_move->away (250-266 fit · 368-351 fwd*); consensus_gap->home (86-75 fit · 89-75 fwd*) |
| Fri 20:00 | UTU@UCRV | spread | away | -1 | 1-1 | 3.5 (-102) | 5.5 |  | 0% / 0% | 368 | follow_move->away (250-266 fit · 368-351 fwd*); consensus_gap->home (86-75 fit · 89-75 fwd*) |
| Fri 19:30 | SCST@WICH | total | over | -4.2 | 1-1 | 147.5 (-115) | 146.5 |  | 0% / 0% | 111 | follow_move->over (301-305 fit · 451-432 fwd*); consensus_gap->under (107-102 fit · 124-100 fwd*) |
| Fri 23:00 | SOU@PAC | total | under | -4.2 | 1-1 | 143.5 (-110) | 146.5 |  | 0% / 0% | 100 | follow_move->under (301-305 fit · 451-432 fwd*); consensus_gap->over (107-102 fit · 124-100 fwd*) |

