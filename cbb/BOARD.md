# CBB board

Generated 2026-12-10 03:44 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| FanDuel moved vs public | AFA@PEAY | total | over | FanDuel | 164.5 -> 165.5 | — | 165.5 | 18% | 3.5 | 203-228 fit · 253-334 fwd |
| FanDuel moved vs public | LBSU@ILST | total | under | FanDuel | 141.5 -> 140.5 |  | 140.5 | 15% | 2.87 | 203-228 fit · 253-334 fwd |
| FanDuel moved vs public | USM@MCN | moneyline | away | FanDuel | 810 -> 480 |  | 480 | 2% | 3.5 | 203-228 fit · 253-334 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:00 | AFA@PEAY | moneyline | home **SPLIT** | +6.7 | 3-2 | -295 (-295) | -255 | -338 ($500) | 96% / 90% | 212 | follow_move->home (321-205 fit · 359-391 fwd*); money_level->home (423-160 fit · 550-260 fwd*); sharp_gap->away (206-331 fit · 307-434 fwd*); money_moving->away (214-321 fit · 314-424 fwd*); pin_move->home (104-106 fit · 175-178 fwd*) |
| Thu 20:00 | AFA@PEAY | total | over **SPLIT** | +4.5 | 6-2 | 165.5 (-110) | 164.5 | 164.5 ($250) | 18% / 63% | 212 | money_delta->over (147-135 fit · 174-142 fwd*); follow_move->over (301-305 fit · 374-374 fwd*); rlm_ratio->over (122-104 fit · 142-123 fwd*); money_level->over (358-329 fit · 423-445 fwd*); sharp_gap->over (328-345 fit · 412-415 fwd*); money_moving->over (323-353 fit · 417-417 fwd*); consensus_gap->under (107-102 fit · 102-84 fwd*); pin_value->under (181-161 fit · 231-210 fwd*) |
| Thu 16:00 | LAM@PORT | total | under **SPLIT** | +3.3 | 4-2 | 162.5 (-110) | 160.5 |  | 67% / 68% | 257 | follow_move->over (301-305 fit · 374-374 fwd*); rlm_quiet->over (88-108 fit · 170-175 fwd*); money_level->under (358-329 fit · 423-445 fwd*); sharp_gap->under (328-345 fit · 412-415 fwd*); money_moving->under (323-353 fit · 417-417 fwd*); consensus_gap->under (107-102 fit · 102-84 fwd*) |
| Thu 19:00 | WM@DEL | moneyline | away | +6.7 | 3-0 | -122 (-122) | -108 | -140 ($500) | 0% / 0% | 262 | follow_move->away (321-205 fit · 359-391 fwd*); pin_value->away (18-55 fit · 22-44 fwd*); pin_move->away (104-106 fit · 175-178 fwd*) |
| Thu 21:00 | CSF@IDST | total | over | +5.2 | 6-1 | 166.5 (-115) | 164.5 | 167 ($250) | 18% / 20% | 171 | money_delta->over (147-135 fit · 174-142 fwd*); follow_move->over (301-305 fit · 374-374 fwd*); rlm_quiet->over (88-108 fit · 170-175 fwd*); money_level->under (358-329 fit · 423-445 fwd*); sharp_gap->over (328-345 fit · 412-415 fwd*); money_moving->over (323-353 fit · 417-417 fwd*); pin_value->over (181-161 fit · 231-210 fwd*) |
| Thu 19:00 | ISU@IOWA | total | over | +3.3 | 2-0 | 132.5 (-115) | 132.5 | 133 ($250) | 0% / 0% | 459 | consensus_gap->over (107-102 fit · 102-84 fwd*); pin_value->over (181-161 fit · 231-210 fwd*) |
| Thu 19:00 | LBSU@ILST | total | under | +2.6 | 5-1 | 140.5 (-114) | 141.5 | 140.5 ($250) | 15% / 43% | 161 | follow_move->under (301-305 fit · 374-374 fwd*); rlm_ratio->under (122-104 fit · 142-123 fwd*); rlm_quiet->under (88-108 fit · 170-175 fwd*); money_level->over (358-329 fit · 423-445 fwd*); sharp_gap->under (328-345 fit · 412-415 fwd*); money_moving->under (323-353 fit · 417-417 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 19:00 | LBSU@ILST | moneyline | away **SPLIT** | +0 | 3-2 | 810 (+810) | 720 | 855 ($500) | 2% / 10% | 161 | follow_move->home (321-205 fit · 359-391 fwd*); money_level->home (423-160 fit · 550-260 fwd*); sharp_gap->away (206-331 fit · 307-434 fwd*); money_moving->away (214-321 fit · 314-424 fwd*); consensus_gap->away (141-279 fit · 230-175 fwd*) |
| Thu 19:30 | USM@MCN | moneyline | away **SPLIT** | +0 | 6-2 | 480 (+480) | 810 |  | 2% / 7% | 171 | money_delta->away (50-169 fit · 89-194 fwd*); follow_move->away (321-205 fit · 359-391 fwd*); rlm_ratio->away (39-80 fit · 71-175 fwd*); rlm_quiet->away (54-110 fit · 105-255 fwd*); money_level->home (423-160 fit · 550-260 fwd*); sharp_gap->away (206-331 fit · 307-434 fwd*); money_moving->away (214-321 fit · 314-424 fwd*); consensus_gap->home (141-279 fit · 230-175 fwd*) |
| Thu 22:00 | SELA@CAL | moneyline | home **SPLIT** | +0 | 3-2 | -4000 (-4000) | -3500 |  | 98% / 97% | 95 | follow_move->home (321-205 fit · 359-391 fwd*); money_level->home (423-160 fit · 550-260 fwd*); sharp_gap->away (206-331 fit · 307-434 fwd*); money_moving->away (214-321 fit · 314-424 fwd*); consensus_gap->home (141-279 fit · 230-175 fwd*) |
| Thu 16:00 | LAM@PORT | spread | home | +0 | 1-0 | -1.5 (-100) | 1.5 |  | 0% / 0% | 257 | follow_move->home (250-266 fit · 308-300 fwd*) |
| Thu 16:00 | LAM@PORT | moneyline | home | +0 | 3-0 | -110 (-110) | -110 |  | 79% / 94% | 257 | money_level->home (423-160 fit · 550-260 fwd*); sharp_gap->home (206-331 fit · 307-434 fwd*); money_moving->home (214-321 fit · 314-424 fwd*) |
| Thu 19:00 | ISU@IOWA | moneyline | home | +0 | 2-1 | 104 (+104) | 104 | 103 ($500) | 31% / 34% | 459 | money_level->away (423-160 fit · 550-260 fwd*); sharp_gap->home (206-331 fit · 307-434 fwd*); money_moving->home (214-321 fit · 314-424 fwd*) |
| Thu 19:00 | WM@DEL | spread | away | +0 | 2-0 | -1.5 (-110) | 1.5 | -2 ($500) | 0% / 0% | 262 | follow_move->away (250-266 fit · 308-300 fwd*); pin_value->away (163-150 fit · 208-189 fwd*) |
| Thu 19:00 | WM@DEL | total | under | +0 | 1-0 | 155.5 (-114) | 155.5 | 155 ($250) | 0% / 0% | 227 | pin_value->under (181-161 fit · 231-210 fwd*) |
| Thu 19:00 | LBSU@ILST | spread | home | +0 | 1-0 | -14.5 (-110) | -13.5 | -14.5 ($500) | 0% / 0% | 161 | follow_move->home (250-266 fit · 308-300 fwd*) |
| Thu 19:00 | MSM@COPP | moneyline | home | +0 | 1-1 | -108 (-108) | 105 |  | 0% / 0% | 161 | follow_move->home (321-205 fit · 359-391 fwd*); consensus_gap->away (141-279 fit · 230-175 fwd*) |
| Thu 19:00 | BRY@FOR | moneyline | home | +0 | 1-0 | -1000 (-1000) | -1000 |  | 0% / 0% | 111 | consensus_gap->home (141-279 fit · 230-175 fwd*) |
| Thu 19:00 | UMES@VT | spread | away | +0 | 1-1 | 35.5 (-104) | 36.5 |  | 0% / 0% | 85 | follow_move->away (250-266 fit · 308-300 fwd*); consensus_gap->home (86-75 fit · 75-69 fwd*) |
| Thu 19:00 | UVM@MRMK | total | under | +0 | 1-0 | 126.5 (-110) | 127.5 |  | 0% / 0% | 136 | follow_move->under (301-305 fit · 374-374 fwd*) |
| Thu 19:00 | UVM@MRMK | moneyline | away | +0 | 2-0 | 155 (+155) | 165 |  | 0% / 0% | 136 | follow_move->away (321-205 fit · 359-391 fwd*); consensus_gap->away (141-279 fit · 230-175 fwd*) |
| Thu 19:30 | USM@MCN | spread | away | +0 | 1-0 | 11.5 (-115) | 14.5 |  | 0% / 0% | 171 | follow_move->away (250-266 fit · 308-300 fwd*) |
| Thu 19:30 | USM@MCN | total | under | +0 | 1-0 | 152.5 (-105) | 154.5 |  | 0% / 0% | 171 | follow_move->under (301-305 fit · 374-374 fwd*) |
| Thu 20:00 | AFA@PEAY | spread | home | +0 | 2-0 | -6.5 (-120) | -6.5 | -7.5 ($500) | 0% / 0% | 191 | pin_value->home (163-150 fit · 208-189 fwd*); pin_move->home (195-216 fit · 248-238 fwd*) |
| Thu 20:00 | NICH@RICE | moneyline | home | +0 | 5-0 | -710 (-710) | -690 |  | 98% / 100% | 141 | follow_move->home (321-205 fit · 359-391 fwd*); money_level->home (423-160 fit · 550-260 fwd*); sharp_gap->home (206-331 fit · 307-434 fwd*); money_moving->home (214-321 fit · 314-424 fwd*); consensus_gap->home (141-279 fit · 230-175 fwd*) |
| Thu 20:00 | L-IL@HOW | spread | away | +0 | 1-1 | -2.5 (-100) | -1.5 |  | 0% / 0% | 176 | follow_move->away (250-266 fit · 308-300 fwd*); consensus_gap->home (86-75 fit · 75-69 fwd*) |
| Thu 20:00 | L-IL@HOW | total | over | +0 | 1-0 | 145.5 (-110) | 142.5 |  | 0% / 0% | 176 | follow_move->over (301-305 fit · 374-374 fwd*) |
| Thu 20:00 | L-IL@HOW | moneyline | home | +0 | 1-1 | 104 (+104) | 108 |  | 0% / 0% | 176 | follow_move->home (321-205 fit · 359-391 fwd*); consensus_gap->away (141-279 fit · 230-175 fwd*) |
| Thu 20:00 | UNCA@UST | moneyline | away | +0 | 1-1 | 530 (+530) | 550 |  | 0% / 0% | 121 | follow_move->away (321-205 fit · 359-391 fwd*); consensus_gap->home (141-279 fit · 230-175 fwd*) |
| Thu 21:00 | CSF@IDST | spread | home | +0 | 1-0 | 2.5 (-120) | 2.5 | 2 ($500) | 0% / 0% | 171 | pin_value->home (163-150 fit · 208-189 fwd*) |
| Thu 21:00 | CSF@IDST | moneyline | home | +0 | 1-1 | 108 (+108) | 116 | 111 ($500) | 0% / 0% | 171 | follow_move->home (321-205 fit · 359-391 fwd*); consensus_gap->away (141-279 fit · 230-175 fwd*) |
| Thu 22:00 | SELA@CAL | spread | home | +0 | 1-0 | -20.5 (-106) | -18.5 |  | 0% / 0% | 95 | follow_move->home (250-266 fit · 308-300 fwd*) |
| Thu 19:00 | MSM@COPP | total | under | -3.3 | 1-1 | 133.5 (-108) | 135.5 |  | 0% / 0% | 161 | follow_move->under (301-305 fit · 374-374 fwd*); consensus_gap->over (107-102 fit · 102-84 fwd*) |
| Thu 19:00 | BRY@FOR | total | under | -3.3 | 1-1 | 137.5 (-108) | 138.5 |  | 0% / 0% | 111 | follow_move->under (301-305 fit · 374-374 fwd*); consensus_gap->over (107-102 fit · 102-84 fwd*) |

