# CBB methods, ranked

Generated 2026-12-31 00:09 UTC by `methods.py` from 2089 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (17)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 53-94 (+18.6%) | -7.7u COOLING | 81-143 (-2.0%) | 2-10 (-52.8%) | 1-9 (-75.8%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 90-64 (+12.3%) | +3.1u | 158-159 (-4.3%) | 8-6 (+9.8%) | 8-5 (+18.7%) | 2026-12-03 |
| 3 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 59-41 (+12.4%) | +6.5u | 25-24 (-2.5%) | 7-4 (+20.0%) | 7-4 (+20.4%) | 2026-11-21 |
| 4 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 19-11 (+20.0%) | +2.8u | 365-372 (-5.7%) | 21-16 (+7.1%) | 19-10 (+23.5%) | 2026-12-27 |
| 5 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 137-106 (+8.2%) | +3.0u | 77-66 (+3.2%) | 7-6 (+3.1%) | 7-4 (+22.3%) | 2026-11-21 |
| 6 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 22-14 (+16.0%) | +0.9u | 456-476 (-6.4%) | 21-18 (+1.7%) | 20-14 (+11.0%) | 2026-12-27 |
| 7 | spread | `fade_public_65` | 65%+ of tickets on the other side | 92-74 (+5.9%) | +0.9u | 284-254 (+1.0%) | 21-19 (-0.5%) | 18-12 (+14.1%) | 2026-12-13 |
| 8 | moneyline | `pin_move` | Pinnacle moved this way | 248-272 (+4.6%) | -4.2u COOLING | 104-106 (+1.8%) | 9-14 (-7.5%) | 6-14 (-26.9%) | 2026-11-21 |
| 9 | total | `pin_value` | FanDuel's number better than Pinnacle's | 386-322 (+3.4%) | +8.4u | 181-161 (+0.5%) | 22-26 (-13.1%) | 25-17 (+13.0%) | 2026-11-21 |
| 10 | total | `consensus_gap` | FanDuel better than the other books | 169-140 (+3.4%) | -8.7u COOLING | 107-102 (-3.3%) | 24-21 (+0.9%) | 10-5 (+25.8%) | 2026-11-21 |
| 11 | total | `money_delta` | big money swing this way | 265-232 (+2.2%) | +4.9u | 147-135 (-0.2%) | 24-17 (+12.3%) | 14-10 (+11.9%) | 2026-11-21 |
| 12 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 208-185 (+1.5%) | +1.0u | 122-104 (+3.4%) | 15-14 (-1.3%) | 11-10 (+0.2%) | 2026-11-21 |
| 13 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 20-17 (+3.8%) | -2.9u COOLING | 501-457 (-0.1%) | 17-17 (-4.7%) | 18-15 (+4.4%) | 2026-12-27 |
| 14 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 330-285 (+0.3%) | +8.0u | 163-150 (-2.5%) | 23-18 (+5.0%) | 22-7 (+42.2%) | 2026-11-21 |
| 15 | spread | `old_strong` | 3 of the 5 original signals | 56-50 (+1.0%) | +6.5u | 77-78 (-4.3%) | 5-3 (+17.6%) | 5-2 (+35.4%) | 2026-12-03 |
| 16 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 27-68 (+0.3%) | -11.1u COOLING | 18-55 (+13.5%) | 1-3 (+85.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 17 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 18-16 (+1.3%) | +1.0u | 390-395 (-5.0%) | 23-13 (+22.3%) | 22-12 (+24.2%) | 2026-12-27 |

## TRIAL (51)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 18 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 11-2 (+60.4%) | +7.8u | 123-100 (+5.6%) | 7-2 (+47.0%) | 7-2 (+47.8%) | 2026-12-27 |
| 19 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 12-6 (+26.5%) | +4.8u | 193-178 (-0.5%) | 8-8 (-5.9%) | 7-5 (+10.8%) | 2026-12-27 |
| 20 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 10-5 (+26.1%) | +3.9u | 224-226 (-4.8%) | 12-15 (-15.5%) | 6-6 (-4.5%) | 2026-12-27 |
| 21 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-5 (+20.5%) | +2.9u | 35-14 (+36.7%) | 12-7 (+18.9%) | 9-6 (+13.6%) | 2026-12-27 |
| 22 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 5-2 (+37.0%) | +2.6u | 92-79 (+2.9%) | 11-7 (+17.4%) | 3-2 (+14.6%) | 2026-12-27 |
| 23 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 2-0 (+110.0%) | +2.2u | 38-35 (+5.0%) | 4-1 (+65.2%) | 3-0 (+109.3%) | 2026-12-27 |
| 24 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 4-5 (+23.5%) | +2.1u | 138-133 (+4.1%) | 6-8 (+4.0%) | 3-5 (-35.7%) | 2026-12-27 |
| 25 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 2-0 (+89.8%) | +1.8u | 32-33 (-8.7%) | 2-1 (+26.0%) | 2-0 (+89.8%) | 2026-12-27 |
| 26 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 13-10 (+9.1%) | +3.1u | 209-207 (-3.6%) | 18-14 (+8.1%) | 9-8 (+2.1%) | 2026-12-27 |
| 27 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 5-3 (+19.7%) | +1.6u | 173-137 (+6.6%) | 9-7 (+7.6%) | 5-3 (+20.3%) | 2026-12-27 |
| 28 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 16-13 (+5.5%) | +2.9u | 392-339 (+2.2%) | 18-14 (+7.2%) | 14-10 (+11.6%) | 2026-12-27 |
| 29 | spread | `with_public_60_64` | 60-64% of tickets on this side | 4-2 (+24.3%) | +1.5u | 170-148 (+1.6%) | 9-11 (-15.1%) | 5-1 (+58.1%) | 2026-12-27 |
| 30 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 8-6 (+9.7%) | +1.4u | 218-193 (+1.7%) | 7-6 (+3.1%) | 7-4 (+22.3%) | 2026-12-27 |
| 31 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 14-12 (+3.2%) | +1.0u | 386-360 (-0.9%) | 19-15 (+6.7%) | 16-12 (+9.9%) | 2026-12-27 |
| 32 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 3-1 (+25.4%) | +1.0u | 99-80 (-4.6%) | 3-1 (+26.6%) | 2-1 (+10.2%) | 2026-12-27 |
| 33 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+98.0%) | +1.0u | 13-20 (-21.0%) | 2-2 (+5.5%) | 0-0 | 2026-12-27 |
| 34 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 2-1 (+29.9%) | +0.9u | 66-73 (-8.9%) | 1-1 (-2.9%) | 1-1 (-2.9%) | 2026-12-27 |
| 35 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 2-1 (+27.3%) | +0.8u | 73-39 (+24.7%) | 6-3 (+26.8%) | 2-0 (+88.9%) | 2026-12-28 |
| 36 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 6-5 (+6.0%) | +0.7u | 142-146 (-5.3%) | 6-5 (+5.0%) | 5-4 (+7.9%) | 2026-12-27 |
| 37 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 3-2 (+14.5%) | +0.7u | 98-54 (+22.8%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-28 |
| 38 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 14-13 (-0.9%) | +1.1u | 365-375 (-5.2%) | 19-21 (-8.7%) | 16-16 (-4.2%) | 2026-12-27 |
| 39 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 1-1 (+12.5%) | +0.2u | 44-109 (+28.0%) | 3-3 (+94.8%) | 0-2 (-100.0%) | 2026-12-27 |
| 40 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 13-13 (-3.4%) | -2.6u | 292-307 (-6.3%) | 22-17 (+8.0%) | 15-14 (+0.0%) | 2026-12-27 |
| 41 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 5-5 (-4.5%) | -0.5u | 181-175 (-2.5%) | 15-14 (-0.9%) | 6-7 (-11.2%) | 2026-12-27 |
| 42 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-1 (-4.5%) | -0.1u | 71-55 (+8.5%) | 1-2 (-38.9%) | 1-1 (-8.4%) | 2026-12-27 |
| 43 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 36-30 (+5.3%) | 1-1 (-8.4%) | 1-0 (+83.3%) | 2026-12-27 |
| 47 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 2-2 (-4.5%) | -0.2u | 96-76 (+7.1%) | 10-7 (+11.7%) | 3-0 (+90.7%) | 2026-12-27 |
| 48 | spread | `with_public_75_84` | 75-84% of tickets on this side | 2-2 (-5.6%) | -0.2u | 76-96 (-16.4%) | 7-10 (-22.2%) | 0-3 (-100.0%) | 2026-12-27 |
| 49 | total | `with_public_65_74` | 65-74% of tickets on this side | 5-5 (-5.7%) | -0.6u | 175-181 (-6.3%) | 14-15 (-8.2%) | 7-6 (+2.2%) | 2026-12-27 |
| 50 | total | `with_public_85_100` | 85-100% of tickets on this side | 13-14 (-8.2%) | -2.8u | 375-365 (-4.0%) | 21-19 (-0.4%) | 16-16 (-4.9%) | 2026-12-27 |
| 51 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 1-2 (-25.0%) | -0.8u | 44-94 (+30.4%) | 3-3 (+94.8%) | 1-3 (-43.8%) | 2026-12-27 |
| 52 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 4-5 (-17.0%) | -1.5u | 84-50 (+18.6%) | 3-4 (-19.5%) | 3-4 (-19.5%) | 2026-12-28 |
| 53 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 20-13 (+11.8%) | 2-2 (-8.0%) | 0-0 | 2026-12-27 |
| 54 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 1-3 (-43.8%) | -1.8u | 80-99 (+0.3%) | 1-3 (-46.0%) | 1-2 (-25.0%) | 2026-12-27 |
| 55 | total | `with_public_50_59` | 50-59% of tickets on this side | 3-5 (-27.9%) | -2.2u | 137-173 (-15.7%) | 7-9 (-16.4%) | 3-5 (-28.9%) | 2026-12-27 |
| 56 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 2-4 (-35.2%) | -2.1u | 148-170 (-10.9%) | 11-9 (+5.6%) | 1-5 (-67.9%) | 2026-12-27 |
| 57 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 2-4 (-35.5%) | -2.1u | 128-113 (+2.3%) | 3-7 (-42.3%) | 1-5 (-69.5%) | 2026-12-27 |
| 58 | total | `with_public_75_84` | 75-84% of tickets on this side | 10-13 (-17.7%) | -4.8u | 207-209 (-5.5%) | 14-18 (-17.1%) | 8-9 (-11.3%) | 2026-12-27 |
| 59 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-2 (-100.0%) | -2.0u | 26-81 (+33.0%) | 1-1 (+270.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 60 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-2 (-100.0%) | -2.0u | 33-32 (+0.0%) | 1-2 (-32.7%) | 0-2 (-100.0%) | 2026-12-27 |
| 61 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-2 (-100.0%) | -2.0u | 35-38 (-12.4%) | 1-4 (-61.8%) | 0-3 (-100.0%) | 2026-12-27 |
| 62 | total | `with_public_60_64` | 60-64% of tickets on this side | 2-5 (-44.2%) | -3.1u | 79-92 (-12.0%) | 7-11 (-25.8%) | 2-3 (-23.6%) | 2026-12-27 |
| 63 | spread | `public_75` | 75%+ of tickets on this side | 7-11 (-25.6%) | -4.6u | 90-131 (-22.8%) | 11-16 (-22.7%) | 6-12 (-35.8%) | 2026-12-27 |
| 64 | spread | `with_public_85_100` | 85-100% of tickets on this side | 5-9 (-31.3%) | -4.4u | 14-35 (-45.3%) | 7-12 (-29.5%) | 6-9 (-22.9%) | 2026-12-27 |
| 65 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 6-13 (-29.8%) | -5.7u | 266-297 (+2.8%) | 9-14 (-7.5%) | 5-10 (-18.7%) | 2026-12-27 |
| 66 | spread | `with_public_65_74` | 65-74% of tickets on this side | 5-10 (-38.4%) | -5.8u | 226-224 (-4.6%) | 15-12 (+4.8%) | 6-6 (-7.1%) | 2026-12-27 |
| 67 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-6 (-64.9%) | -4.5u | 99-157 (+21.0%) | 2-6 (-29.1%) | 1-6 (-65.4%) | 2026-12-27 |
| 68 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-6 (-100.0%) | -6.0u | 82-140 (+15.9%) | 2-6 (-29.1%) | 1-5 (-59.7%) | 2026-12-27 |
| 69 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-6 (-100.0%) | -6.0u | 70-128 (+13.5%) | 2-6 (-29.1%) | 0-5 (-100.0%) | 2026-12-27 |
| 70 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 4-18 (-50.5%) | -9.1u | 193-473 (-8.8%) | 4-23 (-57.4%) | 3-20 (-61.4%) | 2026-12-27 |
| 71 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-11 (-72.9%) | -8.8u | 149-344 (-8.4%) | 2-16 (-68.8%) | 2-13 (-62.2%) | 2026-12-27 |

## BENCH (34)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 72 | total | `pin_move` | Pinnacle moved this way | 425-389 (-0.3%) | +1.0u | 202-195 (-2.7%) | 19-19 (-4.7%) | 21-17 (+5.7%) | 2026-11-21 |
| 73 | spread | `money_level` | majority of the money | 645-600 (-1.5%) | +4.6u | 320-335 (-7.1%) | 37-32 (+1.1%) | 38-31 (+4.5%) | 2026-11-21 |
| 74 | total | `follow_move` | FanDuel moved this way | 608-575 (-1.8%) | -0.8u | 301-305 (-5.0%) | 37-33 (+0.9%) | 34-28 (+4.9%) | 2026-11-21 |
| 75 | spread | `consensus_gap` | FanDuel better than the other books | 117-105 (-1.9%) | -3.4u | 86-75 (-1.0%) | 18-17 (-5.4%) | 11-3 (+45.9%) | 2026-11-21 |
| 76 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 71-67 (-1.8%) | +4.6u | 42-44 (-6.8%) | 6-7 (-12.9%) | 6-4 (+13.9%) | 2026-11-21 |
| 77 | spread | `pin_move` | Pinnacle moved this way | 401-383 (-2.3%) | +0.8u | 195-216 (-9.3%) | 21-18 (+1.9%) | 21-18 (+1.9%) | 2026-11-21 |
| 78 | moneyline | `public_75` | 75%+ of tickets on this side | 46-8 (-1.5%) | +0.3u | 1203-396 (-4.0%) | 47-8 (-0.4%) | 46-8 (-1.5%) | 2026-12-27 |
| 79 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 255-248 (-2.5%) | -2.6u | 88-108 (-14.0%) | 23-18 (+7.3%) | 15-15 (-3.3%) | 2026-11-21 |
| 80 | spread | `follow_move` | FanDuel moved this way | 492-477 (-2.6%) | -1.0u | 250-266 (-7.5%) | 29-31 (-7.4%) | 23-27 (-11.9%) | 2026-11-21 |
| 81 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 43-7 (-3.6%) | +0.3u | 1104-316 (-3.9%) | 46-7 (+0.0%) | 44-7 (-2.2%) | 2026-12-27 |
| 82 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 123-124 (-4.0%) | -0.8u | 47-47 (-3.7%) | 6-8 (-17.5%) | 4-5 (-15.4%) | 2026-11-21 |
| 83 | total | `fade_public_65` | 65%+ of tickets on the other side | 200-201 (-4.3%) | -0.9u | 587-584 (-3.8%) | 35-36 (-5.6%) | 31-31 (-4.0%) | 2026-12-13 |
| 84 | moneyline | `public_65` | 65%+ of tickets on this side | 46-10 (-5.0%) | +0.3u | 1238-434 (-4.4%) | 48-11 (-3.9%) | 46-11 (-6.7%) | 2026-12-27 |
| 85 | spread | `money_delta` | big money swing this way | 201-202 (-4.9%) | +2.8u | 125-128 (-5.6%) | 17-15 (+1.1%) | 17-10 (+20.8%) | 2026-11-21 |
| 86 | spread | `money_moving` | money shifting this way | 611-613 (-5.0%) | +0.8u | 326-321 (-4.2%) | 43-27 (+16.2%) | 41-29 (+11.2%) | 2026-11-21 |
| 87 | moneyline | `money_level` | majority of the money | 876-370 (-5.6%) | -3.7u | 423-160 (-4.2%) | 48-11 (-3.5%) | 46-13 (-8.7%) | 2026-11-21 |
| 88 | total | `sharp_gap` | money % above ticket % | 648-664 (-5.6%) | -8.6u | 328-345 (-6.8%) | 37-37 (-4.9%) | 41-32 (+7.3%) | 2026-11-21 |
| 89 | spread | `sharp_gap` | money % above ticket % | 607-617 (-5.6%) | +0.8u | 329-318 (-3.3%) | 40-30 (+8.1%) | 40-29 (+9.9%) | 2026-11-21 |
| 90 | total | `money_moving` | money shifting this way | 645-675 (-6.6%) | -8.6u | 323-353 (-8.6%) | 40-34 (+2.8%) | 39-34 (+1.9%) | 2026-11-21 |
| 91 | total | `money_level` | majority of the money | 676-700 (-6.7%) | -4.8u | 358-329 (-0.6%) | 35-40 (-11.3%) | 40-35 (+1.2%) | 2026-11-21 |
| 92 | spread | `with_public_50_59` | 50-59% of tickets on this side | 16-18 (-10.8%) | -2.9u | 395-390 (-4.2%) | 13-23 (-31.6%) | 12-22 (-33.3%) | 2026-12-27 |
| 93 | moneyline | `money_delta` | big money swing this way | 130-297 (-8.1%) | -3.1u | 50-169 (-20.4%) | 5-18 (-27.9%) | 3-12 (-24.7%) | 2026-11-21 |
| 94 | moneyline | `follow_move` | FanDuel moved this way | 570-584 (-9.0%) | -7.8u | 321-205 (-3.8%) | 29-26 (-24.9%) | 23-31 (-41.7%) | 2026-11-21 |
| 95 | total | `public_65` | 65%+ of tickets on this side | 28-32 (-11.4%) | -1.0u | 757-755 (-4.9%) | 36-35 (-3.7%) | 31-31 (-5.2%) | 2026-12-27 |
| 96 | total | `public_75` | 75%+ of tickets on this side | 23-27 (-12.5%) | -1.0u | 582-574 (-4.5%) | 28-29 (-6.8%) | 24-25 (-7.1%) | 2026-12-27 |
| 97 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 75-206 (-10.7%) | -1.6u | 39-77 (+17.1%) | 3-13 (-18.3%) | 2-11 (-35.2%) | 2026-11-21 |
| 98 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 153-392 (-12.3%) | -9.1u | 54-110 (-1.5%) | 4-23 (-57.4%) | 3-21 (-63.0%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 506-645 (-12.4%) | -7.0u | 214-321 (-8.3%) | 32-25 (-11.8%) | 29-25 (-11.9%) | 2026-11-21 |
| 100 | moneyline | `consensus_gap` | FanDuel better than the other books | 338-281 (-13.0%) | -7.1u | 141-279 (-20.0%) | 26-31 (-35.6%) | 17-23 (-40.7%) | 2026-11-21 |
| 101 | moneyline | `sharp_gap` | money % above ticket % | 501-655 (-12.9%) | -7.0u | 206-331 (-10.0%) | 31-27 (-17.0%) | 24-29 (-23.5%) | 2026-11-21 |
| 102 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 97-256 (-13.5%) | -14.4u | 39-80 (+1.9%) | 2-16 (-68.8%) | 2-13 (-62.2%) | 2026-11-21 |
| 103 | spread | `public_65` | 65%+ of tickets on this side | 12-21 (-31.4%) | -3.0u | 316-355 (-10.6%) | 19-21 (-10.4%) | 12-18 (-24.3%) | 2026-12-27 |
| 104 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 83-314 (-29.9%) | -8.9u | 361-970 (-13.2%) | 11-48 (-43.3%) | 11-46 (-42.0%) | 2026-12-13 |
| 105 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 7-43 (-50.1%) | -11.1u | 316-1104 (-19.3%) | 7-46 (-52.5%) | 7-44 (-51.9%) | 2026-12-27 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 3-5 (-27.9%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 2-5 (-44.2%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 5-5 (-5.7%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 10-13 (-17.7%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 13-14 (-8.2%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 16-18 (-10.8%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 4-2 (+24.3%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 5-10 (-38.4%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 2-2 (-5.6%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 5-9 (-31.3%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 2-0 (+89.8%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-1 (-100.0%) | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 0-2 (-100.0%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 3-1 (+25.4%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 43-7 (-3.6%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-31T01:00 | XAV@GTWN | Georgetown Hoyas ML +104 | `old_strong` 53-94 (+18.6%) | pin_move, fade_public_65_74, pin_holding+good_number, pin_holding, justin_fade+line+pin, justin_quiet_money+pin, justin_fade+line+pin+limit, justin_fade+line, justin_quiet_money, money_delta, follow_move, rlm_quiet, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles ML +390 | `old_strong` 53-94 (+18.6%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates ML +1100 | `old_strong` 53-94 (+18.6%) | pin_value, auto_pin_value+fade60+pin_hold, justin_fade+line, justin_quiet_money, follow_move, pin_rlm, rlm_quiet, money_moving, sharp_gap, rlm_ratio, fade_public_65, fade_public_85_100 | yes |
| LEAD | 2026-12-31T00:30 | DUKE@GT | Under 150.5 (-115) | `old_strong` 90-64 (+12.3%) | pin_rlm, pin_value, money_delta, rlm_ratio, pin_holding, pin_holding+good_number, justin_quiet_money+pin, justin_quiet_money, fade_public_85_100, pin_move, follow_move, fade_public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T01:00 | LOU@VT | Under 145.5 (-105) | `old_strong` 90-64 (+12.3%) | pin_holding, fade_public_75_84, justin_fade+line+pin+limit, justin_fade+line+pin, justin_fade+line, pin_move, follow_move, rlm_quiet, fade_public_65 | yes |
| LEAD | 2026-12-31T02:30 | ECU@MEM | Under 157.5 (-110) | `old_strong` 90-64 (+12.3%) | pin_value, pin_holding, fade_public_50_59, pin_holding+good_number, mined_quiet_side_full_limit, pin_move, follow_move, rlm_quiet | yes |
| LEAD | 2026-12-31T00:30 | DUKE@GT | Duke Blue Devils -20.5 (-114) | `pin_holding+good_number` 19-11 (+20.0%) | pin_holding, money_level, pin_move, follow_move, with_public_50_59 | yes |
| LEAD | 2026-12-31T01:00 | LOU@VT | Virginia Tech Hokies +1.5 (-110) | `pin_holding+good_number` 19-11 (+20.0%) | pin_holding, pin_value, with_public_65_74, money_level, pin_move, money_moving, sharp_gap, public_65 | yes |
| LEAD | 2026-12-31T01:00 | XAV@GTWN | Georgetown Hoyas +1.5 (-110) | `pin_holding+good_number` 19-11 (+20.0%) | pin_holding, with_public_65_74, money_level, pin_move, follow_move, money_moving, sharp_gap, public_65 | yes |
| LEAD | 2026-12-31T01:00 | CSU@WIS | Wisconsin Badgers -10.5 (-120) | `pin_holding+good_number` 19-11 (+20.0%) | pin_holding, pin_value, money_level, pin_move, follow_move, money_moving, sharp_gap, with_public_50_59 | yes |
| LEAD | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles +9.5 (-102) | `pin_holding` 22-14 (+16.0%) | fade_public_65, old_strong, justin_fade+line+pin, justin_fade+line+pin+limit, fade_public_75_84, justin_fade+line, pin_move, follow_move, rlm_quiet, money_delta | yes |
| LEAD | 2026-12-31T01:00 | LOU@VT | Louisville Cardinals -1.5 (-110) | `fade_public_65` 92-74 (+5.9%) | fade_public_65_74 | yes |
| LEAD | 2026-12-31T01:00 | XAV@GTWN | Xavier Musketeers -1.5 (-110) | `fade_public_65` 92-74 (+5.9%) | fade_public_65_74, money_delta | yes |
| LEAD | 2026-12-31T01:00 | GW@L-IL | George Washington Colonials -4.5 (-102) | `fade_public_65` 92-74 (+5.9%) | fade_public_65_74, justin_fade+line, follow_move, rlm_quiet, money_delta | yes |
| LEAD | 2026-12-31T02:00 | LINW@SIUE | Lindenwood Lions +5.5 (-102) | `fade_public_65` 92-74 (+5.9%) | justin_quiet_money, fade_public_85_100, justin_fade+line, rlm_ratio, follow_move, rlm_quiet, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T01:00 | CSU@WIS | Wisconsin Badgers ML -650 | `pin_move` 248-272 (+4.6%) | pin_holding, public_75, with_public_85_100, public_65, money_level, follow_move | yes |
| LEAD | 2026-12-31T01:00 | LOU@VT | Over 145.5 (-115) | `pin_value` 386-322 (+3.4%) | with_public_75_84, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-31T01:00 | CSU@WIS | Over 148.5 (-110) | `pin_value` 386-322 (+3.4%) | with_public_65_74, money_level, public_65 | yes |
| LEAD | 2026-12-31T01:00 | USF@TLSA | Over 158.5 (-110) | `pin_value` 386-322 (+3.4%) | pin_holding, pin_holding+good_number, with_public_65_74, pin_move, follow_move, money_level, public_65 | yes |
| COOLING | 2026-12-31T20:00 | UL@GASO | Under 141.5 (-108) | `consensus_gap` 169-140 (+3.4%) | - |  |
| LEAD | 2026-12-31T00:30 | TULN@UAB | Under 150.5 (-110) | `money_delta` 265-232 (+2.2%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2026-12-31T01:00 | XAV@GTWN | Under 158.5 (-110) | `money_delta` 265-232 (+2.2%) | fade_public_50_59, justin_quiet_money, mined_quiet_side_full_limit, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T01:00 | CSU@WIS | Under 148.5 (-110) | `money_delta` 265-232 (+2.2%) | fade_public_65_74, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T01:00 | VCU@SBON | Under 145.5 (-105) | `money_delta` 265-232 (+2.2%) | fade_public_75_84, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T01:00 | USF@TLSA | Under 158.5 (-110) | `money_delta` 265-232 (+2.2%) | fade_public_65_74, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T02:00 | LINW@SIUE | Under 138.5 (-105) | `rlm_ratio` 208-185 (+1.5%) | justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-31T02:00 | LINW@SIUE | Over 138.5 (-115) | `pin_holding` 20-17 (+3.8%) | pin_holding+good_number, with_public_85_100, pin_move, money_level, public_65, public_75 | yes |
| COOLING | 2026-12-31T02:00 | MORE@UTM | Under 141.5 (-110) | `pin_holding` 20-17 (+3.8%) | pin_holding+good_number, fade_public_85_100, pin_move, fade_public_65 | yes |
| LEAD | 2026-12-31T01:00 | USF@TLSA | South Florida Bulls +4.5 (-110) | `pin_value` 330-285 (+0.3%) | fade_public_60_64, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars -5.5 (-120) | `pin_value` 330-285 (+0.3%) | public_75, with_public_85_100, money_level, public_65 | yes |
| LEAD | 2026-12-31T02:00 | MORE@UTM | Tennessee-Martin Skyhawks -9.5 (-120) | `pin_value` 330-285 (+0.3%) | with_public_75_84, public_75, money_level, money_moving, sharp_gap, public_65 | yes |
| LEAD | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers -16.5 (-120) | `pin_value` 330-285 (+0.3%) | fade_public_50_59, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T00:30 | DUKE@GT | Georgia Tech Yellow Jackets +20.5 (-106) | `fade_public_50_59` 18-16 (+1.3%) | money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T01:00 | CSU@WIS | Colorado State Rams +10.5 (-102) | `fade_public_50_59` 18-16 (+1.3%) | - | yes |
| LEAD | 2026-12-31T01:00 | STET@UALR | Stetson Hatters +7.5 (-105) | `fade_public_50_59` 18-16 (+1.3%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T01:00 | LOU@VT | Virginia Tech Hokies ML -102 | `fade_public_65_74` 2-0 (+110.0%) | money_level, money_delta, pin_rlm, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-31T01:00 | STET@UALR | Over 158.5 (-106) | `fade_public_50_59` 5-3 (+19.7%) | follow_move | yes |
| TRIAL | 2026-12-31T00:30 | TULN@UAB | UAB Blazers -3.5 (-120) | `with_public_60_64` 4-2 (+24.3%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies +6.5 (-115) | `with_public_60_64` 4-2 (+24.3%) | money_level, follow_move | yes |
| TRIAL | 2026-12-31T01:00 | USF@TLSA | Tulsa Golden Hurricane -4.5 (-110) | `with_public_60_64` 4-2 (+24.3%) | money_level, follow_move | yes |
| TRIAL | 2026-12-31T01:00 | GW@L-IL | Under 141.5 (-110) | `fade_public_85_100` 14-13 (-0.9%) | justin_fade+line, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-31T18:00 | TROY@APP | Under 136.5 (-110) | `fade_public_85_100` 14-13 (-0.9%) | fade_public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T00:30 | TULN@UAB | Over 150.5 (-110) | `with_public_65_74` 5-5 (-5.7%) | sharp_gap, money_moving, money_level, public_65 | yes |
| TRIAL | 2026-12-31T00:30 | DUKE@GT | Over 150.5 (-105) | `with_public_85_100` 13-14 (-8.2%) | public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | GW@L-IL | Over 141.5 (-110) | `with_public_85_100` 13-14 (-8.2%) | sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T02:00 | MORE@UTM | Over 141.5 (-110) | `with_public_85_100` 13-14 (-8.2%) | sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T18:00 | TROY@APP | Over 136.5 (-110) | `with_public_85_100` 13-14 (-8.2%) | public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | XAV@GTWN | Over 158.5 (-110) | `with_public_50_59` 3-5 (-27.9%) | - | yes |
| TRIAL | 2026-12-31T01:00 | STET@UALR | Under 158.5 (-114) | `with_public_50_59` 3-5 (-27.9%) | sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T02:30 | ECU@MEM | Over 157.5 (-110) | `with_public_50_59` 3-5 (-27.9%) | sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave +3.5 (-102) | `fade_public_60_64` 2-4 (-35.2%) | justin_fade+line, follow_move, rlm_quiet | yes |
| TRIAL | 2026-12-31T01:00 | VCU@SBON | VCU Rams -6.5 (-105) | `fade_public_60_64` 2-4 (-35.2%) | money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T01:00 | VCU@SBON | Over 145.5 (-115) | `with_public_75_84` 10-13 (-17.7%) | follow_move, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | LOU@VT | Louisville Cardinals ML -118 | `with_public_65_74` 0-2 (-100.0%) | public_65 | yes |
| TRIAL | 2026-12-31T01:00 | XAV@GTWN | Xavier Musketeers ML -122 | `with_public_65_74` 0-2 (-100.0%) | public_65, money_level | yes |
| TRIAL | 2026-12-31T01:00 | GW@L-IL | Loyola (IL) Ramblers +4.5 (-120) | `with_public_65_74` 5-10 (-38.4%) | money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave ML +142 | `justin_fade+line` 4-18 (-50.5%) | justin_quiet_money, follow_move, rlm_quiet, money_moving, sharp_gap, rlm_ratio, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies ML +210 | `justin_fade+line` 4-18 (-50.5%) | follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T19:00 | CAMP@UNCW | Campbell Fighting Camels ML +330 | `justin_fade+line` 4-18 (-50.5%) | follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T21:00 | NE@COFC | Northeastern Huskies ML +255 | `justin_fade+line` 4-18 (-50.5%) | follow_move, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T18:00 | USM@GAST | Southern Miss Golden Eagles ML +255 | `justin_quiet_money` 1-11 (-72.9%) | money_level, money_delta, follow_move, money_moving, sharp_gap, rlm_ratio, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates +16.5 (-102) | `money_level` 645-600 (-1.5%) | pin_move, follow_move, with_public_50_59 | yes |
| BENCH | 2026-12-31T18:00 | USM@GAST | Over 149.5 (-115) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T21:00 | USA@MRSH | Under 145.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T21:00 | NAU@WEB | Under 154.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T21:00 | PRST@MTST | Over 149.5 (-115) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T21:00 | CSN@SAC | Over 167.5 (-115) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T21:00 | FIU@NMSU | Over 154.5 (-115) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T22:00 | MARQ@CREI | Over 148.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T22:00 | UCSD@CSF | Under 164.5 (-105) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T22:00 | SUU@EWU | Under 151.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T22:00 | CP@UCRV | Under 161.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Under 138.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T23:00 | UNCO@MONT | Over 144.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T23:00 | WKU@KENN | Under 160.5 (-105) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T23:00 | CHAR@FAU | Over 151.5 (-106) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2027-01-01T00:00 | CONN@BUT | Under 146.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2027-01-01T01:00 | UNT@WICH | Under 145.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2027-01-01T01:00 | COR@GONZ | Under 166.5 (-105) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Under 154.5 (-110) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | Under 140.5 (-105) | `follow_move` 608-575 (-1.8%) | - |  |
| BENCH | 2026-12-31T18:00 | TROY@APP | Troy Trojans +9.5 (-110) | `consensus_gap` 117-105 (-1.9%) | - |  |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Duke Blue Devils ML -4500 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:30 | TULN@UAB | UAB Blazers ML -172 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level | yes |
| BENCH | 2026-12-31T01:00 | VCU@SBON | VCU Rams ML -250 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T01:00 | GW@L-IL | George Washington Colonials ML -176 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T01:00 | USF@TLSA | Tulsa Golden Hurricane ML -188 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T01:00 | STET@UALR | Little Rock Trojans ML -335 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move | yes |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars ML -245 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move | yes |
| BENCH | 2026-12-31T02:00 | MORE@UTM | Tennessee-Martin Skyhawks ML -520 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers ML -2500 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level | yes |
| BENCH | 2026-12-31T18:00 | MONM@STON | Stony Brook Seawolves ML -385 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T18:00 | USM@GAST | Georgia State Panthers ML -320 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65 | yes |
| BENCH | 2026-12-31T19:00 | ULM@ODU | Old Dominion Monarchs ML -1800 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level | yes |
| BENCH | 2026-12-31T19:00 | CAMP@UNCW | UNC Wilmington Seahawks ML -430 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| BENCH | 2026-12-31T19:00 | DREX@WM | William & Mary Tribe ML -450 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move | yes |
| BENCH | 2026-12-31T21:00 | NE@COFC | Charleston Cougars ML -320 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level | yes |
| BENCH | 2026-12-31T21:00 | CSB@UVU | Utah Valley Wolverines ML -240 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T21:00 | PRST@MTST | Montana State Bobcats ML -285 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move | yes |
| BENCH | 2027-01-01T00:00 | CONN@BUT | Connecticut Huskies ML -385 | `public_75` 46-8 (-1.5%) | with_public_85_100, public_65, money_level, follow_move | yes |
| BENCH | 2026-12-31T18:00 | USM@GAST | Southern Miss Golden Eagles +7.5 (-110) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T19:00 | CAMP@UNCW | Campbell Fighting Camels +8.5 (-102) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T19:00 | DREX@WM | William & Mary Tribe -9.5 (-104) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T21:00 | USA@MRSH | South Alabama Jaguars +8.5 (-102) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T21:00 | CSB@UVU | Cal State Bakersfield Roadrunners +5.5 (-105) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T21:00 | FIU@NMSU | Florida International Golden Panthers +3.5 (-110) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T22:00 | MARQ@CREI | Creighton Bluejays -1.5 (-110) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Jacksonville State Gamecocks -1.5 (-105) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | UC Irvine Anteaters -10.5 (-102) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2027-01-01T01:00 | COR@GONZ | Cornell Big Red +32.5 (-110) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Utah Tech Trailblazers +5.5 (-102) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos -8.5 (-110) | `follow_move` 492-477 (-2.6%) | - |  |
| BENCH | 2026-12-31T01:00 | STET@UALR | Little Rock Trojans -7.5 (-115) | `with_public_50_59` 16-18 (-10.8%) | - | yes |
| BENCH | 2026-12-31T01:00 | STET@UALR | Stetson Hatters ML +270 | `money_delta` 130-297 (-8.1%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2027-01-01T00:00 | CONN@BUT | Butler Bulldogs ML +310 | `money_delta` 130-297 (-8.1%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T18:00 | TROY@APP | Troy Trojans ML +365 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T21:00 | USA@MRSH | South Alabama Jaguars ML +320 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T21:00 | CSN@SAC | Sacramento State Hornets ML -102 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T21:00 | FIU@NMSU | Florida International Golden Panthers ML +134 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T22:00 | MARQ@CREI | Creighton Bluejays ML -122 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T22:00 | UCSD@CSF | UC San Diego Tritons ML +184 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T22:00 | SUU@EWU | Southern Utah Thunderbirds ML +215 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T22:00 | CP@UCRV | Cal Poly Mustangs ML -108 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Jacksonville State Gamecocks ML -115 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T23:00 | UNCO@MONT | Northern Colorado Bears ML +176 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T23:00 | WKU@KENN | Kennesaw State Owls ML +102 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | UC Irvine Anteaters ML -500 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T23:00 | CHAR@FAU | Florida Atlantic Owls ML +120 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2027-01-01T01:30 | TNST@USI | Tennessee State Tigers ML -345 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Utah Tech Trailblazers ML +202 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos ML -385 | `follow_move` 570-584 (-9.0%) | - |  |
| BENCH | 2026-12-31T01:00 | CSU@WIS | Colorado State Rams ML +470 | `money_moving` 506-645 (-12.4%) | sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Georgia Tech Yellow Jackets ML +1600 | `consensus_gap` 338-281 (-13.0%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T20:00 | UL@GASO | Louisiana Ragin' Cajuns ML +102 | `consensus_gap` 338-281 (-13.0%) | - |  |
| BENCH | 2026-12-31T20:30 | MOSU@SHSU | Missouri State Bears ML +1000 | `consensus_gap` 338-281 (-13.0%) | - |  |
| BENCH | 2027-01-01T01:00 | UNT@WICH | North Texas Mean Green ML +390 | `consensus_gap` 338-281 (-13.0%) | - |  |
| BENCH | 2026-12-31T01:00 | GW@L-IL | Loyola (IL) Ramblers ML +142 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T01:00 | USF@TLSA | South Florida Bulls ML +155 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | Lindenwood Lions ML +202 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T18:00 | MONM@STON | Monmouth Hawks ML +310 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T19:00 | ULM@ODU | Louisiana-Monroe Warhawks ML +920 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T19:00 | DREX@WM | Drexel Dragons ML +340 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | CSB@UVU | Cal State Bakersfield Roadrunners ML +195 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | PRST@MTST | Portland State Vikings ML +230 | `fade_public_65` 83-314 (-29.9%) | fade_public_85_100 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
