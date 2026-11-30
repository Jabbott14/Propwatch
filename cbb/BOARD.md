# CBB board

Generated 2026-11-30 02:58 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| FanDuel moved vs public | SEMO@WICH | total | under | FanDuel | 151.5 -> 149.5 |  | 149.5 | 36% | 1.31 | 200-225 fit · 141-199 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 18:30 | RID@CONN | total | under **SPLIT** | +1.4 | 3-3 | 137.5 (-110) | 138.5 |  | 23% / 16% | 151 | money_delta->under (145-132 fit · 89-77 fwd*); follow_move->under (296-297 fit · 204-212 fwd*); rlm_quiet->under (85-102 fit · 103-120 fwd*); money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->over (321-339 fit · 219-214 fwd*); money_moving->over (317-346 fit · 224-215 fwd*) |
| Mon 20:00 | CHS@EVAN | moneyline | away **SPLIT** | +1.2 | 3-2 | 255 (+255) | 320 |  | 4% / 2% | 106 | follow_move->away (313-205 fit · 186-215 fwd*); rlm_quiet->away (52-110 fit · 65-140 fwd*); money_level->home (416-157 fit · 283-146 fwd*); sharp_gap->home (201-326 fit · 155-236 fwd*); money_moving->away (209-316 fit · 163-226 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 19:30 | SEMO@WICH | total | under **SPLIT** | -14.8 | 4-2 | 149.5 (-105) | 151.5 |  | 36% / 47% | 121 | follow_move->under (296-297 fit · 204-212 fwd*); rlm_ratio->under (122-102 fit · 80-80 fwd*); money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->under (321-339 fit · 219-214 fwd*); money_moving->under (317-346 fit · 224-215 fwd*); consensus_gap->over (105-101 fit · 57-43 fwd*) |
| Mon 20:00 | LINW@MOSU | total | over **SPLIT** | -19 | 4-2 | 141.5 (-110) | 140.5 | 141 ($500) | 82% / 88% | 136 | follow_move->over (296-297 fit · 204-212 fwd*); money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->over (321-339 fit · 219-214 fwd*); money_moving->over (317-346 fit · 224-215 fwd*); consensus_gap->under (105-101 fit · 57-43 fwd*); pin_value->under (178-158 fit · 125-118 fwd*) |
| Mon 20:00 | LINW@MOSU | moneyline | home **SPLIT** | -30.6 | 3-2 | -335 (-335) | -410 | -334 ($1,000) | 98% / 100% | 131 | follow_move->away (313-205 fit · 186-215 fwd*); rlm_quiet->away (52-110 fit · 65-140 fwd*); money_level->home (416-157 fit · 283-146 fwd*); sharp_gap->home (201-326 fit · 155-236 fwd*); money_moving->home (209-316 fit · 163-226 fwd*) |
| Mon 20:00 | WIU@HCU | moneyline | home **SPLIT** | -30.6 | 3-2 | -1050 (-1050) | -1200 |  | 96% / 100% | 80 | follow_move->away (313-205 fit · 186-215 fwd*); rlm_quiet->away (52-110 fit · 65-140 fwd*); money_level->home (416-157 fit · 283-146 fwd*); sharp_gap->home (201-326 fit · 155-236 fwd*); money_moving->home (209-316 fit · 163-226 fwd*) |
| Mon 19:00 | BING@FDU | spread | home | -2.6 | 1-0 | -3.5 (-110) | -1.5 |  | 0% / 0% | 85 | follow_move->home (247-261 fit · 164-159 fwd*) |
| Mon 20:00 | LINW@MOSU | spread | away | -2.6 | 1-0 | 7.5 (-105) | 8.5 | 7.5 ($1,000) | 0% / 0% | 121 | follow_move->away (247-261 fit · 164-159 fwd*) |
| Mon 20:00 | WSU@MURR | spread | home | -2.6 | 1-0 | -10.5 (-115) | -9.5 |  | 0% / 0% | 131 | follow_move->home (247-261 fit · 164-159 fwd*) |
| Mon 20:00 | WIU@HCU | spread | away | -2.6 | 1-0 | 13.5 (-114) | 14.5 |  | 0% / 0% | 75 | follow_move->away (247-261 fit · 164-159 fwd*) |
| Mon 21:00 | MONT@ASU | spread | home | -2.6 | 1-0 | -23.5 (-110) | -22.5 | -23.5 ($500) | 0% / 0% | 131 | follow_move->home (247-261 fit · 164-159 fwd*) |
| Mon 19:00 | BING@FDU | total | over | -5.8 | 1-0 | 137.5 (-104) | 136.5 |  | 0% / 0% | 85 | follow_move->over (296-297 fit · 204-212 fwd*) |
| Mon 19:00 | FAMU@KENN | total | over | -5.8 | 1-0 | 155.5 (-110) | 154.5 |  | 0% / 0% | 116 | follow_move->over (296-297 fit · 204-212 fwd*) |
| Mon 20:00 | MTST@SDAK | total | over | -9 | 3-0 | 146.5 (-115) | 146.5 | 146.5 ($500) | 66% / 73% | 282 | money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->over (321-339 fit · 219-214 fwd*); money_moving->over (317-346 fit · 224-215 fwd*) |
| Mon 21:00 | MONT@ASU | total | over | -13.5 | 4-1 | 141.5 (-106) | 141.5 | 142 ($250) | 74% / 80% | 171 | money_delta->under (145-132 fit · 89-77 fwd*); money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->over (321-339 fit · 219-214 fwd*); money_moving->over (317-346 fit · 224-215 fwd*); pin_value->over (178-158 fit · 125-118 fwd*) |
| Mon 20:00 | CHS@EVAN | total | over | -14.8 | 4-0 | 133.5 (-110) | 132.5 |  | 79% / 83% | 106 | follow_move->over (296-297 fit · 204-212 fwd*); money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->over (321-339 fit · 219-214 fwd*); money_moving->over (317-346 fit · 224-215 fwd*) |
| Mon 20:00 | WIU@HCU | total | over | -14.8 | 4-0 | 137.5 (-110) | 135.5 |  | 83% / 90% | 80 | follow_move->over (296-297 fit · 204-212 fwd*); money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->over (321-339 fit · 219-214 fwd*); money_moving->over (317-346 fit · 224-215 fwd*) |
| Mon 19:00 | BING@FDU | moneyline | home | -18.5 | 3-1 | -160 (-160) | -155 |  | 70% / 95% | 95 | follow_move->home (313-205 fit · 186-215 fwd*); money_level->home (416-157 fit · 283-146 fwd*); sharp_gap->home (201-326 fit · 155-236 fwd*); money_moving->away (209-316 fit · 163-226 fwd*) |
| Mon 20:00 | WSU@MURR | total | over | -21.1 | 4-1 | 157.5 (-105) | 156.5 |  | 64% / 70% | 196 | follow_move->over (296-297 fit · 204-212 fwd*); money_level->over (351-321 fit · 232-225 fwd*); sharp_gap->over (321-339 fit · 219-214 fwd*); money_moving->over (317-346 fit · 224-215 fwd*); consensus_gap->under (105-101 fit · 57-43 fwd*) |
| Mon 19:30 | SEMO@WICH | moneyline | away | -25.8 | 2-1 | 1400 (+1400) | 1400 |  | 5% / 15% | 121 | money_level->home (416-157 fit · 283-146 fwd*); sharp_gap->away (201-326 fit · 155-236 fwd*); money_moving->away (209-316 fit · 163-226 fwd*) |
| Mon 21:00 | MONT@ASU | moneyline | home | -38.8 | 3-0 | -8000 (-8000) | -8000 |  | 97% / 100% | 131 | money_level->home (416-157 fit · 283-146 fwd*); sharp_gap->home (201-326 fit · 155-236 fwd*); money_moving->home (209-316 fit · 163-226 fwd*) |
| Mon 20:00 | MTST@SDAK | moneyline | away | -46.4 | 4-1 | -205 (-205) | -205 | -185 ($1,000) | 72% / 77% | 282 | money_level->away (416-157 fit · 283-146 fwd*); sharp_gap->away (201-326 fit · 155-236 fwd*); money_moving->away (209-316 fit · 163-226 fwd*); consensus_gap->away (140-272 fit · 115-89 fwd*); pin_value->home (18-54 fit · 14-20 fwd*) |
| Mon 20:00 | WSU@MURR | moneyline | home | -47.9 | 4-0 | -610 (-610) | -500 |  | 96% / 99% | 196 | follow_move->home (313-205 fit · 186-215 fwd*); money_level->home (416-157 fit · 283-146 fwd*); sharp_gap->home (201-326 fit · 155-236 fwd*); money_moving->home (209-316 fit · 163-226 fwd*) |

