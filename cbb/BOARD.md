# CBB board

Generated 2026-12-02 03:39 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| FanDuel moved vs public | MINN@MSU | moneyline | away | FanDuel | 425 -> 310 |  | 310 | 1% | 2.0 | 200-225 fit · 152-216 fwd |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 19:00 | DET@PFW | total | under | +7.1 | 1-0 | 155.5 (-110) | 155.5 |  | 0% / 0% | 75 | consensus_gap->under (105-101 fit · 62-46 fwd*) |
| Wed 20:00 | GC@OKST | total | over | +7.1 | 1-0 | 166.5 (-110) | 166.5 |  | 0% / 0% | 141 | consensus_gap->over (105-101 fit · 62-46 fwd*) |
| Wed 20:00 | LT@TXST | total | under | +7.1 | 1-0 | 139.5 (-105) | 139.5 |  | 0% / 0% | 60 | consensus_gap->under (105-101 fit · 62-46 fwd*) |
| Wed 21:00 | PEAY@WYO | total | over | +7.1 | 1-0 | 147.5 (-115) | 147.5 |  | 0% / 0% | 80 | consensus_gap->over (105-101 fit · 62-46 fwd*) |
| Wed 22:00 | PAC@NEV | total | over | +7.1 | 1-0 | 139.5 (-115) | 139.5 |  | 0% / 0% | 55 | consensus_gap->over (105-101 fit · 62-46 fwd*) |
| Wed 20:00 | CARK@HOU | total | over | +1.7 | 2-0 | 142.5 (-115) | 141.5 |  | 0% / 0% | 90 | follow_move->over (296-297 fit · 222-229 fwd*); consensus_gap->over (105-101 fit · 62-46 fwd*) |
| Wed 22:00 | FRES@SCU | total | over | +1.7 | 2-0 | 159.5 (-115) | 158.5 |  | 0% / 0% |  | follow_move->over (296-297 fit · 222-229 fwd*); consensus_gap->over (105-101 fit · 62-46 fwd*) |
| Wed 19:00 | BGSU@KENT | spread | home | +1.4 | 1-0 | -2.5 (-120) | -2.5 |  | 0% / 0% | 70 | consensus_gap->home (85-75 fit · 52-43 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 18:30 | MINN@MSU | moneyline | away **SPLIT** | -32 | 5-2 | 310 (+310) | 425 |  | 1% / 2% | 232 | follow_move->away (313-205 fit · 198-236 fwd*); rlm_ratio->away (37-80 fit · 42-114 fwd*); rlm_quiet->away (52-110 fit · 68-156 fwd*); money_level->home (416-157 fit · 309-156 fwd*); sharp_gap->away (201-326 fit · 168-258 fwd*); money_moving->away (209-316 fit · 176-248 fwd*); consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 22:00 | UNLV@SF | spread | home | -2.3 | 2-0 | -1.5 (-105) | 1.5 |  | 0% / 0% | 166 | follow_move->home (247-261 fit · 176-175 fwd*); consensus_gap->home (85-75 fit · 52-43 fwd*) |
| Wed 11:00 | UMBC@ARMY | spread | away | -3.7 | 1-0 | 3.5 (-115) | 4 |  | 0% / 0% | 111 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 18:30 | MINN@MSU | spread | away | -3.7 | 1-0 | 8.5 (-106) | 10.5 |  | 0% / 0% | 232 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 18:30 | RMU@IUIN | spread | away | -3.7 | 1-0 | 2.5 (-102) | 3.5 |  | 0% / 0% | 121 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 19:00 | BALL@AKR | spread | away | -3.7 | 1-0 | 12.5 (-108) | 13.5 |  | 0% / 0% | 80 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 19:00 | UNCW@MRSH | spread | away | -3.7 | 1-0 | -3.5 (-105) | -1.5 |  | 0% / 0% | 141 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 19:00 | TOL@OHIO | spread | away | -3.7 | 1-0 | 3.5 (-102) | 5.5 |  | 0% / 0% | 100 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 19:00 | BUFF@WMU | spread | away | -3.7 | 1-0 | 8.5 (-114) | 9.5 |  | 0% / 0% | 65 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 19:00 | NKU@OAK | spread | away | -3.7 | 1-0 | 5.5 (-102) | 6.5 |  | 0% / 0% | 75 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 19:00 | VALP@UIC | spread | away | -3.7 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 70 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 19:15 | VAN@ND | spread | home | -3.7 | 1-0 | 6.5 (-110) | 7.5 |  | 0% / 0% | 196 | follow_move->home (247-261 fit · 176-175 fwd*) |
| Wed 19:30 | SAM@UAB | spread | away | -3.7 | 1-0 | 4.5 (-110) | 5.5 |  | 0% / 0% | 60 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 20:00 | GC@OKST | spread | away | -3.7 | 1-0 | 5.5 (-106) | 6.5 |  | 0% / 0% | 141 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 20:00 | ILST@EIU | spread | away | -3.7 | 1-0 | -18.5 (-102) | -17.5 |  | 0% / 0% | 50 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 20:00 | COFC@CHAR | spread | away | -3.7 | 1-0 | 4.5 (-102) | 5.5 |  | 0% / 0% | 65 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 20:30 | OSU@NEB | spread | away | -3.7 | 1-0 | 7.5 (-114) | 8.5 |  | 0% / 0% | 141 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 20:30 | TULN@USM | spread | home | -3.7 | 1-0 | -2.5 (-105) | -1.5 |  | 0% / 0% | 60 | follow_move->home (247-261 fit · 176-175 fwd*) |
| Wed 21:00 | PEAY@WYO | spread | away | -3.7 | 1-0 | 13.5 (-115) | 14.5 |  | 0% / 0% | 80 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 21:00 | CAL@UTAH | spread | home | -3.7 | 1-0 | -1.5 (-110) | 1.5 |  | 0% / 0% | 116 | follow_move->home (247-261 fit · 176-175 fwd*) |
| Wed 21:15 | GT@MSST | spread | away | -3.7 | 1-0 | 13.5 (-110) | 14 |  | 0% / 0% | 106 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 21:15 | STAN@TXAM | spread | away | -3.7 | 1-0 | 11.5 (-102) | 12.5 |  | 0% / 0% | 126 | follow_move->away (247-261 fit · 176-175 fwd*) |
| Wed 22:00 | FRES@SCU | spread | home | -3.7 | 1-0 | -12.5 (-110) | -11.5 |  | 0% / 0% |  | follow_move->home (247-261 fit · 176-175 fwd*) |
| Wed 22:30 | WASH@USC | spread | home | -3.7 | 1-0 | -13.5 (-110) | -12.5 |  | 0% / 0% | 131 | follow_move->home (247-261 fit · 176-175 fwd*) |
| Wed 19:00 | UNCW@MRSH | moneyline | away | -4.2 | 1-1 | -150 (-150) | -122 |  | 0% / 0% | 141 | follow_move->away (313-205 fit · 198-236 fwd*); consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 20:00 | COFC@CHAR | moneyline | away | -4.2 | 1-1 | 172 (+172) | 188 |  | 0% / 0% | 65 | follow_move->away (313-205 fit · 198-236 fwd*); consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 20:30 | OSU@NEB | moneyline | away | -4.2 | 1-1 | 250 (+250) | 310 |  | 0% / 0% | 141 | follow_move->away (313-205 fit · 198-236 fwd*); consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 21:15 | GT@MSST | moneyline | home | -4.2 | 1-1 | -1100 (-1100) | -1050 |  | 0% / 0% | 106 | follow_move->home (313-205 fit · 198-236 fwd*); consensus_gap->away (140-272 fit · 127-99 fwd*) |
| Wed 21:15 | ALA@MIA | moneyline | away | -4.2 | 1-1 | 220 (+220) | 245 |  | 0% / 0% | 212 | follow_move->away (313-205 fit · 198-236 fwd*); consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 21:15 | STAN@TXAM | moneyline | home | -4.2 | 1-1 | -820 (-820) | -700 |  | 0% / 0% | 126 | follow_move->home (313-205 fit · 198-236 fwd*); consensus_gap->away (140-272 fit · 127-99 fwd*) |
| Wed 22:30 | WASH@USC | moneyline | home | -4.2 | 1-1 | -1100 (-1100) | -800 |  | 0% / 0% | 131 | follow_move->home (313-205 fit · 198-236 fwd*); consensus_gap->away (140-272 fit · 127-99 fwd*) |
| Wed 11:00 | UMBC@ARMY | moneyline | away | -5 | 2-1 | 130 (+130) | 180 |  | 3% / 3% | 111 | follow_move->away (313-205 fit · 198-236 fwd*); rlm_quiet->away (52-110 fit · 68-156 fwd*); money_level->home (416-157 fit · 309-156 fwd*) |
| Wed 18:30 | MASS@EMU | spread | away | -5.1 | 1-1 | 1.5 (-102) | 2.5 |  | 0% / 0% | 90 | follow_move->away (247-261 fit · 176-175 fwd*); consensus_gap->home (85-75 fit · 52-43 fwd*) |
| Wed 19:00 | MONM@CIN | spread | away | -5.1 | 1-1 | 24.5 (-102) | 25.5 |  | 0% / 0% | 60 | follow_move->away (247-261 fit · 176-175 fwd*); consensus_gap->home (85-75 fit · 52-43 fwd*) |
| Wed 19:00 | CMU@M-OH | spread | away | -5.1 | 1-1 | 12.5 (-102) | 13.5 |  | 0% / 0% | 95 | follow_move->away (247-261 fit · 176-175 fwd*); consensus_gap->home (85-75 fit · 52-43 fwd*) |
| Wed 11:00 | UMBC@ARMY | total | over | -5.4 | 1-0 | 146.5 (-110) | 145.5 |  | 0% / 0% | 111 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 18:30 | MINN@MSU | total | under | -5.4 | 1-0 | 138.5 (-105) | 139.5 |  | 0% / 0% | 232 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 18:30 | RMU@IUIN | total | under | -5.4 | 1-0 | 149.5 (-105) | 151.5 |  | 0% / 0% | 121 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | YSU@CLEV | total | under | -5.4 | 1-0 | 145.5 (-110) | 146.5 |  | 0% / 0% | 70 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | MONM@CIN | total | over | -5.4 | 1-0 | 146.5 (-115) | 145.5 |  | 0% / 0% | 60 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | CMU@M-OH | total | over | -5.4 | 1-0 | 154.5 (-110) | 153.5 |  | 0% / 0% | 95 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | SIUE@INST | total | under | -5.4 | 1-0 | 138.5 (-110) | 139.5 |  | 0% / 0% | 55 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | UNCW@MRSH | total | over | -5.4 | 1-0 | 155.5 (-110) | 154.5 |  | 0% / 0% | 141 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | BUFF@WMU | total | over | -5.4 | 1-0 | 147.5 (-115) | 146.5 |  | 0% / 0% | 65 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | NKU@OAK | total | over | -5.4 | 1-0 | 151.5 (-115) | 150.5 |  | 0% / 0% | 75 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | VALP@UIC | total | over | -5.4 | 1-0 | 139.5 (-110) | 138.5 |  | 0% / 0% | 70 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | FAU@FIU | total | under | -5.4 | 1-0 | 165.5 (-110) | 168.5 |  | 0% / 0% | 65 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 19:30 | SAM@UAB | total | over | -5.4 | 1-0 | 158.5 (-115) | 157.5 |  | 0% / 0% | 60 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 20:00 | ILST@EIU | total | under | -5.4 | 1-0 | 142.5 (-105) | 143.5 |  | 0% / 0% | 50 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 20:00 | COFC@CHAR | total | over | -5.4 | 1-0 | 153.5 (-115) | 152.5 |  | 0% / 0% | 65 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 20:30 | TULN@USM | total | under | -5.4 | 1-0 | 151.5 (-105) | 152.5 |  | 0% / 0% | 60 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 21:15 | ALA@MIA | total | under | -5.4 | 1-0 | 169.5 (-110) | 171.5 |  | 0% / 0% | 212 | follow_move->under (296-297 fit · 222-229 fwd*) |
| Wed 21:15 | STAN@TXAM | total | over | -5.4 | 1-0 | 153.5 (-110) | 151.5 |  | 0% / 0% | 126 | follow_move->over (296-297 fit · 222-229 fwd*) |
| Wed 19:00 | CMU@M-OH | moneyline | home | -6.8 | 1-0 | -1050 (-1050) | -1050 |  | 0% / 0% | 95 | consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 19:00 | SPC@MAN | moneyline | home | -6.8 | 1-0 | -172 (-172) | -172 |  | 0% / 0% | 55 | consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 19:00 | NKU@OAK | moneyline | home | -6.8 | 1-0 | -245 (-245) | -245 |  | 0% / 0% | 75 | consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 19:00 | VALP@UIC | moneyline | away | -6.8 | 1-0 | 168 (+168) | 168 |  | 0% / 0% | 70 | consensus_gap->away (140-272 fit · 127-99 fwd*) |
| Wed 22:00 | PAC@NEV | moneyline | home | -6.8 | 1-0 | -580 (-580) | -580 |  | 0% / 0% | 55 | consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 19:00 | DET@PFW | moneyline | home | -11 | 1-0 | -800 (-800) | -720 |  | 0% / 0% | 75 | follow_move->home (313-205 fit · 198-236 fwd*) |
| Wed 19:00 | BALL@AKR | moneyline | away | -11 | 1-0 | 640 (+640) | 760 |  | 0% / 0% | 80 | follow_move->away (313-205 fit · 198-236 fwd*) |
| Wed 19:00 | BGSU@KENT | moneyline | home | -11 | 1-0 | -152 (-152) | -140 |  | 0% / 0% | 70 | follow_move->home (313-205 fit · 198-236 fwd*) |
| Wed 19:00 | TOL@OHIO | moneyline | away | -11 | 1-0 | 142 (+142) | 172 |  | 0% / 0% | 100 | follow_move->away (313-205 fit · 198-236 fwd*) |
| Wed 19:00 | BUFF@WMU | moneyline | away | -11 | 1-0 | 280 (+280) | 320 |  | 0% / 0% | 65 | follow_move->away (313-205 fit · 198-236 fwd*) |
| Wed 19:00 | UTM@EKY | moneyline | home | -11 | 1-0 | 142 (+142) | 152 |  | 0% / 0% | 90 | follow_move->home (313-205 fit · 198-236 fwd*) |
| Wed 19:15 | UK@UVA | moneyline | home | -11 | 1-0 | -1100 (-1100) | -900 |  | 0% / 0% | 237 | follow_move->home (313-205 fit · 198-236 fwd*) |
| Wed 19:15 | VAN@ND | moneyline | home | -11 | 1-0 | 220 (+220) | 295 |  | 0% / 0% | 196 | follow_move->home (313-205 fit · 198-236 fwd*) |
| Wed 19:30 | SAM@UAB | moneyline | away | -11 | 1-0 | 160 (+160) | 168 |  | 0% / 0% | 60 | follow_move->away (313-205 fit · 198-236 fwd*) |
| Wed 20:00 | GC@OKST | moneyline | away | -11 | 1-0 | 195 (+195) | 220 |  | 0% / 0% | 141 | follow_move->away (313-205 fit · 198-236 fwd*) |
| Wed 20:00 | LT@TXST | moneyline | away | -11 | 1-0 | 640 (+640) | 660 |  | 0% / 0% | 60 | follow_move->away (313-205 fit · 198-236 fwd*) |
| Wed 21:00 | PEAY@WYO | moneyline | away | -11 | 1-0 | 720 (+720) | 860 |  | 0% / 0% | 80 | follow_move->away (313-205 fit · 198-236 fwd*) |
| Wed 22:00 | UNLV@SF | moneyline | home | -11 | 1-0 | -115 (-115) | -106 |  | 0% / 0% | 166 | follow_move->home (313-205 fit · 198-236 fwd*) |
| Wed 18:30 | MASS@EMU | total | over | -12.5 | 1-1 | 136.5 (-115) | 135.5 |  | 0% / 0% | 90 | follow_move->over (296-297 fit · 222-229 fwd*); consensus_gap->under (105-101 fit · 62-46 fwd*) |
| Wed 21:15 | GT@MSST | total | over | -12.5 | 1-1 | 160.5 (-110) | 157.5 |  | 0% / 0% | 106 | follow_move->over (296-297 fit · 222-229 fwd*); consensus_gap->under (105-101 fit · 62-46 fwd*) |
| Wed 20:30 | TULN@USM | moneyline | home | -17.8 | 2-0 | -134 (-134) | -122 |  | 0% / 0% | 60 | follow_move->home (313-205 fit · 198-236 fwd*); consensus_gap->home (140-272 fit · 127-99 fwd*) |
| Wed 22:00 | FRES@SCU | moneyline | home | -17.8 | 2-0 | -880 (-880) | -750 |  | 0% / 0% |  | follow_move->home (313-205 fit · 198-236 fwd*); consensus_gap->home (140-272 fit · 127-99 fwd*) |

