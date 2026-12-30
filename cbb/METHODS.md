# CBB methods, ranked

Generated 2026-12-30 06:46 UTC by `methods.py` from 2073 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (13)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 53-91 (+21.1%) | -7.7u COOLING | 81-143 (-2.0%) | 2-6 (-29.1%) | 1-6 (-65.4%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 90-63 (+13.0%) | +3.1u | 158-159 (-4.3%) | 8-5 (+18.2%) | 8-4 (+28.6%) | 2026-12-03 |
| 3 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 58-41 (+11.5%) | +6.6u | 25-24 (-2.5%) | 7-3 (+31.9%) | 7-3 (+32.4%) | 2026-11-21 |
| 4 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 136-106 (+7.9%) | +1.1u | 77-66 (+3.2%) | 6-6 (-4.2%) | 6-4 (+15.4%) | 2026-11-21 |
| 5 | spread | `fade_public_65` | 65%+ of tickets on the other side | 90-71 (+6.8%) | +2.6u | 284-254 (+1.0%) | 18-15 (+3.6%) | 16-10 (+16.8%) | 2026-12-13 |
| 6 | moneyline | `pin_move` | Pinnacle moved this way | 246-268 (+4.3%) | -10.5u COOLING | 104-106 (+1.8%) | 7-9 (-19.6%) | 4-10 (-52.2%) | 2026-11-21 |
| 7 | total | `consensus_gap` | FanDuel better than the other books | 168-137 (+4.2%) | -4.9u COOLING | 107-102 (-3.3%) | 17-16 (-2.5%) | 7-4 (+19.8%) | 2026-11-21 |
| 8 | total | `pin_value` | FanDuel's number better than Pinnacle's | 381-318 (+3.4%) | +2.8u | 181-161 (+0.5%) | 20-17 (+2.4%) | 17-14 (+4.1%) | 2026-11-21 |
| 9 | total | `money_delta` | big money swing this way | 262-228 (+2.5%) | +6.9u | 147-135 (-0.2%) | 19-11 (+21.5%) | 12-7 (+21.3%) | 2026-11-21 |
| 10 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 207-185 (+1.3%) | +1.1u | 122-104 (+3.4%) | 15-13 (+2.2%) | 11-9 (+5.2%) | 2026-11-21 |
| 11 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 27-67 (+1.4%) | -11.1u COOLING | 18-55 (+13.5%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 12 | spread | `old_strong` | 3 of the 5 original signals | 55-50 (+0.1%) | +4.6u | 77-78 (-4.3%) | 5-2 (+34.4%) | 5-2 (+35.4%) | 2026-12-03 |
| 13 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 16-14 (+2.5%) | +1.1u | 501-457 (-0.1%) | 13-13 (-4.8%) | 14-11 (+7.4%) | 2026-12-27 |

## TRIAL (56)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 14 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 9-2 (+54.6%) | +6.0u | 123-100 (+5.6%) | 6-2 (+41.5%) | 6-2 (+42.4%) | 2026-12-27 |
| 15 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 8-3 (+36.9%) | +4.1u | 224-226 (-4.8%) | 10-13 (-16.9%) | 5-5 (-5.0%) | 2026-12-27 |
| 16 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-4 (+29.7%) | +3.9u | 35-14 (+36.7%) | 12-6 (+25.5%) | 9-5 (+21.8%) | 2026-12-27 |
| 17 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 12-7 (+22.0%) | +4.2u | 209-207 (-3.6%) | 13-9 (+13.8%) | 9-6 (+15.7%) | 2026-12-27 |
| 18 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 9-5 (+21.4%) | +3.0u | 193-178 (-0.5%) | 7-8 (-12.3%) | 6-5 (+3.5%) | 2026-12-27 |
| 19 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 2-0 (+110.0%) | +2.2u | 38-35 (+5.0%) | 2-0 (+107.0%) | 2-0 (+112.0%) | 2026-12-27 |
| 20 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 16-12 (+8.6%) | -0.9u | 456-476 (-6.4%) | 17-15 (+0.2%) | 15-13 (+1.2%) | 2026-12-27 |
| 21 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 3-1 (+44.0%) | +1.8u | 173-137 (+6.6%) | 6-7 (-11.6%) | 4-2 (+28.6%) | 2026-12-27 |
| 22 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 13-10 (+8.3%) | +3.0u | 386-360 (-0.9%) | 18-14 (+7.6%) | 16-11 (+13.9%) | 2026-12-27 |
| 23 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 4-2 (+28.1%) | +1.7u | 92-79 (+2.9%) | 9-6 (+15.2%) | 3-2 (+14.6%) | 2026-12-27 |
| 24 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 6-4 (+16.6%) | +1.7u | 142-146 (-5.3%) | 6-4 (+15.5%) | 5-3 (+21.3%) | 2026-12-27 |
| 25 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 13-10 (+7.1%) | -1.0u | 365-372 (-5.7%) | 17-13 (+6.9%) | 14-9 (+14.8%) | 2026-12-27 |
| 26 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 7-5 (+12.1%) | +1.4u | 218-193 (+1.7%) | 7-6 (+3.1%) | 7-4 (+22.3%) | 2026-12-27 |
| 27 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 14-12 (+3.6%) | +1.2u | 390-395 (-5.0%) | 18-10 (+22.6%) | 17-9 (+25.1%) | 2026-12-27 |
| 28 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 2-1 (+29.9%) | +0.9u | 66-73 (-8.9%) | 1-1 (-2.9%) | 1-1 (-2.9%) | 2026-12-27 |
| 29 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 1-0 (+87.0%) | +0.9u | 32-33 (-8.7%) | 1-1 (-6.5%) | 1-0 (+87.0%) | 2026-12-27 |
| 30 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 2-1 (+27.3%) | +0.8u | 73-39 (+24.7%) | 5-2 (+35.8%) | 2-0 (+88.9%) | 2026-12-28 |
| 31 | total | `with_public_65_74` | 65-74% of tickets on this side | 5-4 (+4.7%) | +0.4u | 175-181 (-6.3%) | 11-9 (+4.5%) | 5-4 (+5.2%) | 2026-12-27 |
| 32 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 1-0 (+60.2%) | +0.6u | 99-80 (-4.6%) | 2-0 (+68.0%) | 1-0 (+60.2%) | 2026-12-27 |
| 33 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 13-12 (-0.4%) | -0.9u | 392-339 (+2.2%) | 14-11 (+6.6%) | 10-7 (+12.8%) | 2026-12-27 |
| 34 | total | `with_public_85_100` | 85-100% of tickets on this side | 11-10 (-0.3%) | -0.9u | 375-365 (-4.0%) | 16-15 (-2.0%) | 12-12 (-5.2%) | 2026-12-27 |
| 35 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 12-12 (-3.3%) | -0.7u | 292-307 (-6.3%) | 20-14 (+12.8%) | 14-12 (+4.2%) | 2026-12-27 |
| 36 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 2-2 (-2.8%) | -0.1u | 148-170 (-10.9%) | 9-6 (+14.6%) | 1-2 (-35.8%) | 2026-12-27 |
| 37 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 1-1 (-4.5%) | -0.1u | 98-54 (+22.8%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-28 |
| 38 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-1 (-4.5%) | -0.1u | 71-55 (+8.5%) | 1-1 (-8.4%) | 1-1 (-8.4%) | 2026-12-27 |
| 39 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 20-13 (+11.8%) | 1-2 (-41.0%) | 0-0 | 2026-12-27 |
| 40 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 36-30 (+5.3%) | 1-0 (+83.3%) | 1-0 (+83.3%) | 2026-12-27 |
| 44 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 13-20 (-21.0%) | 2-1 (+40.7%) | 0-0 | 2026-12-27 |
| 45 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 2-2 (-4.5%) | -0.2u | 96-76 (+7.1%) | 8-5 (+16.7%) | 2-0 (+90.6%) | 2026-12-27 |
| 46 | spread | `with_public_75_84` | 75-84% of tickets on this side | 2-2 (-5.6%) | -0.2u | 76-96 (-16.4%) | 5-8 (-27.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 47 | spread | `with_public_60_64` | 60-64% of tickets on this side | 2-2 (-6.4%) | -0.3u | 170-148 (+1.6%) | 6-9 (-24.6%) | 2-1 (+27.3%) | 2026-12-27 |
| 48 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 10-11 (-9.1%) | -0.9u | 365-375 (-5.2%) | 15-16 (-7.0%) | 12-12 (-4.0%) | 2026-12-27 |
| 49 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 4-5 (-15.5%) | -1.4u | 181-175 (-2.5%) | 9-11 (-13.8%) | 4-5 (-14.6%) | 2026-12-27 |
| 50 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 2-3 (-22.6%) | -1.1u | 128-113 (+2.3%) | 2-5 (-45.5%) | 1-3 (-54.2%) | 2026-12-27 |
| 51 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-1 (-100.0%) | -1.0u | 44-109 (+28.0%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 52 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 80-99 (+0.3%) | 0-2 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 53 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 33-32 (+0.0%) | 1-1 (+1.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 54 | spread | `with_public_50_59` | 50-59% of tickets on this side | 12-14 (-12.3%) | -2.9u | 395-390 (-4.2%) | 10-18 (-32.2%) | 9-17 (-34.4%) | 2026-12-27 |
| 55 | total | `with_public_60_64` | 60-64% of tickets on this side | 2-4 (-34.9%) | -2.1u | 79-92 (-12.0%) | 6-9 (-23.6%) | 2-3 (-23.6%) | 2026-12-27 |
| 56 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 3-5 (-29.6%) | -2.4u | 84-50 (+18.6%) | 2-4 (-36.6%) | 2-4 (-36.6%) | 2026-12-28 |
| 57 | total | `with_public_50_59` | 50-59% of tickets on this side | 1-3 (-52.3%) | -2.1u | 137-173 (-15.7%) | 7-6 (+2.9%) | 2-4 (-36.4%) | 2026-12-27 |
| 58 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-2 (-100.0%) | -2.0u | 26-81 (+33.0%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 59 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 0-2 (-100.0%) | -2.0u | 44-94 (+30.4%) | 0-3 (-100.0%) | 0-3 (-100.0%) | 2026-12-27 |
| 60 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-2 (-100.0%) | -2.0u | 35-38 (-12.4%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 61 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 2-4 (-46.8%) | -2.8u | 138-133 (+4.1%) | 4-5 (-31.8%) | 2-3 (-35.6%) | 2026-12-27 |
| 62 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-5 (-59.0%) | -3.5u | 99-157 (+21.0%) | 2-4 (-5.5%) | 1-4 (-51.6%) | 2026-12-27 |
| 63 | total | `with_public_75_84` | 75-84% of tickets on this side | 7-12 (-30.0%) | -5.7u | 207-209 (-5.5%) | 9-13 (-22.8%) | 6-9 (-24.6%) | 2026-12-27 |
| 64 | spread | `public_75` | 75%+ of tickets on this side | 6-11 (-32.4%) | -5.5u | 90-131 (-22.8%) | 8-14 (-30.9%) | 5-11 (-39.7%) | 2026-12-27 |
| 65 | spread | `with_public_85_100` | 85-100% of tickets on this side | 4-9 (-40.7%) | -5.3u | 14-35 (-45.3%) | 6-12 (-36.2%) | 5-9 (-31.1%) | 2026-12-27 |
| 66 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-4 (-100.0%) | -4.0u | 82-140 (+15.9%) | 2-3 (+13.4%) | 1-3 (-39.5%) | 2026-12-27 |
| 67 | spread | `with_public_65_74` | 65-74% of tickets on this side | 3-8 (-49.3%) | -5.4u | 226-224 (-4.6%) | 13-10 (+7.0%) | 5-5 (-6.8%) | 2026-12-27 |
| 68 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-5 (-100.0%) | -5.0u | 70-128 (+13.5%) | 2-4 (-5.5%) | 0-3 (-100.0%) | 2026-12-27 |
| 69 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-8 (-63.9%) | -5.8u | 149-344 (-8.4%) | 2-12 (-59.9%) | 2-9 (-48.5%) | 2026-12-27 |
| 70 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 4-9 (-58.3%) | -7.6u | 266-297 (+2.8%) | 7-9 (-19.6%) | 3-7 (-57.3%) | 2026-12-27 |
| 71 | spread | `public_65` | 65%+ of tickets on this side | 9-19 (-39.1%) | -4.8u | 316-355 (-10.6%) | 15-18 (-14.1%) | 10-16 (-27.1%) | 2026-12-27 |
| 72 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 3-15 (-50.5%) | -9.1u | 193-473 (-8.8%) | 4-16 (-42.5%) | 3-15 (-50.7%) | 2026-12-27 |

## BENCH (33)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 73 | total | `pin_move` | Pinnacle moved this way | 420-382 (-0.0%) | -0.9u | 202-195 (-2.7%) | 15-14 (-1.4%) | 17-12 (+12.4%) | 2026-11-21 |
| 74 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 324-285 (-0.6%) | +0.6u | 163-150 (-2.5%) | 18-15 (+2.2%) | 18-7 (+35.3%) | 2026-11-21 |
| 75 | total | `follow_move` | FanDuel moved this way | 603-568 (-1.6%) | +1.0u | 301-305 (-5.0%) | 32-22 (+13.2%) | 27-21 (+7.8%) | 2026-11-21 |
| 76 | spread | `money_level` | majority of the money | 634-596 (-2.0%) | -3.0u | 320-335 (-7.1%) | 26-28 (-9.5%) | 27-27 (-5.3%) | 2026-11-21 |
| 77 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 254-247 (-2.5%) | -0.7u | 88-108 (-14.0%) | 21-15 (+11.7%) | 14-13 (+0.4%) | 2026-11-21 |
| 78 | spread | `follow_move` | FanDuel moved this way | 486-471 (-2.6%) | -2.8u | 250-266 (-7.5%) | 24-26 (-8.0%) | 19-22 (-11.2%) | 2026-11-21 |
| 79 | spread | `pin_move` | Pinnacle moved this way | 394-380 (-2.7%) | -4.7u | 195-216 (-9.3%) | 17-15 (+0.5%) | 16-16 (-5.3%) | 2026-11-21 |
| 80 | spread | `consensus_gap` | FanDuel better than the other books | 114-105 (-3.1%) | -5.2u | 86-75 (-1.0%) | 13-12 (-4.2%) | 8-3 (+34.8%) | 2026-11-21 |
| 81 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 68-66 (-3.1%) | +0.8u | 42-44 (-6.8%) | 5-7 (-21.6%) | 5-4 (+5.3%) | 2026-11-21 |
| 82 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 122-123 (-3.9%) | +1.2u | 47-47 (-3.7%) | 4-6 (-23.2%) | 3-3 (-4.9%) | 2026-11-21 |
| 83 | total | `fade_public_65` | 65%+ of tickets on the other side | 194-196 (-4.5%) | -2.8u | 587-584 (-3.8%) | 27-28 (-5.9%) | 25-23 (+0.2%) | 2026-12-13 |
| 84 | moneyline | `public_75` | 75%+ of tickets on this side | 35-6 (-4.5%) | -0.3u | 1203-396 (-4.0%) | 36-6 (-2.5%) | 35-6 (-4.6%) | 2026-12-27 |
| 85 | spread | `money_delta` | big money swing this way | 198-199 (-4.9%) | +2.8u | 125-128 (-5.6%) | 15-13 (+2.0%) | 15-8 (+25.0%) | 2026-11-21 |
| 86 | spread | `money_moving` | money shifting this way | 601-607 (-5.3%) | -1.2u | 326-321 (-4.2%) | 31-24 (+6.6%) | 31-24 (+6.9%) | 2026-11-21 |
| 87 | total | `sharp_gap` | money % above ticket % | 642-654 (-5.3%) | -2.9u | 328-345 (-6.8%) | 28-30 (-8.3%) | 31-26 (+4.2%) | 2026-11-21 |
| 88 | moneyline | `money_level` | majority of the money | 867-365 (-5.4%) | -0.3u | 423-160 (-4.2%) | 35-9 (-11.0%) | 35-9 (-11.1%) | 2026-11-21 |
| 89 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 34-6 (-6.2%) | -0.5u | 1104-316 (-3.9%) | 35-6 (-4.4%) | 34-6 (-6.2%) | 2026-12-27 |
| 90 | spread | `sharp_gap` | money % above ticket % | 597-611 (-6.0%) | -1.2u | 329-318 (-3.3%) | 28-27 (-3.7%) | 30-24 (+5.2%) | 2026-11-21 |
| 91 | total | `money_moving` | money shifting this way | 639-665 (-6.4%) | -2.9u | 323-353 (-8.6%) | 30-28 (-1.7%) | 29-28 (-2.8%) | 2026-11-21 |
| 92 | total | `money_level` | majority of the money | 669-691 (-6.6%) | +0.8u | 358-329 (-0.6%) | 27-32 (-13.1%) | 31-28 (-0.5%) | 2026-11-21 |
| 93 | moneyline | `public_65` | 65%+ of tickets on this side | 35-8 (-9.0%) | -0.3u | 1238-434 (-4.4%) | 36-8 (-7.0%) | 35-8 (-9.0%) | 2026-12-27 |
| 94 | moneyline | `follow_move` | FanDuel moved this way | 566-576 (-8.5%) | -9.1u | 321-205 (-3.8%) | 22-18 (-19.1%) | 19-21 (-34.3%) | 2026-11-21 |
| 95 | total | `public_65` | 65%+ of tickets on this side | 23-26 (-10.9%) | +0.8u | 757-755 (-4.9%) | 28-27 (-3.3%) | 23-25 (-9.3%) | 2026-12-27 |
| 96 | moneyline | `money_delta` | big money swing this way | 127-292 (-8.8%) | -13.3u | 50-169 (-20.4%) | 3-11 (-42.4%) | 1-8 (-63.9%) | 2026-11-21 |
| 97 | total | `public_75` | 75%+ of tickets on this side | 18-22 (-14.4%) | -1.0u | 582-574 (-4.5%) | 21-23 (-9.5%) | 18-21 (-12.7%) | 2026-12-27 |
| 98 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 74-203 (-11.6%) | -5.2u | 39-77 (+17.1%) | 2-8 (-43.3%) | 1-7 (-69.8%) | 2026-11-21 |
| 99 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 152-389 (-12.0%) | -11.1u | 54-110 (-1.5%) | 4-16 (-42.5%) | 3-15 (-50.7%) | 2026-11-21 |
| 100 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 97-253 (-12.8%) | -12.6u | 39-80 (+1.9%) | 2-12 (-59.9%) | 2-9 (-48.5%) | 2026-11-21 |
| 101 | moneyline | `money_moving` | money shifting this way | 499-637 (-12.3%) | -7.5u | 214-321 (-8.3%) | 22-21 (-31.8%) | 22-19 (-17.7%) | 2026-11-21 |
| 102 | moneyline | `sharp_gap` | money % above ticket % | 494-647 (-12.8%) | -8.7u | 206-331 (-10.0%) | 22-22 (-35.4%) | 18-22 (-30.1%) | 2026-11-21 |
| 103 | moneyline | `consensus_gap` | FanDuel better than the other books | 333-278 (-13.1%) | -8.5u | 141-279 (-20.0%) | 19-23 (-38.4%) | 11-19 (-54.2%) | 2026-11-21 |
| 104 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 81-303 (-29.7%) | -13.4u | 361-970 (-13.2%) | 8-36 (-50.2%) | 8-35 (-47.1%) | 2026-12-13 |
| 105 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 6-34 (-52.6%) | -13.4u | 316-1104 (-19.3%) | 6-35 (-56.6%) | 6-34 (-53.7%) | 2026-12-27 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 1-3 (-52.3%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 2-4 (-34.9%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 5-4 (+4.7%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 7-12 (-30.0%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 11-10 (-0.3%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 12-14 (-12.3%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 2-2 (-6.4%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 3-8 (-49.3%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 2-2 (-5.6%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 4-9 (-40.7%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 1-0 (+87.0%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-0 | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 0-2 (-100.0%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 1-0 (+60.2%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 34-6 (-6.2%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles ML +375 | `old_strong` 53-91 (+21.1%) | pin_move, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, justin_fade+line, follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T01:00 | XAV@GTWN | Georgetown Hoyas ML +116 | `pin_move` 246-268 (+4.3%) | pin_holding+good_number, pin_holding, consensus_gap | yes |
| COOLING | 2026-12-31T01:00 | CSU@WIS | Wisconsin Badgers ML -580 | `pin_move` 246-268 (+4.3%) | pin_holding+good_number, pin_holding, public_75, money_level, with_public_85_100, public_65, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| COOLING | 2026-12-31T01:00 | USF@TLSA | South Florida Bulls ML +146 | `pin_move` 246-268 (+4.3%) | pin_holding+good_number, pin_holding, consensus_gap |  |
| COOLING | 2026-12-30T17:00 | TOL@MICH | Over 165.5 (-115) | `consensus_gap` 168-137 (+4.2%) | pin_value, with_public_60_64, follow_move, money_level | yes |
| COOLING | 2026-12-30T19:00 | BU@L-MD | Over 140.5 (-115) | `consensus_gap` 168-137 (+4.2%) | with_public_85_100, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| COOLING | 2026-12-30T19:00 | TEM@RICE | Over 151.5 (-115) | `consensus_gap` 168-137 (+4.2%) | pin_value, with_public_50_59, follow_move, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T21:00 | LAF@NAVY | Over 133.5 (-110) | `consensus_gap` 168-137 (+4.2%) | with_public_85_100, follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| COOLING | 2026-12-30T21:30 | AMER@LEH | Over 141.5 (-110) | `consensus_gap` 168-137 (+4.2%) | with_public_85_100, follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| COOLING | 2026-12-30T23:00 | SJU@PROV | Over 152.5 (-115) | `consensus_gap` 168-137 (+4.2%) | pin_value | yes |
| COOLING | 2026-12-30T23:00 | ETSU@MER | Over 153.5 (-110) | `consensus_gap` 168-137 (+4.2%) | - |  |
| COOLING | 2026-12-30T23:00 | FUR@VMI | Over 152.5 (-115) | `consensus_gap` 168-137 (+4.2%) | - |  |
| COOLING | 2026-12-31T00:00 | SLU@FOR | Under 155.5 (-110) | `consensus_gap` 168-137 (+4.2%) | pin_value | yes |
| COOLING | 2026-12-31T01:00 | CSU@WIS | Over 148.5 (-115) | `consensus_gap` 168-137 (+4.2%) | pin_value |  |
| COOLING | 2026-12-31T01:00 | STET@UALR | Under 157.5 (-110) | `consensus_gap` 168-137 (+4.2%) | - |  |
| LEAD | 2026-12-30T18:00 | CHAT@WCU | Over 147.5 (-110) | `pin_value` 381-318 (+3.4%) | with_public_65_74, sharp_gap, money_moving, money_level, public_65 | yes |
| LEAD | 2026-12-30T21:00 | CAL@UNC | Over 154.5 (-115) | `pin_value` 381-318 (+3.4%) | pin_holding, pin_holding+good_number, pin_move, follow_move |  |
| LEAD | 2026-12-30T21:00 | ORE@OSU | Under 158.5 (-110) | `pin_value` 381-318 (+3.4%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2026-12-30T23:00 | TNTC@WOF | Under 174.5 (-110) | `pin_value` 381-318 (+3.4%) | pin_holding, pin_holding+good_number, pin_move |  |
| LEAD | 2026-12-30T23:00 | NIU@YSU | Under 144.5 (-110) | `pin_value` 381-318 (+3.4%) | - | yes |
| LEAD | 2026-12-31T00:00 | DAV@DUQ | Under 136.5 (-110) | `pin_value` 381-318 (+3.4%) | - | yes |
| LEAD | 2026-12-31T00:00 | LAS@DAY | Over 142.5 (-110) | `pin_value` 381-318 (+3.4%) | follow_move |  |
| LEAD | 2026-12-31T00:30 | DUKE@GT | Over 154.5 (-110) | `pin_value` 381-318 (+3.4%) | - | yes |
| LEAD | 2026-12-31T02:00 | LINW@SIUE | Under 138.5 (-110) | `pin_value` 381-318 (+3.4%) | follow_move |  |
| LEAD | 2026-12-31T02:00 | MORE@UTM | Over 141.5 (-115) | `pin_value` 381-318 (+3.4%) | - |  |
| LEAD | 2026-12-30T19:00 | ARMY@HC | Under 142.5 (-110) | `money_delta` 262-228 (+2.5%) | fade_public_85_100, fade_public_65 | yes |
| LEAD | 2026-12-30T19:00 | NHC@NEB | Under 141.5 (-110) | `money_delta` 262-228 (+2.5%) | fade_public_75_84, fade_public_65 | yes |
| COOLING | 2026-12-30T23:00 | TNTC@WOF | Wofford Terriers ML +450 | `pin_value` 27-67 (+1.4%) | auto_consensus_gap+fade60+pin_hold, auto_pin_value+fade60+pin_hold, auto_consensus_gap+fade60+fd_ok, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| LEAD | 2026-12-31T00:00 | DAV@DUQ | Over 136.5 (-110) | `pin_holding` 16-14 (+2.5%) | pin_move, follow_move | yes |
| LEAD | 2026-12-31T01:00 | XAV@GTWN | Over 159.5 (-110) | `pin_holding` 16-14 (+2.5%) | pin_holding+good_number, pin_move | yes |
| TRIAL | 2026-12-30T19:00 | TEM@RICE | Rice Owls ML +102 | `fade_public_65_74` 2-0 (+110.0%) | money_level, money_delta, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T23:00 | TNTC@WOF | Tennessee Tech Golden Eagles -10.5 (-110) | `pin_holding` 16-12 (+8.6%) | pin_holding+good_number, follow_move, pin_move |  |
| TRIAL | 2026-12-31T00:30 | DUKE@GT | Duke Blue Devils -20.5 (-102) | `pin_holding` 16-12 (+8.6%) | follow_move, pin_move | yes |
| TRIAL | 2026-12-31T01:00 | XAV@GTWN | Georgetown Hoyas +2.5 (-110) | `pin_holding` 16-12 (+8.6%) | pin_holding+good_number, pin_move |  |
| TRIAL | 2026-12-31T01:00 | CSU@WIS | Wisconsin Badgers -10.5 (-110) | `pin_holding` 16-12 (+8.6%) | pin_holding+good_number, follow_move, pin_move |  |
| TRIAL | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles +9.5 (-102) | `pin_holding` 16-12 (+8.6%) | follow_move, pin_move | yes |
| TRIAL | 2026-12-30T19:00 | TEM@RICE | Under 151.5 (-105) | `fade_public_50_59` 3-1 (+44.0%) | - | yes |
| TRIAL | 2026-12-30T17:00 | TOL@MICH | Under 165.5 (-105) | `fade_public_60_64` 4-2 (+28.1%) | sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T21:00 | LAF@NAVY | Navy Midshipmen ML -110 | `with_public_50_59` 1-0 (+87.0%) | money_level, money_moving, sharp_gap, consensus_gap | yes |
| TRIAL | 2026-12-30T21:00 | HALL@DEP | Over 129.5 (-110) | `with_public_65_74` 5-4 (+4.7%) | public_65 | yes |
| TRIAL | 2026-12-30T21:00 | ORE@OSU | Over 158.5 (-110) | `with_public_65_74` 5-4 (+4.7%) | follow_move, sharp_gap, money_moving, money_level, public_65 | yes |
| TRIAL | 2026-12-30T19:00 | ARMY@HC | Over 142.5 (-110) | `with_public_85_100` 11-10 (-0.3%) | follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-30T23:00 | USC@PUR | USC Trojans ML +116 | `with_public_60_64` 0-0 | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T23:00 | USC@PUR | Purdue Boilermakers ML -138 | `fade_public_60_64` 0-0 | justin_fade+line, follow_move, rlm_quiet, consensus_gap | yes |
| TRIAL | 2026-12-30T19:00 | BU@L-MD | Under 140.5 (-105) | `fade_public_85_100` 10-11 (-9.1%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T21:00 | LAF@NAVY | Under 133.5 (-110) | `fade_public_85_100` 10-11 (-9.1%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T21:30 | AMER@LEH | Under 141.5 (-110) | `fade_public_85_100` 10-11 (-9.1%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T18:00 | CHAT@WCU | Under 147.5 (-110) | `fade_public_65_74` 4-5 (-15.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T21:00 | HALL@DEP | Under 129.5 (-110) | `fade_public_65_74` 4-5 (-15.5%) | fade_public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T00:00 | RICH@GMU | Richmond Spiders ML +290 | `auto_consensus_gap+fade60+pin_hold` 0-1 (-100.0%) | consensus_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-30T21:00 | LAF@NAVY | Lafayette Leopards ML -108 | `fade_public_50_59` 0-1 (-100.0%) | follow_move | yes |
| TRIAL | 2026-12-30T19:00 | TEM@RICE | Temple Owls ML -122 | `with_public_65_74` 0-2 (-100.0%) | public_65, consensus_gap | yes |
| TRIAL | 2026-12-30T19:00 | NHC@NEB | Over 141.5 (-110) | `with_public_75_84` 7-12 (-30.0%) | follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| BENCH | 2026-12-30T17:00 | TOL@MICH | Michigan Wolverines -23.5 (-110) | `pin_value` 324-285 (-0.6%) | follow_move |  |
| BENCH | 2026-12-30T18:00 | CHAT@WCU | Western Carolina Catamounts -2.5 (-110) | `pin_value` 324-285 (-0.6%) | - |  |
| BENCH | 2026-12-30T19:00 | STAN@ND | Notre Dame Fighting Irish -5.5 (-110) | `pin_value` 324-285 (-0.6%) | - |  |
| BENCH | 2026-12-30T21:00 | HALL@DEP | DePaul Blue Demons -4.5 (-110) | `pin_value` 324-285 (-0.6%) | follow_move |  |
| BENCH | 2026-12-30T23:00 | SJU@PROV | Providence Friars +4.5 (-120) | `pin_value` 324-285 (-0.6%) | - | yes |
| BENCH | 2026-12-31T00:00 | DAV@DUQ | Duquesne Dukes +3.5 (-120) | `pin_value` 324-285 (-0.6%) | consensus_gap |  |
| BENCH | 2026-12-31T00:00 | LAS@DAY | Dayton Flyers -10.5 (-120) | `pin_value` 324-285 (-0.6%) | - |  |
| BENCH | 2026-12-31T00:00 | WRST@CLEV | Wright State Raiders -10.5 (-110) | `pin_value` 324-285 (-0.6%) | - |  |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Georgia Tech Yellow Jackets +20.5 (-120) | `pin_value` 324-285 (-0.6%) | consensus_gap | yes |
| BENCH | 2026-12-31T01:00 | USF@TLSA | Tulsa Golden Hurricane -3.5 (-120) | `pin_value` 324-285 (-0.6%) | - |  |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars -5.5 (-120) | `pin_value` 324-285 (-0.6%) | consensus_gap | yes |
| BENCH | 2026-12-31T02:00 | MORE@UTM | Tennessee-Martin Skyhawks -9.5 (-120) | `pin_value` 324-285 (-0.6%) | consensus_gap | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers -18.5 (-120) | `pin_value` 324-285 (-0.6%) | - | yes |
| BENCH | 2026-12-30T19:00 | STAN@ND | Under 140.5 (-110) | `follow_move` 603-568 (-1.6%) | - |  |
| BENCH | 2026-12-30T23:00 | SJU@PROV | Under 152.5 (-105) | `follow_move` 603-568 (-1.6%) | - | yes |
| BENCH | 2026-12-30T23:00 | NIU@YSU | Over 144.5 (-110) | `follow_move` 603-568 (-1.6%) | - | yes |
| BENCH | 2026-12-31T00:00 | URI@JOES | Under 142.5 (-110) | `follow_move` 603-568 (-1.6%) | - |  |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Over 155.5 (-110) | `follow_move` 603-568 (-1.6%) | - | yes |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | Under 159.5 (-110) | `follow_move` 603-568 (-1.6%) | - |  |
| BENCH | 2026-12-31T00:00 | COLG@BUCK | Over 138.5 (-115) | `follow_move` 603-568 (-1.6%) | - |  |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | Over 141.5 (-110) | `follow_move` 603-568 (-1.6%) | - |  |
| BENCH | 2026-12-31T00:00 | WRST@CLEV | Over 149.5 (-110) | `follow_move` 603-568 (-1.6%) | - |  |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Under 154.5 (-110) | `follow_move` 603-568 (-1.6%) | - | yes |
| BENCH | 2026-12-31T00:30 | TULN@UAB | Over 151.5 (-115) | `follow_move` 603-568 (-1.6%) | - |  |
| BENCH | 2026-12-31T01:00 | XAV@GTWN | Under 159.5 (-110) | `follow_move` 603-568 (-1.6%) | - | yes |
| BENCH | 2026-12-30T19:00 | ARMY@HC | Army Black Knights -3.5 (-110) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-30T21:00 | CAL@UNC | North Carolina Tar Heels -5.5 (-106) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-30T21:00 | ORE@OSU | Oregon Ducks +9.5 (-110) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-30T23:00 | SJU@PROV | St. John's Red Storm -4.5 (-102) | `follow_move` 486-471 (-2.6%) | - | yes |
| BENCH | 2026-12-30T23:00 | USC@PUR | Purdue Boilermakers -2.5 (-110) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-31T00:00 | URI@JOES | Saint Joseph's (PA) Hawks -6.5 (-110) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-31T00:00 | MILW@DET | Milwaukee Panthers -4.5 (-106) | `follow_move` 486-471 (-2.6%) | - | yes |
| BENCH | 2026-12-31T00:00 | RMU@PFW | Robert Morris Colonials +1.5 (-102) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave +4.5 (-102) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies +6.5 (-114) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-31T01:00 | GW@L-IL | George Washington Colonials -4.5 (-102) | `follow_move` 486-471 (-2.6%) | - |  |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | Lindenwood Lions +5.5 (-102) | `follow_move` 486-471 (-2.6%) | - | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates +18.5 (-102) | `follow_move` 486-471 (-2.6%) | - | yes |
| BENCH | 2026-12-30T19:00 | BU@L-MD | Loyola (MD) Greyhounds +11.5 (-120) | `consensus_gap` 114-105 (-3.1%) | - |  |
| BENCH | 2026-12-30T21:30 | AMER@LEH | Lehigh Mountain Hawks +3.5 (-120) | `consensus_gap` 114-105 (-3.1%) | - |  |
| BENCH | 2026-12-31T00:00 | MILW@DET | Detroit Mercy Titans +4.5 (-114) | `consensus_gap` 114-105 (-3.1%) | - | yes |
| BENCH | 2026-12-30T17:00 | TOL@MICH | Michigan Wolverines ML -10000 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, follow_move | yes |
| BENCH | 2026-12-30T18:00 | CHAT@WCU | Western Carolina Catamounts ML -138 | `public_75` 35-6 (-4.5%) | with_public_85_100, public_65, consensus_gap | yes |
| BENCH | 2026-12-30T19:00 | STAN@ND | Notre Dame Fighting Irish ML -220 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T19:00 | BU@L-MD | Boston University Terriers ML -650 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-30T19:00 | ARMY@HC | Army Black Knights ML -160 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T21:00 | CAL@UNC | North Carolina Tar Heels ML -215 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T21:00 | HALL@DEP | DePaul Blue Demons ML -188 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, follow_move, consensus_gap | yes |
| BENCH | 2026-12-30T21:00 | ORE@OSU | Ohio State Buckeyes ML -490 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65 | yes |
| BENCH | 2026-12-30T21:30 | AMER@LEH | American Eagles ML -152 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, follow_move | yes |
| BENCH | 2026-12-30T23:00 | SJU@PROV | St. John's Red Storm ML -176 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-30T23:00 | FUR@VMI | Furman Paladins ML -320 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-30T23:00 | TNTC@WOF | Tennessee Tech Golden Eagles ML -600 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:00 | LAS@DAY | Dayton Flyers ML -650 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65 | yes |
| BENCH | 2026-12-31T00:00 | WRST@CLEV | Wright State Raiders ML -580 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-31T00:00 | RICH@GMU | George Mason Patriots ML -385 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Duke Blue Devils ML -4000 | `public_75` 35-6 (-4.5%) | with_public_85_100, public_65 | yes |
| BENCH | 2026-12-31T02:00 | MORE@UTM | Tennessee-Martin Skyhawks ML -490 | `public_75` 35-6 (-4.5%) | money_level, with_public_85_100, public_65, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T18:00 | CHAT@WCU | Chattanooga Mocs ML +116 | `money_level` 867-365 (-5.4%) | money_delta, pin_rlm, money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Georgia Tech Yellow Jackets ML +1400 | `money_level` 867-365 (-5.4%) | money_moving, sharp_gap, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T23:00 | ETSU@MER | Mercer Bears ML -108 | `follow_move` 566-576 (-8.5%) | consensus_gap |  |
| BENCH | 2026-12-31T00:00 | URI@JOES | Saint Joseph's (PA) Hawks ML -275 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Fordham Rams ML +188 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T00:00 | MILW@DET | Milwaukee Panthers ML -188 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T00:00 | RMU@PFW | Robert Morris Colonials ML +108 | `follow_move` 566-576 (-8.5%) | consensus_gap |  |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | Northern Kentucky Norse ML -140 | `follow_move` 566-576 (-8.5%) | consensus_gap |  |
| BENCH | 2026-12-31T00:00 | COLG@BUCK | Bucknell Bison ML +126 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | The Citadel Bulldogs ML +215 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T00:00 | GB@OAK | Oakland Golden Grizzlies ML -152 | `follow_move` 566-576 (-8.5%) | consensus_gap |  |
| BENCH | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave ML +172 | `follow_move` 566-576 (-8.5%) | - |  |
| BENCH | 2026-12-31T01:00 | XAV@GTWN | Xavier Musketeers ML -138 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies ML +215 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T01:00 | GW@L-IL | George Washington Colonials ML -176 | `follow_move` 566-576 (-8.5%) | - | yes |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars ML -240 | `follow_move` 566-576 (-8.5%) | consensus_gap |  |
| BENCH | 2026-12-30T19:00 | ARMY@HC | Holy Cross Crusaders ML +132 | `money_delta` 127-292 (-8.8%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T21:00 | ORE@OSU | Oregon Ducks ML +375 | `money_delta` 127-292 (-8.8%) | pin_rlm, money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T21:00 | HALL@DEP | Seton Hall Pirates ML +158 | `pin_rlm` 74-203 (-11.6%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:00 | LAS@DAY | La Salle Explorers ML +480 | `pin_rlm` 74-203 (-11.6%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T21:30 | AMER@LEH | Lehigh Mountain Hawks ML +128 | `money_moving` 499-637 (-12.3%) | sharp_gap, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T23:00 | FUR@VMI | VMI Keydets ML +260 | `consensus_gap` 333-278 (-13.1%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T23:00 | NIU@YSU | Northern Illinois Huskies ML -115 | `consensus_gap` 333-278 (-13.1%) | - |  |
| BENCH | 2026-12-31T00:00 | URI@JOES | Rhode Island Rams ML +220 | `consensus_gap` 333-278 (-13.1%) | - | yes |
| BENCH | 2026-12-31T00:00 | DAV@DUQ | Davidson Wildcats ML -150 | `consensus_gap` 333-278 (-13.1%) | - |  |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Saint Louis Billikens ML -225 | `consensus_gap` 333-278 (-13.1%) | - | yes |
| BENCH | 2026-12-31T00:00 | MILW@DET | Detroit Mercy Titans ML +155 | `consensus_gap` 333-278 (-13.1%) | - | yes |
| BENCH | 2026-12-31T00:00 | COLG@BUCK | Colgate Raiders ML -150 | `consensus_gap` 333-278 (-13.1%) | - | yes |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | UNC Greensboro Spartans ML -265 | `consensus_gap` 333-278 (-13.1%) | - | yes |
| BENCH | 2026-12-31T01:00 | LOU@VT | Louisville Cardinals ML -118 | `consensus_gap` 333-278 (-13.1%) | - |  |
| BENCH | 2026-12-31T01:00 | VCU@SBON | VCU Rams ML -265 | `consensus_gap` 333-278 (-13.1%) | - | yes |
| BENCH | 2026-12-31T01:00 | GW@L-IL | Loyola (IL) Ramblers ML +146 | `consensus_gap` 333-278 (-13.1%) | - | yes |
| BENCH | 2026-12-31T01:00 | STET@UALR | Little Rock Trojans ML -300 | `consensus_gap` 333-278 (-13.1%) | - |  |
| BENCH | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates ML +1280 | `consensus_gap` 333-278 (-13.1%) | - |  |
| BENCH | 2026-12-30T17:00 | TOL@MICH | Toledo Rockets ML +2200 | `fade_public_65` 81-303 (-29.7%) | fade_public_85_100 | yes |
| BENCH | 2026-12-30T19:00 | STAN@ND | Stanford Cardinal ML +184 | `fade_public_65` 81-303 (-29.7%) | fade_public_85_100 | yes |
| BENCH | 2026-12-30T19:00 | BU@L-MD | Loyola (MD) Greyhounds ML +470 | `fade_public_65` 81-303 (-29.7%) | fade_public_85_100 | yes |
| BENCH | 2026-12-30T21:00 | CAL@UNC | California Bears ML +176 | `fade_public_65` 81-303 (-29.7%) | fade_public_85_100 | yes |
| BENCH | 2026-12-30T23:00 | SJU@PROV | Providence Friars ML +146 | `fade_public_65` 81-303 (-29.7%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:00 | WRST@CLEV | Cleveland State Vikings ML +430 | `fade_public_65` 81-303 (-29.7%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T01:00 | CSU@WIS | Colorado State Rams ML +430 | `fade_public_65` 81-303 (-29.7%) | fade_public_85_100 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
