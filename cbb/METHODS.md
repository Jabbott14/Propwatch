# CBB methods, ranked

Generated 2026-12-28 21:39 UTC by `methods.py` from 2014 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (11)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 52-85 (+25.4%) | -2.0u COOLING | 81-143 (-2.0%) | 0-0 | 0-0 | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 80-57 (+12.1%) | -0.9u COOLING | 158-159 (-4.3%) | 0-0 | 0-0 | 2026-12-03 |
| 3 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 129-102 (+7.2%) | +1.1u | 77-66 (+3.2%) | 0-0 | 0-0 | 2026-11-21 |
| 4 | moneyline | `pin_move` | Pinnacle moved this way | 241-257 (+6.1%) | +0.8u | 104-106 (+1.8%) | 0-0 | 0-0 | 2026-11-21 |
| 5 | total | `consensus_gap` | FanDuel better than the other books | 162-126 (+6.4%) | +0.7u | 107-102 (-3.3%) | 0-0 | 0-0 | 2026-11-21 |
| 6 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 49-38 (+7.4%) | -4.8u COOLING | 25-24 (-2.5%) | 0-0 | 0-0 | 2026-11-21 |
| 7 | total | `pin_value` | FanDuel's number better than Pinnacle's | 366-306 (+3.3%) | -1.1u COOLING | 181-161 (+0.5%) | 0-0 | 0-0 | 2026-11-21 |
| 8 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 27-64 (+4.7%) | -4.0u COOLING | 18-55 (+13.5%) | 0-0 | 0-0 | 2026-11-21 |
| 9 | spread | `fade_public_65` | 65%+ of tickets on the other side | 71-62 (+2.4%) | +3.0u | 284-254 (+1.0%) | 0-0 | 0-0 | 2026-12-13 |
| 10 | total | `money_delta` | big money swing this way | 246-219 (+1.4%) | -6.6u COOLING | 147-135 (-0.2%) | 0-0 | 0-0 | 2026-11-21 |
| 11 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 196-176 (+1.1%) | -4.6u COOLING | 122-104 (+3.4%) | 0-0 | 0-0 | 2026-11-21 |

## TRIAL (63)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 12 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-0 | +0.0u | 26-81 (+33.0%) | 0-0 | 0-0 | 2026-12-27 |
| 13 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 44-94 (+30.4%) | 0-0 | 0-0 | 2026-12-27 |
| 14 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-0 | +0.0u | 44-109 (+28.0%) | 0-0 | 0-0 | 2026-12-27 |
| 15 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 35-14 (+36.7%) | 0-0 | 0-0 | 2026-12-27 |
| 16 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 0-0 | +0.0u | 98-54 (+22.8%) | 0-0 | 0-0 | 2026-12-28 |
| 17 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 99-157 (+21.0%) | 0-0 | 0-0 | 2026-12-27 |
| 18 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 0-0 | +0.0u | 72-39 (+24.1%) | 0-0 | 0-0 | 2026-12-28 |
| 19 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 0-0 | +0.0u | 84-50 (+18.6%) | 0-0 | 0-0 | 2026-12-28 |
| 20 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 82-140 (+15.9%) | 0-0 | 0-0 | 2026-12-27 |
| 21 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 70-128 (+13.5%) | 0-0 | 0-0 | 2026-12-27 |
| 22 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 71-55 (+8.5%) | 0-0 | 0-0 | 2026-12-27 |
| 23 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 173-137 (+6.6%) | 0-0 | 0-0 | 2026-12-27 |
| 24 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 96-76 (+7.1%) | 0-0 | 0-0 | 2026-12-27 |
| 25 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 123-100 (+5.6%) | 0-0 | 0-0 | 2026-12-27 |
| 26 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 20-13 (+11.8%) | 0-0 | 0-0 | 2026-12-27 |
| 27 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 138-133 (+4.1%) | 0-0 | 0-0 | 2026-12-27 |
| 28 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-0 | +0.0u | 266-297 (+2.8%) | 0-0 | 0-0 | 2026-12-27 |
| 29 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 36-30 (+5.3%) | 0-0 | 0-0 | 2026-12-27 |
| 30 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 38-35 (+5.0%) | 0-0 | 0-0 | 2026-12-27 |
| 31 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 392-339 (+2.2%) | 0-0 | 0-0 | 2026-12-27 |
| 32 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 92-79 (+2.9%) | 0-0 | 0-0 | 2026-12-27 |
| 33 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 128-113 (+2.3%) | 0-0 | 0-0 | 2026-12-27 |
| 34 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 218-193 (+1.7%) | 0-0 | 0-0 | 2026-12-27 |
| 35 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 170-148 (+1.6%) | 0-0 | 0-0 | 2026-12-27 |
| 36 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-0 | +0.0u | 501-457 (-0.1%) | 0-0 | 0-0 | 2026-12-27 |
| 37 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 80-99 (+0.3%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-0 | +0.0u | 193-178 (-0.5%) | 0-0 | 0-0 | 2026-12-27 |
| 39 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-0 | +0.0u | 386-360 (-0.9%) | 0-0 | 0-0 | 2026-12-27 |
| 40 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 33-32 (+0.0%) | 0-0 | 0-0 | 2026-12-27 |
| 41 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 181-175 (-2.5%) | 0-0 | 0-0 | 2026-12-27 |
| 42 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 209-207 (-3.6%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 1104-316 (-3.9%) | 0-0 | 0-0 | 2026-12-27 |
| 44 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 375-365 (-4.0%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | moneyline | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 1203-396 (-4.0%) | 0-0 | 0-0 | 2026-12-27 |
| 46 | spread | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 395-390 (-4.2%) | 0-0 | 0-0 | 2026-12-27 |
| 47 | moneyline | `public_65` | 65%+ of tickets on this side | 0-0 | +0.0u | 1238-434 (-4.4%) | 0-0 | 0-0 | 2026-12-27 |
| 51 | total | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 582-574 (-4.5%) | 0-0 | 0-0 | 2026-12-27 |
| 52 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 99-80 (-4.6%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 226-224 (-4.6%) | 0-0 | 0-0 | 2026-12-27 |
| 54 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 224-226 (-4.8%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | total | `public_65` | 65%+ of tickets on this side | 0-0 | +0.0u | 757-755 (-4.9%) | 0-0 | 0-0 | 2026-12-27 |
| 56 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 390-395 (-5.0%) | 0-0 | 0-0 | 2026-12-27 |
| 57 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 365-375 (-5.2%) | 0-0 | 0-0 | 2026-12-27 |
| 58 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 142-146 (-5.3%) | 0-0 | 0-0 | 2026-12-27 |
| 59 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 207-209 (-5.5%) | 0-0 | 0-0 | 2026-12-27 |
| 60 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 365-372 (-5.7%) | 0-0 | 0-0 | 2026-12-27 |
| 61 | total | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 175-181 (-6.3%) | 0-0 | 0-0 | 2026-12-27 |
| 62 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 292-307 (-6.3%) | 0-0 | 0-0 | 2026-12-27 |
| 63 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-0 | +0.0u | 456-476 (-6.4%) | 0-0 | 0-0 | 2026-12-27 |
| 64 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 32-33 (-8.7%) | 0-0 | 0-0 | 2026-12-27 |
| 65 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 66-73 (-8.9%) | 0-0 | 0-0 | 2026-12-27 |
| 66 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-0 | +0.0u | 149-344 (-8.4%) | 0-0 | 0-0 | 2026-12-27 |
| 67 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 193-473 (-8.8%) | 0-0 | 0-0 | 2026-12-27 |
| 68 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 35-38 (-12.4%) | 0-0 | 0-0 | 2026-12-27 |
| 69 | spread | `public_65` | 65%+ of tickets on this side | 0-0 | +0.0u | 316-355 (-10.6%) | 0-0 | 0-0 | 2026-12-27 |
| 70 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 148-170 (-10.9%) | 0-0 | 0-0 | 2026-12-27 |
| 71 | total | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 79-92 (-12.0%) | 0-0 | 0-0 | 2026-12-27 |
| 72 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 13-20 (-21.0%) | 0-0 | 0-0 | 2026-12-27 |
| 73 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 76-96 (-16.4%) | 0-0 | 0-0 | 2026-12-27 |
| 74 | total | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 137-173 (-15.7%) | 0-0 | 0-0 | 2026-12-27 |
| 75 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 316-1104 (-19.3%) | 0-0 | 0-0 | 2026-12-27 |
| 76 | spread | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 90-131 (-22.8%) | 0-0 | 0-0 | 2026-12-27 |
| 77 | spread | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 14-35 (-45.3%) | 0-0 | 0-0 | 2026-12-27 |

## BENCH (28)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 78 | total | `pin_move` | Pinnacle moved this way | 401-366 (-0.2%) | +8.4u | 202-195 (-2.7%) | 0-0 | 0-0 | 2026-11-21 |
| 79 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 312-276 (-0.8%) | +2.4u | 163-150 (-2.5%) | 0-0 | 0-0 | 2026-11-21 |
| 80 | spread | `money_level` | majority of the money | 607-564 (-1.4%) | -2.6u | 320-335 (-7.1%) | 0-0 | 0-0 | 2026-11-21 |
| 81 | total | `follow_move` | FanDuel moved this way | 573-544 (-2.0%) | +0.8u | 301-305 (-5.0%) | 0-0 | 0-0 | 2026-11-21 |
| 82 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 240-233 (-2.4%) | +1.0u | 88-108 (-14.0%) | 0-0 | 0-0 | 2026-11-21 |
| 83 | spread | `follow_move` | FanDuel moved this way | 463-450 (-2.7%) | -4.6u | 250-266 (-7.5%) | 0-0 | 0-0 | 2026-11-21 |
| 84 | spread | `pin_move` | Pinnacle moved this way | 376-363 (-2.7%) | -0.9u | 195-216 (-9.3%) | 0-0 | 0-0 | 2026-11-21 |
| 85 | spread | `consensus_gap` | FanDuel better than the other books | 110-101 (-2.9%) | -3.4u | 86-75 (-1.0%) | 0-0 | 0-0 | 2026-11-21 |
| 86 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 118-120 (-4.3%) | +1.1u | 47-47 (-3.7%) | 0-0 | 0-0 | 2026-11-21 |
| 87 | total | `sharp_gap` | money % above ticket % | 616-624 (-5.1%) | -8.5u | 328-345 (-6.8%) | 0-0 | 0-0 | 2026-11-21 |
| 88 | spread | `old_strong` | 3 of the 5 original signals | 47-48 (-5.2%) | -2.9u | 77-78 (-4.3%) | 0-0 | 0-0 | 2026-12-03 |
| 89 | moneyline | `money_level` | majority of the money | 832-356 (-5.2%) | +2.0u | 423-160 (-4.2%) | 0-0 | 0-0 | 2026-11-21 |
| 90 | spread | `money_moving` | money shifting this way | 572-577 (-5.2%) | -2.7u | 326-321 (-4.2%) | 0-0 | 0-0 | 2026-11-21 |
| 91 | total | `fade_public_65` | 65%+ of tickets on the other side | 168-173 (-5.4%) | -0.9u | 587-584 (-3.8%) | 0-0 | 0-0 | 2026-12-13 |
| 92 | spread | `sharp_gap` | money % above ticket % | 568-581 (-5.9%) | -2.7u | 329-318 (-3.3%) | 0-0 | 0-0 | 2026-11-21 |
| 93 | total | `money_moving` | money shifting this way | 613-634 (-6.0%) | -8.5u | 323-353 (-8.6%) | 0-0 | 0-0 | 2026-11-21 |
| 94 | spread | `money_delta` | big money swing this way | 183-189 (-6.2%) | -1.0u | 125-128 (-5.6%) | 0-0 | 0-0 | 2026-11-21 |
| 95 | total | `money_level` | majority of the money | 638-663 (-6.9%) | +2.7u | 358-329 (-0.6%) | 0-0 | 0-0 | 2026-11-21 |
| 96 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 60-64 (-7.5%) | -6.7u | 42-44 (-6.8%) | 0-0 | 0-0 | 2026-11-21 |
| 97 | moneyline | `follow_move` | FanDuel moved this way | 548-555 (-7.6%) | -4.6u | 321-205 (-3.8%) | 0-0 | 0-0 | 2026-11-21 |
| 98 | moneyline | `money_delta` | big money swing this way | 125-284 (-8.2%) | -16.1u | 50-169 (-20.4%) | 0-0 | 0-0 | 2026-11-21 |
| 99 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 74-197 (-9.7%) | -2.0u | 39-77 (+17.1%) | 0-0 | 0-0 | 2026-11-21 |
| 100 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 149-374 (-10.7%) | -7.2u | 54-110 (-1.5%) | 0-0 | 0-0 | 2026-11-21 |
| 101 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 96-246 (-11.7%) | -8.0u | 39-80 (+1.9%) | 0-0 | 0-0 | 2026-11-21 |
| 102 | moneyline | `consensus_gap` | FanDuel better than the other books | 322-264 (-11.7%) | -7.1u | 141-279 (-20.0%) | 0-0 | 0-0 | 2026-11-21 |
| 103 | moneyline | `money_moving` | money shifting this way | 478-617 (-11.8%) | -9.9u | 214-321 (-8.3%) | 0-0 | 0-0 | 2026-11-21 |
| 104 | moneyline | `sharp_gap` | money % above ticket % | 476-624 (-11.9%) | -9.9u | 206-331 (-10.0%) | 0-0 | 0-0 | 2026-11-21 |
| 105 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 73-268 (-27.6%) | -17.7u | 361-970 (-13.2%) | 0-0 | 0-0 | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 0-0 | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 0-0 | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 0-0 | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 0-0 | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 0-0 | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 0-0 | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 0-0 | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 0-0 | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 0-0 | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 0-0 | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 0-0 | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-0 | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 0-0 | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 0-0 | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 0-0 | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-28T22:00 | CHSO@ODU | Charleston Southern Buccaneers ML +500 | `old_strong` 52-85 (+25.4%) | pin_move, justin_fade+line+pin, justin_quiet_money+pin, justin_fade+line+pin+limit, pin_holding, justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, money_delta, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-29T01:00 | UWF@TARL | West Florida Argonauts ML +290 | `old_strong` 52-85 (+25.4%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, pin_rlm, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-29T01:00 | UWF@TARL | Under 139.5 (-105) | `old_strong` 80-57 (+12.1%) | pin_rlm, money_delta, rlm_ratio, pin_holding+good_number, justin_quiet_money+pin, pin_holding, justin_quiet_money, fade_public_85_100, justin_fade+line+pin, justin_fade+line, pin_move, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-29T00:30 | STET@CARK | Under 156.5 (-105) | `pin_rlm` 129-102 (+7.2%) | money_delta, pin_holding+good_number, pin_holding, fade_public_75_84, pin_move, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-29T03:00 | COR@WASH | Washington Huskies ML -2000 | `pin_move` 241-257 (+6.1%) | pin_holding, with_public_85_100, public_75, public_65, money_level, follow_move | yes |
| LEAD | 2026-12-29T00:00 | WEBB@UK | Over 145.5 (-115) | `consensus_gap` 162-126 (+6.4%) | pin_value, with_public_85_100, public_75, public_65, money_moving, money_level | yes |
| LEAD | 2026-12-29T00:00 | JKST@MISS | Over 139.5 (-114) | `consensus_gap` 162-126 (+6.4%) | with_public_85_100, public_75, public_65, money_level | yes |
| LEAD | 2026-12-29T01:00 | ULM@OKLA | Over 142.5 (-115) | `consensus_gap` 162-126 (+6.4%) | public_75, public_65, with_public_75_84, money_moving, money_level | yes |
| LEAD | 2026-12-29T23:00 | SYR@FSU | Under 156.5 (-110) | `consensus_gap` 162-126 (+6.4%) | money_delta, rlm_ratio, justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-30T00:00 | DRKE@INST | Over 140.5 (-115) | `consensus_gap` 162-126 (+6.4%) | - |  |
| LEAD | 2026-12-30T00:00 | IONA@MRMK | Over 127.5 (-110) | `consensus_gap` 162-126 (+6.4%) | - | yes |
| LEAD | 2026-12-30T00:00 | QUIN@RID | Over 142.5 (-115) | `consensus_gap` 162-126 (+6.4%) | - | yes |
| LEAD | 2026-12-30T00:00 | SIE@FAIR | Under 165.5 (-110) | `consensus_gap` 162-126 (+6.4%) | - |  |
| LEAD | 2026-12-30T01:00 | NEOM@KSU | Over 149.5 (-115) | `consensus_gap` 162-126 (+6.4%) | - |  |
| LEAD | 2026-12-30T01:00 | ORU@TCU | Over 152.5 (-115) | `consensus_gap` 162-126 (+6.4%) | - |  |
| LEAD | 2026-12-30T01:00 | UTSA@MINN | Over 145.5 (-115) | `consensus_gap` 162-126 (+6.4%) | - | yes |
| LEAD | 2026-12-30T01:00 | DEN@COLO | Over 144.5 (-110) | `consensus_gap` 162-126 (+6.4%) | - | yes |
| LEAD | 2026-12-30T01:00 | UIC@MURR | Under 152.5 (-110) | `consensus_gap` 162-126 (+6.4%) | - |  |
| LEAD | 2026-12-30T02:00 | SIU@ASU | Under 147.5 (-110) | `consensus_gap` 162-126 (+6.4%) | - |  |
| LEAD | 2026-12-30T03:00 | SDST@NEV | Over 148.5 (-110) | `consensus_gap` 162-126 (+6.4%) | follow_move |  |
| LEAD | 2026-12-30T03:00 | SAM@ALA | Under 171.5 (-110) | `consensus_gap` 162-126 (+6.4%) | - | yes |
| COOLING | 2026-12-28T22:00 | CHSO@ODU | Over 145.5 (-115) | `pin_value` 366-306 (+3.3%) | with_public_85_100, public_75, public_65, follow_move, money_moving, money_level | yes |
| COOLING | 2026-12-29T00:30 | CAMP@MSST | Over 152.5 (-110) | `pin_value` 366-306 (+3.3%) | public_75, public_65, with_public_75_84, sharp_gap, money_level | yes |
| COOLING | 2026-12-29T03:00 | COR@WASH | Under 161.5 (-110) | `pin_value` 366-306 (+3.3%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2026-12-29T00:30 | STET@CARK | Stetson Hatters +13.5 (-106) | `fade_public_65` 71-62 (+2.4%) | fade_public_85_100, money_moving, sharp_gap | yes |
| LEAD | 2026-12-29T01:00 | WSU@LSU | Washington State Cougars +19.5 (-110) | `fade_public_65` 71-62 (+2.4%) | fade_public_65_74, money_moving, sharp_gap, money_delta | yes |
| LEAD | 2026-12-29T01:00 | UWF@TARL | West Florida Argonauts +8.5 (-110) | `fade_public_65` 71-62 (+2.4%) | fade_public_65_74, money_moving, sharp_gap | yes |
| LEAD | 2026-12-29T17:00 | UVA@CLEM | Clemson Tigers +10.5 (-120) | `fade_public_65` 71-62 (+2.4%) | fade_public_65_74 | yes |
| LEAD | 2026-12-30T03:00 | SDSU@UCLA | San Diego State Aztecs +9.5 (-114) | `fade_public_65` 71-62 (+2.4%) | fade_public_65_74, money_level, money_moving, sharp_gap | yes |
| COOLING | 2026-12-29T00:00 | JKST@MISS | Under 139.5 (-106) | `money_delta` 246-219 (+1.4%) | rlm_ratio, justin_quiet_money, fade_public_85_100, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2026-12-29T00:30 | MVSU@TTU | Under 133.5 (-110) | `money_delta` 246-219 (+1.4%) | rlm_ratio, justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2026-12-29T01:00 | WSU@LSU | Under 151.5 (-110) | `rlm_ratio` 196-176 (+1.1%) | justin_quiet_money, fade_public_75_84, justin_fade+line, follow_move, rlm_quiet, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-29T17:00 | UVA@CLEM | Under 138.5 (-108) | `rlm_ratio` 196-176 (+1.1%) | justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T01:00 | NCST@MIA | Under 153.5 (-110) | `rlm_ratio` 196-176 (+1.1%) | justin_quiet_money, fade_public_65_74, justin_fade+line, follow_move, rlm_quiet, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T03:00 | COR@WASH | Cornell Big Red ML +1000 | `auto_consensus_gap+fade60+pin_hold` 0-0 | fade_public_85_100, money_delta, consensus_gap, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-28T22:00 | CHSO@ODU | Charleston Southern Buccaneers +11.5 (-110) | `justin_quiet_money+pin` 0-0 | justin_quiet_money, fade_public_50_59, pin_holding+good_number, pin_holding, pin_value, money_level, follow_move, pin_move, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2026-12-29T00:30 | MVSU@TTU | Over 133.5 (-110) | `pin_holding+good_number` 0-0 | pin_holding, with_public_85_100, public_75, public_65, pin_move, money_level | yes |
| TRIAL | 2026-12-29T02:00 | IW@ARIZ | Over 153.5 (-110) | `pin_holding+good_number` 0-0 | pin_holding, with_public_85_100, public_75, public_65, pin_move, follow_move, money_moving, money_level | yes |
| TRIAL | 2026-12-29T03:00 | COR@WASH | Over 161.5 (-110) | `pin_holding` 0-0 | public_65, with_public_65_74, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-29T00:00 | WEBB@UK | Under 145.5 (-105) | `justin_quiet_money` 0-0 | fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T01:00 | ULM@OKLA | Under 142.5 (-105) | `justin_quiet_money` 0-0 | fade_public_75_84, justin_fade+line, follow_move, rlm_quiet, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T00:30 | CAMP@MSST | Under 152.5 (-110) | `fade_public_75_84` 0-0 | justin_fade+line, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-28T22:00 | CHSO@ODU | Old Dominion Monarchs ML -690 | `with_public_85_100` 0-0 | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-29T00:30 | CAMP@MSST | Mississippi State Bulldogs ML -3000 | `with_public_85_100` 0-0 | public_75, public_65, money_level, follow_move, money_moving | yes |
| TRIAL | 2026-12-29T00:30 | STET@CARK | Central Arkansas Bears ML -1200 | `with_public_85_100` 0-0 | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-29T01:00 | ULM@OKLA | Oklahoma Sooners ML -20000 | `with_public_85_100` 0-0 | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T01:00 | WSU@LSU | LSU Tigers ML -3500 | `with_public_85_100` 0-0 | public_75, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T01:00 | UWF@TARL | Tarleton State Texans ML -375 | `with_public_85_100` 0-0 | public_75, public_65, money_level, money_moving | yes |
| TRIAL | 2026-12-29T17:00 | UVA@CLEM | Virginia Cavaliers ML -520 | `with_public_85_100` 0-0 | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Miami (FL) Hurricanes ML -550 | `with_public_85_100` 0-0 | public_75, public_65, money_level, consensus_gap, money_moving | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | UCLA Bruins ML -450 | `with_public_85_100` 0-0 | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-29T01:00 | UWF@TARL | Over 139.5 (-115) | `with_public_85_100` 0-0 | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-29T17:00 | UVA@CLEM | Over 138.5 (-112) | `with_public_85_100` 0-0 | public_75, public_65, money_moving, money_level | yes |
| TRIAL | 2026-12-29T23:00 | SYR@FSU | Over 156.5 (-110) | `with_public_85_100` 0-0 | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | Over 148.5 (-114) | `with_public_85_100` 0-0 | public_75, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-28T22:00 | CHSO@ODU | Old Dominion Monarchs -11.5 (-110) | `with_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-29T00:00 | WEBB@UK | Kentucky Wildcats -30.5 (-110) | `with_public_50_59` 0-0 | money_level, sharp_gap | yes |
| TRIAL | 2026-12-29T00:00 | JKST@MISS | Ole Miss Rebels -33.5 (-110) | `with_public_50_59` 0-0 | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T00:30 | CAMP@MSST | Mississippi State Bulldogs -18.5 (-106) | `with_public_50_59` 0-0 | money_level, follow_move, sharp_gap | yes |
| TRIAL | 2026-12-29T00:30 | MVSU@TTU | Texas Tech Red Raiders -37.5 (-110) | `with_public_50_59` 0-0 | pin_holding+good_number, pin_holding, pin_value, money_level, follow_move, pin_move | yes |
| TRIAL | 2026-12-29T01:00 | ULM@OKLA | Oklahoma Sooners -27.5 (-110) | `with_public_50_59` 0-0 | follow_move | yes |
| TRIAL | 2026-12-29T02:00 | IW@ARIZ | Arizona Wildcats -36.5 (-118) | `with_public_50_59` 0-0 | money_level, sharp_gap | yes |
| TRIAL | 2026-12-29T23:00 | SYR@FSU | Syracuse Orange -1.5 (-100) | `with_public_50_59` 0-0 | follow_move, money_moving | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | North Carolina State Wolfpack +10.5 (-118) | `with_public_50_59` 0-0 | money_moving | yes |
| TRIAL | 2026-12-29T00:30 | STET@CARK | Over 156.5 (-115) | `public_75` 0-0 | public_65, with_public_75_84, money_level | yes |
| TRIAL | 2026-12-29T01:00 | WSU@LSU | Over 151.5 (-110) | `public_75` 0-0 | public_65, with_public_75_84, money_moving, money_level | yes |
| TRIAL | 2026-12-29T01:00 | WSU@LSU | LSU Tigers -19.5 (-110) | `with_public_65_74` 0-0 | public_65, money_level | yes |
| TRIAL | 2026-12-29T01:00 | UWF@TARL | Tarleton State Texans -8.5 (-110) | `with_public_65_74` 0-0 | public_65, money_level, pin_move | yes |
| TRIAL | 2026-12-29T17:00 | UVA@CLEM | Virginia Cavaliers -10.5 (-102) | `with_public_65_74` 0-0 | public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | UCLA Bruins -9.5 (-106) | `with_public_65_74` 0-0 | public_65 | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Over 153.5 (-110) | `public_65` 0-0 | with_public_65_74, money_level | yes |
| TRIAL | 2026-12-29T00:00 | WEBB@UK | Gardner-Webb Runnin' Bulldogs +30.5 (-110) | `fade_public_50_59` 0-0 | pin_value, follow_move, rlm_quiet, money_moving | yes |
| TRIAL | 2026-12-29T00:00 | JKST@MISS | Jackson State Tigers +33.5 (-110) | `fade_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-29T00:30 | CAMP@MSST | Campbell Fighting Camels +18.5 (-114) | `fade_public_50_59` 0-0 | money_moving | yes |
| TRIAL | 2026-12-29T00:30 | MVSU@TTU | Mississippi Valley State Delta Devils +37.5 (-110) | `fade_public_50_59` 0-0 | money_moving, money_delta | yes |
| TRIAL | 2026-12-29T01:00 | ULM@OKLA | Louisiana-Monroe Warhawks +27.5 (-110) | `fade_public_50_59` 0-0 | money_level, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2026-12-29T02:00 | IW@ARIZ | Incarnate Word Cardinals +36.5 (-104) | `fade_public_50_59` 0-0 | follow_move, money_moving, money_delta | yes |
| TRIAL | 2026-12-29T23:00 | SYR@FSU | Florida State Seminoles +1.5 (-122) | `fade_public_50_59` 0-0 | money_level, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Miami (FL) Hurricanes -10.5 (-104) | `fade_public_50_59` 0-0 | money_level, sharp_gap | yes |
| TRIAL | 2026-12-28T22:00 | CHSO@ODU | Under 145.5 (-105) | `fade_public_85_100` 0-0 | sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T02:00 | IW@ARIZ | Under 153.5 (-110) | `fade_public_85_100` 0-0 | sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | Under 148.5 (-106) | `fade_public_85_100` 0-0 | fade_public_65 | yes |
| TRIAL | 2026-12-29T03:00 | COR@WASH | Washington Huskies -15.5 (-120) | `pin_holding+good_number` 0-0 | pin_holding, pin_value, money_level, follow_move, pin_move, consensus_gap, money_moving, sharp_gap |  |
| TRIAL | 2026-12-29T17:00 | UVA@CLEM | Clemson Tigers ML +390 | `justin_quiet_money` 0-0 | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | North Carolina State Wolfpack ML +420 | `justin_quiet_money` 0-0 | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | San Diego State Aztecs ML +340 | `justin_quiet_money` 0-0 | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T01:00 | WSU@LSU | Washington State Cougars ML +1400 | `justin_fade+line` 0-0 | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-29T00:30 | STET@CARK | Central Arkansas Bears -13.5 (-114) | `public_65` 0-0 | public_75, with_public_85_100, pin_value, money_level | yes |
| TRIAL | 2026-12-29T00:30 | CAMP@MSST | Campbell Fighting Camels ML +1280 | `fade_public_85_100` 0-0 | consensus_gap, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T00:30 | STET@CARK | Stetson Hatters ML +740 | `fade_public_85_100` 0-0 | money_moving, fade_public_65 | yes |
| TRIAL | 2026-12-29T01:00 | ULM@OKLA | Louisiana-Monroe Warhawks ML +3500 | `fade_public_85_100` 0-0 | consensus_gap, fade_public_65 | yes |
| BENCH | 2026-12-29T19:00 | HARV@BRY | Under 133.5 (-110) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T00:00 | SEA@ILL | Under 168.5 (-105) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T00:00 | IONA@MRMK | Under 127.5 (-110) | `follow_move` 573-544 (-2.0%) | - | yes |
| BENCH | 2026-12-30T00:00 | QUIN@RID | Under 142.5 (-105) | `follow_move` 573-544 (-2.0%) | - | yes |
| BENCH | 2026-12-30T01:00 | UTSA@MINN | Under 145.5 (-105) | `follow_move` 573-544 (-2.0%) | - | yes |
| BENCH | 2026-12-30T01:00 | DEN@COLO | Under 144.5 (-110) | `follow_move` 573-544 (-2.0%) | - | yes |
| BENCH | 2026-12-30T01:00 | PENN@MSU | Over 151.5 (-110) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T02:00 | PAC@USU | Under 151.5 (-105) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T02:00 | FRES@UCI | Over 149.5 (-110) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T03:00 | PRIN@SMC | Under 152.5 (-110) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T03:00 | SAM@ALA | Over 171.5 (-110) | `follow_move` 573-544 (-2.0%) | - | yes |
| BENCH | 2026-12-30T03:00 | YALE@SF | Under 133.5 (-105) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T03:00 | PEPP@LMU | Under 145.5 (-110) | `follow_move` 573-544 (-2.0%) | - |  |
| BENCH | 2026-12-30T00:00 | QUIN@RID | Quinnipiac Bobcats -5.5 (-102) | `follow_move` 463-450 (-2.7%) | - |  |
| BENCH | 2026-12-30T01:00 | ILST@EVAN | Illinois State Redbirds -7.5 (-102) | `follow_move` 463-450 (-2.7%) | - | yes |
| BENCH | 2026-12-30T01:00 | PENN@MSU | Michigan State Spartans -23.5 (-110) | `follow_move` 463-450 (-2.7%) | - |  |
| BENCH | 2026-12-30T03:00 | SDST@NEV | Nevada Wolf Pack -17.5 (-120) | `follow_move` 463-450 (-2.7%) | - |  |
| BENCH | 2026-12-30T03:00 | SAM@ALA | Samford Bulldogs +26.5 (-102) | `follow_move` 463-450 (-2.7%) | - |  |
| BENCH | 2026-12-30T03:00 | YALE@SF | Yale Bulldogs +5.5 (-102) | `follow_move` 463-450 (-2.7%) | - |  |
| BENCH | 2026-12-29T19:00 | HARV@BRY | Bryant Bulldogs +2.5 (-120) | `consensus_gap` 110-101 (-2.9%) | - |  |
| BENCH | 2026-12-30T00:00 | DRKE@INST | Indiana State Sycamores +5.5 (-120) | `consensus_gap` 110-101 (-2.9%) | - |  |
| BENCH | 2026-12-30T01:00 | NEOM@KSU | Kansas State Wildcats -17.5 (-110) | `consensus_gap` 110-101 (-2.9%) | - |  |
| BENCH | 2026-12-30T01:00 | ILST@EVAN | Evansville Purple Aces +7.5 (-120) | `consensus_gap` 110-101 (-2.9%) | - | yes |
| BENCH | 2026-12-30T02:00 | VALP@BRAD | Bradley Braves +4.5 (-120) | `consensus_gap` 110-101 (-2.9%) | - |  |
| BENCH | 2026-12-29T23:00 | SYR@FSU | Florida State Seminoles ML -108 | `money_level` 832-356 (-5.2%) | money_moving, sharp_gap | yes |
| BENCH | 2026-12-29T19:00 | HARV@BRY | Bryant Bulldogs ML +108 | `follow_move` 548-555 (-7.6%) | - | yes |
| BENCH | 2026-12-29T23:00 | SYR@FSU | Syracuse Orange ML -110 | `follow_move` 548-555 (-7.6%) | - | yes |
| BENCH | 2026-12-30T00:00 | IONA@MRMK | Iona Gaels ML +155 | `follow_move` 548-555 (-7.6%) | - |  |
| BENCH | 2026-12-30T00:00 | QUIN@RID | Quinnipiac Bobcats ML -210 | `follow_move` 548-555 (-7.6%) | consensus_gap |  |
| BENCH | 2026-12-30T00:00 | MRST@MSM | Mount St. Mary's Mountaineers ML -104 | `follow_move` 548-555 (-7.6%) | - | yes |
| BENCH | 2026-12-30T00:00 | SIE@FAIR | Fairfield Stags ML +134 | `follow_move` 548-555 (-7.6%) | - | yes |
| BENCH | 2026-12-30T01:00 | DEN@COLO | Denver Pioneers ML +1100 | `follow_move` 548-555 (-7.6%) | - |  |
| BENCH | 2026-12-30T01:00 | ILST@EVAN | Illinois State Redbirds ML -295 | `follow_move` 548-555 (-7.6%) | - |  |
| BENCH | 2026-12-30T01:00 | PENN@MSU | Michigan State Spartans ML -8000 | `follow_move` 548-555 (-7.6%) | - | yes |
| BENCH | 2026-12-30T03:00 | SDST@NEV | Nevada Wolf Pack ML -3000 | `follow_move` 548-555 (-7.6%) | - |  |
| BENCH | 2026-12-29T19:00 | HARV@BRY | Harvard Crimson ML -130 | `consensus_gap` 322-264 (-11.7%) | - | yes |
| BENCH | 2026-12-30T00:00 | DRKE@INST | Drake Bulldogs ML -205 | `consensus_gap` 322-264 (-11.7%) | - |  |
| BENCH | 2026-12-30T00:00 | UNI@BEL | Belmont Bruins ML -300 | `consensus_gap` 322-264 (-11.7%) | - |  |
| BENCH | 2026-12-30T00:00 | MRST@MSM | Marist Red Foxes ML -115 | `consensus_gap` 322-264 (-11.7%) | - | yes |
| BENCH | 2026-12-30T00:00 | SIE@FAIR | Siena Saints ML -160 | `consensus_gap` 322-264 (-11.7%) | - | yes |
| BENCH | 2026-12-30T01:00 | PENN@MSU | Pennsylvania Quakers ML +2200 | `consensus_gap` 322-264 (-11.7%) | - | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
