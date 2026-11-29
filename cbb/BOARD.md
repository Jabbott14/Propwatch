# CBB board

Generated 2026-11-29 02:40 UTC. Upcoming games with a FanDuel line. Every game is listed;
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
| PINNACLE moved vs public | LMU@UCSD | total | under | Pinnacle | 155 -> 153 | — | 153.5 | 20% | 1.45 | 140-161 fit · 76-104 fwd |
| FanDuel moved vs public | EWU@WYO | moneyline | away | FanDuel | 720 -> 660 | — | 660 | 2% | 1.5 | 200-225 fit · 128-176 fwd |
| FanDuel moved vs public | LMU@UCSD | total | under | FanDuel | 156.5 -> 153.5 | — | 153.5 | 20% | 1.45 | 200-225 fit · 128-176 fwd |
| FanDuel moved vs public | MEM@DAY | moneyline | home | FanDuel | 250 -> 240 | — | 240 | 4% | 1.5 | 200-225 fit · 128-176 fwd |
| FanDuel moved vs public | MILW@ORST | moneyline | away | FanDuel | 1400 (other side moved) |  | 1400 | 4% | 1.25 | 200-225 fit · 128-176 fwd |
| FanDuel moved vs public | MORE@ETSU | moneyline | away | FanDuel | 760 -> 720 |  | 720 | 3% | 1.67 | 200-225 fit · 128-176 fwd |
| FanDuel moved vs public | WCU@CHAR | moneyline | away | FanDuel | 720 -> 550 |  | 550 | 3% | 3.0 | 200-225 fit · 128-176 fwd |

## A  weighted ROI >= +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 14:00 | IUIN@TLSA | moneyline | away **SPLIT** | +25.1 | 3-3 | 760 (+760) | 920 |  | 1% / 0% | 50 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sat 22:30 | CREI@LOU | moneyline | home **SPLIT** | +21.3 | 3-3 | -245 (-245) | -196 | -220 ($3,000) **retraced +1.9** | 90% / 79% | 6573 | follow_move->home (313-205 fit · 168-189 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->away (201-326 fit · 140-207 fwd*); money_moving->away (209-316 fit · 148-197 fwd*); pin_value->away (18-54 fit · 12-16 fwd); pin_move->home (103-103 fit · 90-85 fwd*) |

## B  weighted ROI +10% to +20%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 22:00 | LMU@UCSD | moneyline | home **SPLIT** | +15.7 | 4-2 | -130 (-130) | -121 | -139 ($3,000) | 80% / 55% | 1661 | follow_move->home (313-205 fit · 168-189 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->away (201-326 fit · 140-207 fwd*); money_moving->away (209-316 fit · 148-197 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*); pin_move->home (103-103 fit · 90-85 fwd*) |

## C  weighted ROI 0 to +10%

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:00 | PORT@STAN | total | under **SPLIT** | +4.5 | 2-2 | 147.5 (-110) | 148.5 | 147.5 ($250) | 2% / 2% | 50 | follow_move->under (296-297 fit · 184-189 fwd*); rlm_quiet->under (85-102 fit · 94-104 fwd*); money_level->over (351-321 fit · 202-205 fwd*); pin_move->over (199-189 fit · 115-123 fwd*) |
| Sun 18:00 | SDST@FRES | total | under | +7.5 | 2-1 | 150.5 (-110) | 150.5 | 150 ($250) | 0% / 0% | 60 | money_level->over (351-321 fit · 202-205 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*); pin_value->under (178-158 fit · 108-107 fwd*) |
| Sun 15:00 | EWU@WYO | spread | home | +6.5 | 2-1 | -12.5 (-120) | -13.5 | -13 ($500) | 0% / 0% | 35 | follow_move->away (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*); pin_value->home (159-148 fit · 103-89 fwd*) |
| Sun 16:00 | WM@JMU | spread | home | +6.5 | 2-1 | -5.5 (-120) | -6.5 | -6.5 ($500) | 0% / 0% | 45 | follow_move->away (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*); pin_value->home (159-148 fit · 103-89 fwd*) |
| Sun 12:00 | MRMK@COLG | total | under | +6.3 | 1-0 | 129.5 (-110) | 129.5 |  | 0% / 0% | 80 | consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 14:00 | IUIN@TLSA | total | over | +6.3 | 1-0 | 155.5 (-115) | 155.5 |  | 0% / 0% | 50 | consensus_gap->over (105-101 fit · 53-40 fwd*) |
| Sun 16:00 | IONA@BRY | total | over | +6.3 | 1-0 | 127.5 (-115) | 127.5 |  | 0% / 0% | 50 | consensus_gap->over (105-101 fit · 53-40 fwd*) |
| Sun 13:00 | MEM@DAY | spread | home | +3.7 | 2-0 | 7.5 (-120) | 7.5 | 7 ($500) | 0% / 0% | 181 | consensus_gap->home (85-75 fit · 40-31 fwd*); pin_value->home (159-148 fit · 103-89 fwd*) |
| Sun 15:00 | TNST@OKST | spread | home | +3.7 | 2-0 | -23.5 (-115) | -23.5 | -24 ($500) | 0% / 0% | 40 | consensus_gap->home (85-75 fit · 40-31 fwd*); pin_value->home (159-148 fit · 103-89 fwd*) |
| Sun 18:30 | DRKE@UNT | spread | away | +3.6 | 1-0 | 1.5 (-120) | 1.5 |  | 0% / 0% | 55 | consensus_gap->away (85-75 fit · 40-31 fwd*) |
| Sun 14:00 | UND@GB | total | under | +1.1 | 2-0 | 148.5 (-110) | 149.5 |  | 0% / 0% | 45 | follow_move->under (296-297 fit · 184-189 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 14:00 | USU@UNM | spread | home | +0.9 | 3-0 | 2.5 (-120) | 4.5 | 2 ($500) | 0% / 0% | 166 | follow_move->home (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*); pin_value->home (159-148 fit · 103-89 fwd*) |
| Sun 15:30 | USF@SLU | spread | home | +0.1 | 1-0 | -4.5 (-120) | -4.5 | -5 ($500) | 0% / 0% | 80 | pin_value->home (159-148 fit · 103-89 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| tip (ET) | game | market | lean | wt ROI | raw | FD now | open | Pin | tix / money (lean side) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 22:30 | CREI@LOU | spread | home **SPLIT** | -0.8 | 3-3 | -5.5 (-120) | -4.5 | -6 ($5,000) | 48% / 46% | 6573 | follow_move->home (247-261 fit · 145-141 fwd*); money_level->away (315-326 fit · 165-149 fwd*); sharp_gap->away (323-310 fit · 158-155 fwd*); money_moving->away (320-313 fit · 158-155 fwd*); pin_value->home (159-148 fit · 103-89 fwd*); pin_move->home (194-208 fit · 108-113 fwd*) |
| Sun 18:30 | DRKE@UNT | total | over **SPLIT** | -3.9 | 2-2 | 141.5 (-110) | 140.5 |  | 99% / 98% | 55 | follow_move->over (296-297 fit · 184-189 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->under (321-339 fit · 193-191 fwd*); money_moving->under (317-346 fit · 198-192 fwd*) |
| Sat 22:30 | CREI@LOU | total | over **SPLIT** | -4.3 | 3-2 | 158.5 (-115) | 159 | 158.5 ($1,500) | 65% / 80% | 6573 | follow_move->under (296-297 fit · 184-189 fwd*); rlm_quiet->under (85-102 fit · 94-104 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*) |
| Sun 16:00 | NDSU@BSU | total | over **SPLIT** | -15.2 | 5-2 | 153.5 (-105) | 154.5 | 154 ($250) | 96% / 98% | 70 | follow_move->under (296-297 fit · 184-189 fwd*); rlm_quiet->under (85-102 fit · 94-104 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*); pin_value->over (178-158 fit · 108-107 fwd*); pin_move->over (199-189 fit · 115-123 fwd*) |
| Sun 15:00 | EWU@WYO | moneyline | away **SPLIT** | -16.5 | 5-2 | 660 (+660) | 720 | 670 ($500) | 2% / 3% | 35 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_ratio->away (37-80 fit · 36-87 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->away (201-326 fit · 140-207 fwd*); money_moving->away (209-316 fit · 148-197 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 15:00 | WCU@CHAR | moneyline | away **SPLIT** | -16.5 | 5-2 | 550 (+550) | 720 |  | 3% / 9% | 75 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_ratio->away (37-80 fit · 36-87 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->away (201-326 fit · 140-207 fwd*); money_moving->away (209-316 fit · 148-197 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | MORE@ETSU | moneyline | away **SPLIT** | -16.5 | 5-2 | 720 (+720) | 760 |  | 3% / 5% | 45 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_ratio->away (37-80 fit · 36-87 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->away (201-326 fit · 140-207 fwd*); money_moving->away (209-316 fit · 148-197 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 13:00 | DART@APP | moneyline | home **SPLIT** | -30.7 | 3-2 | -580 (-580) | -800 | -700 ($500) | 98% / 100% | 60 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*) |
| Sun 15:00 | TNST@OKST | moneyline | home **SPLIT** | -36.3 | 4-2 | -8000 (-8000) | -10000 |  | 99% / 100% | 40 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | WM@JMU | moneyline | home **SPLIT** | -36.3 | 4-2 | -250 (-250) | -275 | -286 ($500) | 98% / 100% | 45 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | DAV@FAU | total | under | -1.1 | 1-1 | 144.5 (-110) | 145.5 | 145 ($250) | 0% / 0% | 65 | follow_move->under (296-297 fit · 184-189 fwd*); pin_value->over (178-158 fit · 108-107 fwd*) |
| Sun 15:00 | EWU@WYO | total | over | -1.1 | 1-1 | 149.5 (-115) | 148.5 | 149 ($250) | 0% / 0% | 35 | follow_move->over (296-297 fit · 184-189 fwd*); pin_value->under (178-158 fit · 108-107 fwd*) |
| Sun 15:00 | TNST@OKST | total | over | -1.1 | 1-1 | 172.5 (-110) | 170.5 | 172 ($250) | 0% / 0% | 40 | follow_move->over (296-297 fit · 184-189 fwd*); pin_value->under (178-158 fit · 108-107 fwd*) |
| Sun 12:00 | MRMK@COLG | moneyline | away | -1.7 | 1-1 | 114 (+114) | 140 |  | 0% / 0% | 80 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | DAV@FAU | moneyline | home | -1.7 | 1-1 | -100 (-100) | 122 | 109 ($500) | 0% / 0% | 65 | follow_move->home (313-205 fit · 168-189 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | UWG@SCUS | moneyline | away | -1.7 | 1-1 | -108 (-108) | -102 |  | 0% / 0% | 35 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | NJIT@SHU | moneyline | away | -1.7 | 1-1 | 310 (+310) | 375 |  | 0% / 0% | 35 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | CCSU@FAIR | moneyline | away | -1.7 | 1-1 | 310 (+310) | 375 |  | 0% / 0% | 45 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | UNH@HC | moneyline | home | -1.7 | 1-1 | 142 (+142) | 150 |  | 0% / 0% | 45 | follow_move->home (313-205 fit · 168-189 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | HOW@COFC | moneyline | home | -1.7 | 1-1 | -375 (-375) | -325 |  | 0% / 0% | 40 | follow_move->home (313-205 fit · 168-189 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 14:30 | UVM@HOF | moneyline | away | -1.7 | 1-1 | 102 (+102) | 120 |  | 0% / 0% | 50 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 15:30 | USF@SLU | moneyline | away | -1.7 | 1-1 | 168 (+168) | 172 | 180 ($500) | 0% / 0% | 80 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | HAMP@AMER | moneyline | home | -1.7 | 1-1 | -465 (-465) | -400 |  | 0% / 0% | 35 | follow_move->home (313-205 fit · 168-189 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | IONA@BRY | moneyline | away | -1.7 | 1-1 | -106 (-106) | 105 |  | 0% / 0% | 50 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | TARL@TXSO | moneyline | away | -1.7 | 1-1 | -245 (-245) | -250 |  | 0% / 0% | 50 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | GRAM@USM | moneyline | away | -1.7 | 1-1 | 280 (+280) | 310 |  | 0% / 0% | 40 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 19:30 | NORF@WASH | moneyline | away | -1.7 | 1-1 | 2000 (+2000) | 1750 |  | 0% / 0% | 40 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | QUIN@YALE | spread | home | -2.7 | 2-0 | -9.5 (-110) | -8.5 | -10 ($500) | 0% / 0% | 50 | follow_move->home (247-261 fit · 145-141 fwd*); pin_value->home (159-148 fit · 103-89 fwd*) |
| Sun 12:00 | MRMK@COLG | spread | away | -2.8 | 1-0 | 2.5 (-110) | 3.5 |  | 0% / 0% | 80 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 13:00 | MASSL@RAD | spread | home | -2.8 | 1-0 | 1.5 (-122) | 2 |  | 0% / 0% | 55 | follow_move->home (247-261 fit · 145-141 fwd*) |
| Sun 14:00 | RICE@ARST | spread | home | -2.8 | 1-0 | -6.5 (-110) | -5.5 | -6.5 ($500) | 0% / 0% | 65 | follow_move->home (247-261 fit · 145-141 fwd*) |
| Sun 14:00 | IUIN@TLSA | spread | away | -2.8 | 1-0 | 13.5 (-102) | 15.5 |  | 0% / 0% | 50 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 14:00 | NJIT@SHU | spread | away | -2.8 | 1-0 | 8.5 (-110) | 10.5 |  | 0% / 0% | 35 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 14:00 | CCSU@FAIR | spread | away | -2.8 | 1-0 | 8.5 (-110) | 9.5 |  | 0% / 0% | 45 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 14:30 | UVM@HOF | spread | away | -2.8 | 1-0 | 1.5 (-106) | 2.5 |  | 0% / 0% | 50 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 15:00 | WCU@CHAR | spread | away | -2.8 | 1-0 | 11.5 (-106) | 13.5 |  | 0% / 0% | 75 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 15:00 | UMES@LONG | spread | away | -2.8 | 1-0 | 14.5 (-120) | 15 |  | 0% / 0% |  | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 16:00 | UTSA@SIUE | spread | away | -2.8 | 1-0 | 0.5 (-110) | 1.5 |  | 0% / 0% | 55 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 16:00 | QUC@HOU | spread | away | -2.8 | 1-0 | 37.5 (-102) | 39.5 |  | 0% / 0% | 85 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 17:00 | FGCU@LSUNO | spread | away | -2.8 | 1-0 | -2.5 (-110) | -1.5 |  | 0% / 0% | 45 | follow_move->away (247-261 fit · 145-141 fwd*) |
| Sun 17:00 | NICH@TXST | spread | home | -2.8 | 1-0 | -20.5 (-110) | -19.5 |  | 0% / 0% | 45 | follow_move->home (247-261 fit · 145-141 fwd*) |
| Sun 14:00 | DAV@FAU | spread | home | -2.9 | 1-1 | 1.5 (-110) | 3.5 | 2 ($500) | 0% / 0% | 65 | follow_move->home (247-261 fit · 145-141 fwd*); pin_value->away (159-148 fit · 103-89 fwd*) |
| Sun 16:00 | PORT@STAN | spread | home | -2.9 | 1-1 | -17.5 (-110) | -16.5 | -17 ($500) | 0% / 0% | 50 | follow_move->home (247-261 fit · 145-141 fwd*); pin_value->away (159-148 fit · 103-89 fwd*) |
| Sun 14:00 | USU@UNM | total | over | -3 | 3-0 | 162.5 (-110) | 161.5 | 163 ($250) | 0% / 0% | 166 | follow_move->over (296-297 fit · 184-189 fwd*); consensus_gap->over (105-101 fit · 53-40 fwd*); pin_value->over (178-158 fit · 108-107 fwd*) |
| Sun 14:00 | RICE@ARST | total | under | -4.1 | 1-0 | 169.5 (-110) | 169.5 | 169 ($250) | 0% / 0% | 65 | pin_value->under (178-158 fit · 108-107 fwd*) |
| Sun 12:00 | ME@NIAG | total | over | -5.2 | 1-0 | 137.5 (-115) | 136 |  | 0% / 0% | 60 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 13:00 | MASSL@RAD | total | over | -5.2 | 1-0 | 142.5 (-110) | 139.5 |  | 0% / 0% | 55 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 14:00 | HOW@COFC | total | over | -5.2 | 1-0 | 156.5 (-110) | 155.5 |  | 0% / 0% | 40 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 14:30 | MILW@ORST | total | under | -5.2 | 1-0 | 158.5 (-110) | 159.5 |  | 0% / 0% | 45 | follow_move->under (296-297 fit · 184-189 fwd*) |
| Sun 14:30 | LMC@LAF | total | over | -5.2 | 1-0 | 143.5 (-110) | 142.5 |  | 0% / 0% | 35 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 15:00 | UWF@FSU | total | over | -5.2 | 1-0 | 154.5 (-110) | 153.5 |  | 0% / 0% | 45 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 16:00 | HAMP@AMER | total | over | -5.2 | 1-0 | 134.5 (-110) | 132.5 |  | 0% / 0% | 35 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 16:00 | QUC@HOU | total | under | -5.2 | 1-0 | 159.5 (-110) | 161 |  | 0% / 0% | 85 | follow_move->under (296-297 fit · 184-189 fwd*) |
| Sun 16:00 | TARL@TXSO | total | under | -5.2 | 1-0 | 154.5 (-110) | 155.5 |  | 0% / 0% | 50 | follow_move->under (296-297 fit · 184-189 fwd*) |
| Sun 16:00 | GRAM@USM | total | over | -5.2 | 1-0 | 151.5 (-115) | 150.5 |  | 0% / 0% | 40 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 19:30 | NORF@WASH | total | over | -5.2 | 1-0 | 147.5 (-110) | 146.5 |  | 0% / 0% | 40 | follow_move->over (296-297 fit · 184-189 fwd*) |
| Sun 15:00 | WCU@CHAR | total | over | -5.6 | 4-0 | 144.5 (-110) | 144.5 |  | 89% / 93% | 75 | money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*); consensus_gap->over (105-101 fit · 53-40 fwd*) |
| Sun 18:00 | SDST@FRES | moneyline | home | -5.6 | 1-0 | -132 (-132) | -132 | -140 ($500) | 0% / 0% | 60 | consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 18:30 | DRKE@UNT | moneyline | away | -5.6 | 1-0 | -106 (-106) | -106 |  | 0% / 0% | 55 | consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | HOW@COFC | spread | away | -6.4 | 1-1 | 7.5 (-102) | 8.5 |  | 0% / 0% | 40 | follow_move->away (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*) |
| Sun 14:30 | MILW@ORST | spread | away | -6.4 | 1-1 | 18.5 (-102) | 19.5 |  | 0% / 0% | 45 | follow_move->away (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*) |
| Sun 15:00 | UWF@FSU | spread | away | -6.4 | 1-1 | 27.5 (-110) | 28.5 |  | 0% / 0% | 45 | follow_move->away (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*) |
| Sun 16:00 | HAMP@AMER | spread | home | -6.4 | 1-1 | -9.5 (-110) | -8.5 |  | 0% / 0% | 35 | follow_move->home (247-261 fit · 145-141 fwd*); consensus_gap->away (85-75 fit · 40-31 fwd*) |
| Sun 16:00 | GRAM@USM | spread | away | -6.4 | 1-1 | 7.5 (-102) | 8.5 |  | 0% / 0% | 40 | follow_move->away (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*) |
| Sun 17:30 | LIP@OSU | spread | away | -6.4 | 1-1 | 24.5 (-102) | 26.5 |  | 0% / 0% | 50 | follow_move->away (247-261 fit · 145-141 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*) |
| Sun 12:00 | ME@NIAG | moneyline | home | -7.3 | 1-0 | 110 (+110) | 125 |  | 0% / 0% | 60 | follow_move->home (313-205 fit · 168-189 fwd*) |
| Sun 14:00 | USU@UNM | moneyline | home | -7.3 | 1-0 | 110 (+110) | 160 | 118 ($500) | 0% / 0% | 166 | follow_move->home (313-205 fit · 168-189 fwd*) |
| Sun 16:00 | UTSA@SIUE | moneyline | away | -7.3 | 1-0 | -110 (-110) | -108 |  | 0% / 0% | 55 | follow_move->away (313-205 fit · 168-189 fwd*) |
| Sun 17:00 | FGCU@LSUNO | moneyline | away | -7.3 | 1-0 | -134 (-134) | -125 |  | 0% / 0% | 45 | follow_move->away (313-205 fit · 168-189 fwd*) |
| Sat 22:00 | LMU@UCSD | spread | home | -7.6 | 6-1 | -1.5 (-120) | -2.5 | -2 ($3,000) | 50% / 71% | 1661 | follow_move->away (247-261 fit · 145-141 fwd*); money_level->home (315-326 fit · 165-149 fwd*); sharp_gap->home (323-310 fit · 158-155 fwd*); money_moving->home (320-313 fit · 158-155 fwd*); consensus_gap->home (85-75 fit · 40-31 fwd*); pin_value->home (159-148 fit · 103-89 fwd*); pin_move->home (194-208 fit · 108-113 fwd*) |
| Sun 13:00 | DART@APP | spread | away | -9 | 2-1 | 10.5 (-110) | 11.5 | 11 ($500) | 0% / 0% | 60 | follow_move->away (247-261 fit · 145-141 fwd*); pin_value->home (159-148 fit · 103-89 fwd*); pin_move->away (194-208 fit · 108-113 fwd*) |
| Sun 15:30 | USF@SLU | total | over | -9.3 | 2-0 | 165.5 (-110) | 164.5 | 166 ($250) | 0% / 0% | 80 | follow_move->over (296-297 fit · 184-189 fwd*); pin_value->over (178-158 fit · 108-107 fwd*) |
| Sun 16:00 | WM@JMU | total | over | -9.4 | 2-0 | 159.5 (-115) | 159.5 | 160 ($250) | 97% / 97% | 45 | money_level->over (351-321 fit · 202-205 fwd*); pin_value->over (178-158 fit · 108-107 fwd*) |
| Sun 14:00 | UWG@SCUS | total | over | -11.5 | 1-1 | 149.5 (-110) | 147.5 |  | 0% / 0% | 35 | follow_move->over (296-297 fit · 184-189 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 14:00 | NJIT@SHU | total | over | -11.5 | 1-1 | 149.5 (-110) | 147.5 |  | 0% / 0% | 35 | follow_move->over (296-297 fit · 184-189 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 14:00 | CCSU@FAIR | total | over | -11.5 | 1-1 | 133.5 (-110) | 130.5 |  | 0% / 0% | 45 | follow_move->over (296-297 fit · 184-189 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 14:00 | UNH@HC | total | over | -11.5 | 1-1 | 138.5 (-110) | 136.5 |  | 0% / 0% | 45 | follow_move->over (296-297 fit · 184-189 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 14:30 | UVM@HOF | total | over | -11.5 | 1-1 | 133.5 (-110) | 132.5 |  | 0% / 0% | 50 | follow_move->over (296-297 fit · 184-189 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 16:00 | UTSA@SIUE | total | under | -11.5 | 1-1 | 143.5 (-110) | 144.5 |  | 0% / 0% | 55 | follow_move->under (296-297 fit · 184-189 fwd*); consensus_gap->over (105-101 fit · 53-40 fwd*) |
| Sun 17:00 | FGCU@LSUNO | total | under | -11.5 | 1-1 | 146.5 (-105) | 147.5 |  | 0% / 0% | 45 | follow_move->under (296-297 fit · 184-189 fwd*); consensus_gap->over (105-101 fit · 53-40 fwd*) |
| Sun 17:30 | LIP@OSU | total | under | -11.5 | 1-1 | 160.5 (-105) | 163.5 |  | 0% / 0% | 50 | follow_move->under (296-297 fit · 184-189 fwd*); consensus_gap->over (105-101 fit · 53-40 fwd*) |
| Sun 20:00 | IW@GC | total | under | -11.5 | 1-1 | 153.5 (-105) | 155.5 |  | 0% / 0% | 40 | follow_move->under (296-297 fit · 184-189 fwd*); consensus_gap->over (105-101 fit · 53-40 fwd*) |
| Sun 13:00 | L-IL@MASS | moneyline | away | -12.9 | 2-0 | -115 (-115) | -110 |  | 0% / 0% | 60 | follow_move->away (313-205 fit · 168-189 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 13:00 | MASSL@RAD | moneyline | home | -12.9 | 2-0 | -108 (-108) | 105 |  | 0% / 0% | 55 | follow_move->home (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:30 | LMC@LAF | moneyline | home | -12.9 | 2-0 | -245 (-245) | -235 |  | 0% / 0% | 35 | follow_move->home (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 17:00 | NICH@TXST | moneyline | home | -12.9 | 2-0 | -4500 (-4500) | -3000 |  | 0% / 0% | 45 | follow_move->home (313-205 fit · 168-189 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | ULM@TULN | moneyline | home | -13.1 | 2-0 | -580 (-580) | -580 |  | 98% / 98% | 50 | money_level->home (416-157 fit · 247-134 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 13:00 | L-IL@MASS | total | over | -14.5 | 3-1 | 144.5 (-110) | 144.5 |  | 83% / 86% | 60 | money_delta->under (145-132 fit · 80-69 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*) |
| Sun 14:00 | QUIN@YALE | total | over | -14.5 | 3-1 | 141.5 (-115) | 141.5 | 141.5 ($250) | 85% / 88% | 50 | money_delta->under (145-132 fit · 80-69 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*) |
| Sun 13:00 | MEM@DAY | total | under | -16.1 | 3-0 | 153.5 (-110) | 155.5 | 152.5 ($250) | 0% / 0% | 181 | follow_move->under (296-297 fit · 184-189 fwd*); pin_value->under (178-158 fit · 108-107 fwd*); pin_move->under (199-189 fit · 115-123 fwd*) |
| Sat 22:00 | LMU@UCSD | total | under | -17.1 | 9-1 | 153.5 (-110) | 156.5 | 153 ($1,500) | 20% / 29% | 1661 | money_delta->under (145-132 fit · 80-69 fwd*); follow_move->under (296-297 fit · 184-189 fwd*); rlm_ratio->under (122-102 fit · 74-75 fwd*); rlm_quiet->under (85-102 fit · 94-104 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->under (321-339 fit · 193-191 fwd*); money_moving->under (317-346 fit · 198-192 fwd*); pin_value->under (178-158 fit · 108-107 fwd*); pin_move->under (199-189 fit · 115-123 fwd*); pin_rlm->under (77-64 fit · 44-40 fwd*) |
| Sun 16:00 | MORE@ETSU | total | over | -17.1 | 4-0 | 137.5 (-110) | 135.5 |  | 91% / 98% | 45 | follow_move->over (296-297 fit · 184-189 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*) |
| Sun 14:00 | QUIN@YALE | moneyline | home | -20.4 | 3-0 | -465 (-465) | -430 | -560 ($500) | 98% / 98% | 50 | follow_move->home (313-205 fit · 168-189 fwd*); money_level->home (416-157 fit · 247-134 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 13:00 | MEM@DAY | moneyline | home | -22.1 | 5-1 | 240 (+240) | 250 | 245 ($500) | 4% / 6% | 181 | follow_move->home (313-205 fit · 168-189 fwd*); rlm_ratio->home (37-80 fit · 36-87 fwd*); rlm_quiet->home (52-110 fit · 59-121 fwd*); money_level->away (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*) |
| Sun 13:30 | CAN@UIC | total | over | -23.4 | 4-1 | 138.5 (-110) | 137.5 |  | 83% / 91% | 45 | follow_move->over (296-297 fit · 184-189 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*); consensus_gap->under (105-101 fit · 53-40 fwd*) |
| Sun 14:30 | MILW@ORST | moneyline | away | -27.7 | 6-1 | 1400 (+1400) | 1400 |  | 4% / 5% | 45 | follow_move->away (313-205 fit · 168-189 fwd*); rlm_ratio->away (37-80 fit · 36-87 fwd*); rlm_quiet->away (52-110 fit · 59-121 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->away (201-326 fit · 140-207 fwd*); money_moving->away (209-316 fit · 148-197 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 13:00 | DART@APP | total | over | -28 | 6-0 | 138.5 (-110) | 137.5 | 139.5 ($250) | 86% / 92% | 60 | follow_move->over (296-297 fit · 184-189 fwd*); money_level->over (351-321 fit · 202-205 fwd*); sharp_gap->over (321-339 fit · 193-191 fwd*); money_moving->over (317-346 fit · 198-192 fwd*); pin_value->over (178-158 fit · 108-107 fwd*); pin_move->over (199-189 fit · 115-123 fwd*) |
| Sun 14:00 | UND@GB | moneyline | home | -29.9 | 3-1 | -465 (-465) | -465 |  | 98% / 100% | 45 | money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | PORT@STAN | moneyline | away | -33.8 | 4-1 | 1160 (+1160) | 1100 |  | 6% / 81% | 50 | follow_move->home (313-205 fit · 168-189 fwd*); money_level->away (416-157 fit · 247-134 fwd*); sharp_gap->away (201-326 fit · 140-207 fwd*); money_moving->away (209-316 fit · 148-197 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 16:00 | NDSU@BSU | moneyline | home | -37.2 | 4-1 | -630 (-630) | -580 | -651 ($500) | 96% / 97% | 70 | follow_move->home (313-205 fit · 168-189 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*); consensus_gap->away (140-272 fit · 106-81 fwd*) |
| Sun 13:30 | CAN@UIC | moneyline | home | -41.1 | 4-0 | -8000 (-8000) | -8000 |  | 97% / 100% | 45 | money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*); consensus_gap->home (140-272 fit · 106-81 fwd*) |
| Sun 14:00 | RICE@ARST | moneyline | home | -42.8 | 4-0 | -275 (-275) | -230 | -287 ($500) | 94% / 97% | 65 | follow_move->home (313-205 fit · 168-189 fwd*); money_level->home (416-157 fit · 247-134 fwd*); sharp_gap->home (201-326 fit · 140-207 fwd*); money_moving->home (209-316 fit · 148-197 fwd*) |

