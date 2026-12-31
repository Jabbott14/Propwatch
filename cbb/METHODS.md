# CBB methods, ranked

Generated 2026-12-31 17:33 UTC by `methods.py` from 2123 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (17)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 57-98 (+18.4%) | -8.4u COOLING | 81-143 (-2.0%) | 6-18 (-37.1%) | 5-14 (-38.0%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 91-65 (+12.1%) | +3.1u | 158-159 (-4.3%) | 9-9 (-4.0%) | 9-7 (+8.2%) | 2026-12-03 |
| 3 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 24-14 (+19.8%) | +4.6u | 365-372 (-5.7%) | 27-23 (+2.2%) | 24-15 (+16.4%) | 2026-12-27 |
| 4 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 59-41 (+12.4%) | +6.5u | 25-24 (-2.5%) | 7-6 (+1.5%) | 7-5 (+10.3%) | 2026-11-21 |
| 5 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 138-108 (+7.7%) | +1.1u | 77-66 (+3.2%) | 8-7 (+2.1%) | 8-5 (+17.8%) | 2026-11-21 |
| 6 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 28-20 (+11.0%) | +2.9u | 456-476 (-6.4%) | 28-27 (-3.4%) | 26-21 (+4.9%) | 2026-12-27 |
| 7 | moneyline | `pin_move` | Pinnacle moved this way | 258-275 (+5.5%) | +5.9u | 104-106 (+1.8%) | 19-21 (+0.9%) | 15-18 (-4.8%) | 2026-11-21 |
| 8 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 18-13 (+11.3%) | +1.0u | 386-360 (-0.9%) | 24-21 (+2.0%) | 19-15 (+7.5%) | 2026-12-27 |
| 9 | total | `consensus_gap` | FanDuel better than the other books | 173-142 (+3.9%) | -3.0u COOLING | 107-102 (-3.3%) | 34-36 (-7.9%) | 13-11 (+2.2%) | 2026-11-21 |
| 10 | total | `pin_value` | FanDuel's number better than Pinnacle's | 395-331 (+3.2%) | +0.7u | 181-161 (+0.5%) | 30-39 (-17.6%) | 35-24 (+12.5%) | 2026-11-21 |
| 11 | spread | `fade_public_65` | 65%+ of tickets on the other side | 97-83 (+3.1%) | -6.5u COOLING | 284-254 (+1.0%) | 33-30 (-0.2%) | 26-19 (+10.1%) | 2026-12-13 |
| 12 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 211-185 (+2.2%) | +4.8u | 122-104 (+3.4%) | 18-19 (-7.1%) | 14-11 (+7.3%) | 2026-11-21 |
| 13 | total | `money_delta` | big money swing this way | 274-247 (+0.8%) | -4.8u COOLING | 147-135 (-0.2%) | 33-31 (-1.2%) | 22-20 (+0.4%) | 2026-11-21 |
| 14 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 337-291 (+0.3%) | +5.9u | 163-150 (-2.5%) | 35-25 (+8.9%) | 30-12 (+33.8%) | 2026-11-21 |
| 15 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 24-21 (+2.0%) | +0.9u | 390-395 (-5.0%) | 28-18 (+16.6%) | 28-15 (+25.1%) | 2026-12-27 |
| 16 | moneyline | `public_75` | 75%+ of tickets on this side | 68-15 (+0.5%) | -1.5u COOLING | 1203-396 (-4.0%) | 69-16 (+0.1%) | 68-15 (+0.8%) | 2026-12-27 |
| 17 | spread | `old_strong` | 3 of the 5 original signals | 57-52 (+0.0%) | +4.7u | 77-78 (-4.3%) | 6-6 (-5.1%) | 6-3 (+27.3%) | 2026-12-03 |

## TRIAL (43)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 18 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 11-2 (+60.4%) | +7.8u | 123-100 (+5.6%) | 8-3 (+38.3%) | 8-2 (+52.8%) | 2026-12-27 |
| 19 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 7-5 (+38.9%) | +4.7u | 138-133 (+4.1%) | 14-13 (+12.3%) | 8-6 (+8.7%) | 2026-12-27 |
| 20 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 15-8 (+23.9%) | +2.7u | 193-178 (-0.5%) | 13-11 (+3.2%) | 11-7 (+16.7%) | 2026-12-27 |
| 21 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 10-6 (+19.6%) | +3.1u | 218-193 (+1.7%) | 8-9 (-9.9%) | 8-6 (+9.4%) | 2026-12-27 |
| 22 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 6-3 (+27.8%) | +2.5u | 92-79 (+2.9%) | 13-11 (+4.2%) | 5-4 (+6.6%) | 2026-12-27 |
| 23 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 14-10 (+10.9%) | +0.9u | 224-226 (-4.8%) | 21-21 (-4.3%) | 12-9 (+9.2%) | 2026-12-27 |
| 24 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 2-0 (+89.8%) | +1.8u | 32-33 (-8.7%) | 2-2 (-5.5%) | 2-0 (+89.8%) | 2026-12-27 |
| 25 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-6 (+12.4%) | +1.9u | 35-14 (+36.7%) | 16-14 (+0.5%) | 9-8 (+0.3%) | 2026-12-27 |
| 26 | total | `with_public_65_74` | 65-74% of tickets on this side | 10-7 (+10.9%) | +1.9u | 175-181 (-6.3%) | 25-19 (+8.0%) | 11-8 (+10.1%) | 2026-12-27 |
| 27 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 6-4 (+13.8%) | +1.4u | 98-54 (+22.8%) | 1-5 (-68.8%) | 2-3 (-23.6%) | 2026-12-28 |
| 28 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 5-2 (+19.4%) | +1.4u | 99-80 (-4.6%) | 7-4 (+6.1%) | 5-2 (+20.9%) | 2026-12-27 |
| 29 | spread | `with_public_75_84` | 75-84% of tickets on this side | 5-3 (+16.0%) | +1.3u | 76-96 (-16.4%) | 11-13 (-13.2%) | 2-5 (-46.5%) | 2026-12-27 |
| 30 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 4-3 (+16.9%) | +1.2u | 38-35 (+5.0%) | 7-3 (+41.8%) | 5-1 (+71.7%) | 2026-12-27 |
| 31 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+98.0%) | +1.0u | 13-20 (-21.0%) | 4-3 (+12.4%) | 0-2 (-100.0%) | 2026-12-27 |
| 32 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 7-6 (+5.4%) | +0.7u | 128-113 (+2.3%) | 10-13 (-15.9%) | 7-8 (-10.3%) | 2026-12-27 |
| 33 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 2-1 (+27.3%) | +0.8u | 74-40 (+24.2%) | 9-7 (+7.2%) | 2-0 (+88.9%) | 2026-12-28 |
| 34 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 7-6 (+4.1%) | +0.5u | 148-170 (-10.9%) | 17-15 (+1.8%) | 5-8 (-25.9%) | 2026-12-27 |
| 35 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 15-14 (+0.1%) | -4.5u | 292-307 (-6.3%) | 27-24 (+1.3%) | 17-16 (-0.3%) | 2026-12-27 |
| 36 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 10-9 (+0.4%) | +0.1u | 173-137 (+6.6%) | 12-12 (-4.4%) | 8-6 (+9.9%) | 2026-12-27 |
| 37 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 6-6 (-2.8%) | -0.3u | 142-146 (-5.3%) | 7-8 (-10.3%) | 5-5 (-2.9%) | 2026-12-27 |
| 38 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 2-2 (-2.6%) | -0.1u | 66-73 (-8.9%) | 1-2 (-35.2%) | 1-2 (-35.2%) | 2026-12-27 |
| 42 | total | `with_public_50_59` | 50-59% of tickets on this side | 9-10 (-9.9%) | -1.9u | 137-173 (-15.7%) | 12-12 (-4.3%) | 6-8 (-18.4%) | 2026-12-27 |
| 43 | spread | `public_75` | 75%+ of tickets on this side | 11-12 (-9.4%) | -1.1u | 90-131 (-22.8%) | 19-20 (-7.8%) | 10-14 (-20.5%) | 2026-12-27 |
| 44 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 2-3 (-22.2%) | -1.1u | 71-55 (+8.5%) | 2-5 (-45.5%) | 2-2 (-4.7%) | 2026-12-27 |
| 45 | spread | `with_public_60_64` | 60-64% of tickets on this side | 6-7 (-14.1%) | -1.8u | 170-148 (+1.6%) | 15-17 (-11.3%) | 8-5 (+16.4%) | 2026-12-27 |
| 46 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 20-13 (+11.8%) | 3-4 (-21.5%) | 2-0 (+72.7%) | 2026-12-27 |
| 47 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 3-4 (-24.3%) | -1.7u | 35-38 (-12.4%) | 3-7 (-44.0%) | 1-5 (-69.2%) | 2026-12-27 |
| 48 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 5-9 (-17.0%) | -2.4u | 99-157 (+21.0%) | 6-12 (-16.2%) | 5-10 (-21.5%) | 2026-12-27 |
| 49 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 1-3 (-43.8%) | -1.8u | 44-94 (+30.4%) | 7-8 (+43.5%) | 2-5 (-26.7%) | 2026-12-27 |
| 50 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 1-3 (-43.8%) | -1.8u | 44-109 (+28.0%) | 7-9 (+34.6%) | 1-4 (-42.4%) | 2026-12-27 |
| 51 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 3-5 (-28.0%) | -2.2u | 96-76 (+7.1%) | 13-11 (+2.8%) | 5-2 (+36.8%) | 2026-12-27 |
| 52 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 4-6 (-25.3%) | -2.5u | 84-50 (+18.6%) | 3-5 (-29.6%) | 3-5 (-29.6%) | 2026-12-28 |
| 53 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-2 (-100.0%) | -2.0u | 36-30 (+5.3%) | 1-3 (-54.2%) | 1-1 (-8.4%) | 2026-12-27 |
| 54 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-2 (-100.0%) | -2.0u | 33-32 (+0.0%) | 2-2 (-6.4%) | 0-2 (-100.0%) | 2026-12-27 |
| 55 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 7-10 (-21.3%) | -3.6u | 181-175 (-2.5%) | 19-25 (-17.1%) | 8-11 (-19.1%) | 2026-12-27 |
| 56 | spread | `with_public_85_100` | 85-100% of tickets on this side | 6-9 (-22.9%) | -3.4u | 14-35 (-45.3%) | 14-16 (-11.3%) | 8-9 (-9.7%) | 2026-12-27 |
| 57 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 2-5 (-39.3%) | -2.8u | 80-99 (+0.3%) | 4-7 (-23.3%) | 2-5 (-39.3%) | 2026-12-27 |
| 58 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 1-4 (-53.6%) | -2.7u | 26-81 (+33.0%) | 1-6 (+5.7%) | 0-4 (-100.0%) | 2026-12-27 |
| 59 | total | `with_public_60_64` | 60-64% of tickets on this side | 3-6 (-35.4%) | -3.2u | 79-92 (-12.0%) | 11-13 (-12.5%) | 4-5 (-15.5%) | 2026-12-27 |
| 60 | spread | `with_public_65_74` | 65-74% of tickets on this side | 10-14 (-22.2%) | -3.2u | 226-224 (-4.6%) | 21-21 (-5.3%) | 9-12 (-19.5%) | 2026-12-27 |
| 61 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 3-8 (-37.8%) | -4.2u | 82-140 (+15.9%) | 4-8 (-18.2%) | 3-5 (-18.0%) | 2026-12-27 |
| 62 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 3-9 (-40.5%) | -4.9u | 70-128 (+13.5%) | 5-11 (-18.8%) | 3-8 (-34.0%) | 2026-12-27 |
| 63 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 6-17 (-36.9%) | -5.5u | 149-344 (-8.4%) | 6-22 (-44.2%) | 5-16 (-41.8%) | 2026-12-27 |

## BENCH (42)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 64 | total | `pin_move` | Pinnacle moved this way | 433-400 (-0.8%) | -3.0u | 202-195 (-2.7%) | 30-28 (-1.3%) | 29-27 (-1.0%) | 2026-11-21 |
| 65 | spread | `money_level` | majority of the money | 665-614 (-1.2%) | +0.8u | 320-335 (-7.1%) | 52-47 (-0.9%) | 52-47 (-0.3%) | 2026-11-21 |
| 66 | total | `follow_move` | FanDuel moved this way | 625-584 (-1.2%) | +2.9u | 301-305 (-5.0%) | 57-45 (+6.7%) | 51-39 (+8.5%) | 2026-11-21 |
| 67 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 28-71 (-1.4%) | -8.8u | 18-55 (+13.5%) | 3-9 (-9.6%) | 1-6 (-74.0%) | 2026-11-21 |
| 68 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 63-13 (-1.2%) | -0.2u | 1104-316 (-3.9%) | 68-13 (+2.9%) | 63-13 (-1.1%) | 2026-12-27 |
| 69 | moneyline | `public_65` | 65%+ of tickets on this side | 71-19 (-1.4%) | -0.8u | 1238-434 (-4.4%) | 72-20 (-1.4%) | 69-20 (-4.0%) | 2026-12-27 |
| 70 | spread | `pin_move` | Pinnacle moved this way | 409-390 (-2.2%) | +1.2u | 195-216 (-9.3%) | 29-27 (-1.4%) | 29-26 (+0.5%) | 2026-11-21 |
| 71 | spread | `follow_move` | FanDuel moved this way | 505-486 (-2.2%) | +3.3u | 250-266 (-7.5%) | 45-43 (-1.5%) | 37-37 (-3.9%) | 2026-11-21 |
| 72 | total | `public_65` | 65%+ of tickets on this side | 42-39 (-1.6%) | +4.6u | 757-755 (-4.9%) | 57-47 (+4.2%) | 46-39 (+2.8%) | 2026-12-27 |
| 73 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 257-249 (-2.3%) | -4.5u | 88-108 (-14.0%) | 29-25 (+2.8%) | 18-17 (-0.4%) | 2026-11-21 |
| 74 | spread | `consensus_gap` | FanDuel better than the other books | 118-107 (-2.4%) | -1.5u | 86-75 (-1.0%) | 33-26 (+3.1%) | 15-4 (+46.7%) | 2026-11-21 |
| 75 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 72-69 (-2.5%) | +4.6u | 42-44 (-6.8%) | 8-9 (-10.6%) | 8-5 (+16.9%) | 2026-11-21 |
| 76 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 20-19 (-2.2%) | +2.8u | 392-339 (+2.2%) | 27-21 (+7.2%) | 20-16 (+6.1%) | 2026-12-27 |
| 77 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 128-128 (-3.5%) | -0.6u | 47-47 (-3.7%) | 13-14 (-7.0%) | 10-8 (+6.9%) | 2026-11-21 |
| 78 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 15-15 (-3.5%) | -4.5u | 209-207 (-3.6%) | 23-25 (-8.1%) | 11-13 (-11.6%) | 2026-12-27 |
| 79 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 25-25 (-4.3%) | -2.9u | 501-457 (-0.1%) | 27-26 (-2.9%) | 25-24 (-2.5%) | 2026-12-27 |
| 80 | spread | `money_delta` | big money swing this way | 210-209 (-4.5%) | +2.8u | 125-128 (-5.6%) | 26-24 (-1.0%) | 26-15 (+21.4%) | 2026-11-21 |
| 81 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 17-17 (-4.5%) | -0.9u | 365-375 (-5.2%) | 27-35 (-16.4%) | 20-22 (-8.6%) | 2026-12-27 |
| 82 | total | `with_public_85_100` | 85-100% of tickets on this side | 17-17 (-4.6%) | -0.9u | 375-365 (-4.0%) | 35-27 (+7.5%) | 22-20 (-0.4%) | 2026-12-27 |
| 83 | total | `public_75` | 75%+ of tickets on this side | 32-32 (-4.9%) | +2.9u | 582-574 (-4.5%) | 46-38 (+4.1%) | 35-31 (+0.7%) | 2026-12-27 |
| 84 | spread | `money_moving` | money shifting this way | 629-629 (-4.9%) | -2.8u | 326-321 (-4.2%) | 53-47 (+0.4%) | 53-47 (+0.8%) | 2026-11-21 |
| 85 | total | `with_public_75_84` | 75-84% of tickets on this side | 15-15 (-5.3%) | +2.7u | 207-209 (-5.5%) | 25-23 (-1.1%) | 13-11 (+2.5%) | 2026-12-27 |
| 86 | total | `sharp_gap` | money % above ticket % | 667-678 (-5.2%) | +6.7u | 328-345 (-6.8%) | 55-53 (-3.1%) | 58-48 (+4.6%) | 2026-11-21 |
| 87 | spread | `sharp_gap` | money % above ticket % | 625-633 (-5.5%) | -2.8u | 329-318 (-3.3%) | 50-50 (-5.3%) | 52-47 (-0.2%) | 2026-11-21 |
| 88 | moneyline | `money_level` | majority of the money | 898-382 (-5.7%) | -2.3u | 423-160 (-4.2%) | 69-24 (-5.4%) | 68-25 (-9.2%) | 2026-11-21 |
| 89 | total | `fade_public_65` | 65%+ of tickets on the other side | 207-215 (-5.9%) | -6.6u | 587-584 (-3.8%) | 47-57 (-13.4%) | 39-46 (-11.8%) | 2026-12-13 |
| 90 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 14-16 (-7.7%) | +2.3u | 266-297 (+2.8%) | 19-21 (+0.9%) | 13-13 (+3.4%) | 2026-12-27 |
| 91 | total | `money_moving` | money shifting this way | 664-689 (-6.2%) | +6.7u | 323-353 (-8.6%) | 58-50 (+2.2%) | 56-50 (+0.8%) | 2026-11-21 |
| 92 | total | `money_level` | majority of the money | 695-715 (-6.4%) | +2.9u | 358-329 (-0.6%) | 56-53 (-2.3%) | 61-48 (+6.3%) | 2026-11-21 |
| 93 | moneyline | `money_delta` | big money swing this way | 135-303 (-8.0%) | +1.0u | 50-169 (-20.4%) | 11-26 (-21.4%) | 7-17 (-19.1%) | 2026-11-21 |
| 94 | moneyline | `follow_move` | FanDuel moved this way | 592-595 (-8.3%) | +3.5u | 321-205 (-3.8%) | 48-41 (-16.4%) | 45-42 (-20.4%) | 2026-11-21 |
| 95 | spread | `with_public_50_59` | 50-59% of tickets on this side | 21-24 (-11.1%) | -2.8u | 395-390 (-4.2%) | 18-28 (-25.7%) | 15-28 (-34.0%) | 2026-12-27 |
| 96 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 77-211 (-11.2%) | -9.2u | 39-77 (+17.1%) | 4-20 (-36.8%) | 3-14 (-38.1%) | 2026-11-21 |
| 97 | spread | `public_65` | 65%+ of tickets on this side | 21-26 (-15.9%) | +4.4u | 316-355 (-10.6%) | 30-33 (-10.1%) | 19-26 (-20.0%) | 2026-12-27 |
| 98 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 159-400 (-11.9%) | -3.3u | 54-110 (-1.5%) | 12-33 (-32.1%) | 10-29 (-34.0%) | 2026-11-21 |
| 99 | moneyline | `consensus_gap` | FanDuel better than the other books | 345-285 (-12.8%) | -1.6u | 141-279 (-20.0%) | 47-44 (-17.9%) | 30-30 (-24.7%) | 2026-11-21 |
| 100 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 101-261 (-13.1%) | -7.5u | 39-80 (+1.9%) | 5-22 (-49.7%) | 4-16 (-49.0%) | 2026-11-21 |
| 101 | moneyline | `money_moving` | money shifting this way | 520-664 (-12.7%) | -7.5u | 214-321 (-8.3%) | 48-43 (-18.0%) | 44-42 (-17.5%) | 2026-11-21 |
| 102 | moneyline | `sharp_gap` | money % above ticket % | 515-674 (-13.2%) | -7.5u | 206-331 (-10.0%) | 47-45 (-21.3%) | 39-46 (-24.7%) | 2026-11-21 |
| 103 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 10-25 (-26.8%) | -3.3u | 193-473 (-8.8%) | 12-33 (-32.1%) | 10-27 (-30.4%) | 2026-12-27 |
| 104 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 92-339 (-30.5%) | -5.7u | 361-970 (-13.2%) | 20-72 (-39.9%) | 20-69 (-38.8%) | 2026-12-13 |
| 105 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 13-63 (-47.0%) | -7.0u | 316-1104 (-19.3%) | 13-68 (-49.4%) | 13-63 (-47.5%) | 2026-12-27 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 9-10 (-9.9%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 3-6 (-35.4%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 10-7 (+10.9%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 15-15 (-5.3%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 17-17 (-4.6%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 21-24 (-11.1%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 6-7 (-14.1%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 10-14 (-22.2%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 5-3 (+16.0%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 6-9 (-22.9%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 2-0 (+89.8%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-1 (-100.0%) | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 3-4 (-24.3%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 5-2 (+19.4%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 63-13 (-1.2%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-31T18:00 | TROY@APP | Troy Trojans ML +290 | `old_strong` 57-98 (+18.4%) | pin_move, justin_fade+line+pin, justin_quiet_money+pin, justin_quiet_money, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T18:00 | MONM@STON | Monmouth Hawks ML +270 | `old_strong` 57-98 (+18.4%) | pin_move, pin_holding+good_number, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, follow_move, rlm_quiet, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T18:00 | USM@GAST | Southern Miss Golden Eagles ML +220 | `old_strong` 57-98 (+18.4%) | pin_move, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, follow_move, rlm_quiet, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T19:00 | NCAT@ELON | North Carolina A&T Aggies ML +202 | `old_strong` 57-98 (+18.4%) | pin_move, justin_fade+line+pin, justin_quiet_money+pin, justin_fade+line+pin+limit, justin_quiet_money, pin_holding, money_delta, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T19:00 | ARST@JMU | Arkansas State Red Wolves ML +126 | `old_strong` 57-98 (+18.4%) | pin_move, pin_holding+good_number, justin_fade+line+pin, auto_consensus_gap+fade60+fd_ok, auto_consensus_gap+fade60+pin_hold, justin_fade+line+pin+limit, pin_holding, follow_move, rlm_quiet, consensus_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T20:00 | UWG@LIP | West Georgia Wolves ML +180 | `old_strong` 57-98 (+18.4%) | pin_move, pin_holding+good_number, justin_quiet_money+pin, justin_quiet_money, pin_holding, money_delta, follow_move, pin_rlm, rlm_ratio, money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T21:00 | USA@MRSH | South Alabama Jaguars ML +310 | `old_strong` 57-98 (+18.4%) | justin_quiet_money, money_delta, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T21:00 | FIU@NMSU | Florida International Golden Panthers ML +110 | `old_strong` 57-98 (+18.4%) | pin_move, pin_holding+good_number, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, follow_move, rlm_quiet, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T22:00 | SUU@EWU | Southern Utah Thunderbirds ML +188 | `old_strong` 57-98 (+18.4%) | pin_move, justin_fade+line+pin, follow_move, rlm_quiet, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T22:00 | EKY@UWF | Eastern Kentucky Colonels ML -113 | `old_strong` 57-98 (+18.4%) | justin_quiet_money, money_delta, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| LEAD | 2026-12-31T18:00 | MONM@STON | Under 134.5 (-105) | `old_strong` 91-65 (+12.1%) | justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, pin_move, follow_move, rlm_quiet, pin_holding+good_number, pin_holding, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2026-12-31T18:00 | USM@GAST | Under 146.5 (-105) | `old_strong` 91-65 (+12.1%) | justin_quiet_money, money_delta, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, fade_public_65_74, pin_move, follow_move, rlm_quiet, pin_holding, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T21:00 | NAU@WEB | Under 152.5 (-105) | `old_strong` 91-65 (+12.1%) | justin_quiet_money, pin_value, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, fade_public_65_74, pin_move, follow_move, rlm_quiet, pin_holding+good_number, pin_holding, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-01T00:00 | CONN@BUT | Under 143.5 (-110) | `old_strong` 91-65 (+12.1%) | pin_rlm, justin_quiet_money, pin_value, rlm_ratio, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, pin_move, follow_move, rlm_quiet, pin_holding+good_number, pin_holding, fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T18:00 | MONM@STON | Monmouth Hawks +7.5 (-105) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, fade_public_65, old_strong, justin_quiet_money+pin, justin_quiet_money, fade_public_65_74, justin_fade+line, justin_fade+line+pin, mined_sharp_steady_low_total, justin_fade+line+pin+limit, pin_move, follow_move, rlm_quiet, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T18:00 | USM@GAST | Southern Miss Golden Eagles +6.5 (-110) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, fade_public_65, old_strong, justin_quiet_money+pin, justin_quiet_money, fade_public_65_74, justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, pin_move, follow_move, rlm_quiet, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T19:00 | NCAT@ELON | North Carolina A&T Aggies +5.5 (-102) | `pin_holding+good_number` 24-14 (+19.8%) | pin_rlm, pin_holding, fade_public_65, old_strong, justin_quiet_money+pin, justin_quiet_money, fade_public_75_84, pin_move, follow_move, rlm_ratio, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T19:00 | ARST@JMU | Arkansas State Red Wolves +2.5 (-102) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_move, follow_move | yes |
| LEAD | 2026-12-31T19:00 | FGCU@CARK | Central Arkansas Bears -6.5 (-114) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_value, with_public_65_74, money_level, pin_move, public_65 | yes |
| LEAD | 2026-12-31T19:00 | PEAY@QUC | Queens Royals -7.5 (-114) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_value, with_public_75_84, public_75, money_level, pin_move, follow_move, money_moving, sharp_gap, public_65 | yes |
| LEAD | 2026-12-31T21:00 | NAU@WEB | Northern Arizona Lumberjacks -4.5 (-110) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_value, money_level, pin_move, follow_move, money_moving, sharp_gap, with_public_50_59 | yes |
| LEAD | 2026-12-31T21:00 | PRST@MTST | Montana State Bobcats -7.5 (-110) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, money_level, pin_move, follow_move, with_public_50_59 | yes |
| LEAD | 2026-12-31T22:00 | MARQ@CREI | Creighton Bluejays -2.5 (-106) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, fade_public_50_59, justin_quiet_money+pin, justin_quiet_money, pin_move, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T22:00 | UCSD@CSF | Cal State Fullerton Titans -6.5 (-106) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_value, with_public_75_84, public_75, money_level, pin_move, follow_move, money_moving, sharp_gap, public_65 | yes |
| LEAD | 2026-12-31T23:00 | UNCO@MONT | Montana Grizzlies -5.5 (-105) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_move |  |
| LEAD | 2026-12-31T23:00 | WKU@KENN | Western Kentucky Hilltoppers -1.5 (-120) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_value, pin_move, consensus_gap |  |
| LEAD | 2027-01-01T01:30 | TNST@USI | Tennessee State Tigers -8.5 (-110) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_move |  |
| LEAD | 2027-01-01T02:00 | UTU@IDHO | Idaho Vandals -5.5 (-120) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, pin_value, with_public_75_84, public_75, money_level, pin_move, public_65 | yes |
| LEAD | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos -9.5 (-102) | `pin_holding+good_number` 24-14 (+19.8%) | pin_holding, with_public_75_84, public_75, money_level, pin_move, follow_move, money_moving, sharp_gap, public_65 | yes |
| LEAD | 2026-12-31T18:00 | TROY@APP | Troy Trojans +8.5 (-110) | `pin_rlm` 59-41 (+12.4%) | fade_public_65, old_strong, justin_quiet_money+pin, justin_quiet_money, fade_public_65_74, justin_fade+line, justin_fade+line+pin, pin_move, follow_move, rlm_ratio, rlm_quiet, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | CSN@SAC | Sacramento State Hornets +1.5 (-110) | `pin_rlm` 59-41 (+12.4%) | pin_value, fade_public_60_64, money_level, pin_move, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T22:00 | SUU@EWU | Southern Utah Thunderbirds +5.5 (-110) | `pin_rlm` 59-41 (+12.4%) | fade_public_65, old_strong, justin_quiet_money+pin, justin_quiet_money, justin_fade+line, justin_fade+line+pin, fade_public_75_84, pin_move, follow_move, rlm_ratio, rlm_quiet, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | FIU@NMSU | Under 153.5 (-110) | `pin_rlm` 138-108 (+7.7%) | fade_public_65_74, pin_move, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T21:00 | CSB@UVU | Utah Valley Wolverines -6.5 (-106) | `pin_holding` 28-20 (+11.0%) | with_public_65_74, money_level, pin_move, follow_move, public_65 | yes |
| LEAD | 2026-12-31T19:00 | DREX@WM | William & Mary Tribe ML -500 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, follow_move | yes |
| LEAD | 2026-12-31T19:00 | FGCU@CARK | Central Arkansas Bears ML -275 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, consensus_gap | yes |
| LEAD | 2026-12-31T19:00 | PEAY@QUC | Queens Royals ML -330 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | NAU@WEB | Northern Arizona Lumberjacks ML -192 | `pin_move` 258-275 (+5.5%) | public_75, with_public_85_100, public_65, money_level, pin_holding, follow_move, consensus_gap | yes |
| LEAD | 2026-12-31T21:00 | CSB@UVU | Utah Valley Wolverines ML -250 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, follow_move, consensus_gap | yes |
| LEAD | 2026-12-31T21:00 | PRST@MTST | Montana State Bobcats ML -315 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, follow_move, consensus_gap | yes |
| LEAD | 2026-12-31T22:00 | MARQ@CREI | Creighton Bluejays ML -137 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_75_84, public_65, money_level, pin_holding, follow_move, consensus_gap, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T22:00 | UCSD@CSF | Cal State Fullerton Titans ML -255 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T23:00 | UNCO@MONT | Montana Grizzlies ML -215 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding | yes |
| LEAD | 2026-12-31T23:00 | WKU@KENN | Western Kentucky Hilltoppers ML -132 | `pin_move` 258-275 (+5.5%) | pin_holding+good_number, fade_public_50_59, pin_value, money_level, pin_holding, money_delta, consensus_gap, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T01:00 | UNT@WICH | North Texas Mean Green ML +390 | `pin_move` 258-275 (+5.5%) | pin_holding+good_number, auto_consensus_gap+fade60+fd_ok, auto_consensus_gap+fade60+pin_hold, pin_holding, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| LEAD | 2027-01-01T01:30 | TNST@USI | Tennessee State Tigers ML -385 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, follow_move | yes |
| LEAD | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos ML -430 | `pin_move` 258-275 (+5.5%) | public_75, pin_holding+good_number, with_public_85_100, public_65, money_level, pin_holding, follow_move, consensus_gap, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T18:00 | TROY@APP | Under 135.5 (-105) | `justin_quiet_money` 18-13 (+11.3%) | rlm_ratio, justin_fade+line, follow_move, rlm_quiet, fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T19:00 | ULM@ODU | Under 137.5 (-115) | `justin_quiet_money` 18-13 (+11.3%) | consensus_gap, rlm_ratio, money_delta, justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T20:00 | UL@GASO | Under 138.5 (-110) | `justin_quiet_money` 18-13 (+11.3%) | rlm_ratio, justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T20:00 | JAC@UTA | Under 151.5 (-110) | `justin_quiet_money` 18-13 (+11.3%) | rlm_ratio, justin_fade+line, fade_public_65_74, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T20:30 | MOSU@SHSU | Under 143.5 (-110) | `justin_quiet_money` 18-13 (+11.3%) | rlm_ratio, justin_fade+line, follow_move, rlm_quiet, fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2026-12-31T21:00 | CSB@UVU | Under 152.5 (-105) | `justin_quiet_money` 18-13 (+11.3%) | money_delta, mined_quiet_side_full_limit, fade_public_50_59, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T21:00 | CSN@SAC | Over 167.5 (-110) | `justin_quiet_money` 18-13 (+11.3%) | mined_quiet_side_full_limit, fade_public_50_59, follow_move, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T21:00 | UNF@AC | Over 163.5 (-110) | `justin_quiet_money` 18-13 (+11.3%) | money_delta, fade_public_50_59, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T21:30 | SEMO@EIU | Under 139.5 (-110) | `justin_quiet_money` 18-13 (+11.3%) | rlm_ratio, money_delta, follow_move, fade_public_85_100, sharp_gap, fade_public_65, money_moving, money_level | yes |
| LEAD | 2026-12-31T22:00 | EKY@UWF | Under 147.5 (-110) | `justin_quiet_money` 18-13 (+11.3%) | rlm_ratio, justin_fade+line, fade_public_65_74, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-01T01:00 | UNT@WICH | Under 145.5 (-105) | `justin_quiet_money` 18-13 (+11.3%) | justin_fade+line, fade_public_65_74, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2026-12-31T18:00 | TROY@APP | Over 135.5 (-115) | `consensus_gap` 173-142 (+3.9%) | pin_value, public_65, public_75, with_public_75_84, money_level | yes |
| COOLING | 2026-12-31T18:00 | MONM@STON | Over 134.5 (-115) | `consensus_gap` 173-142 (+3.9%) | public_65, with_public_85_100, public_75, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-31T19:00 | DREX@WM | Over 153.5 (-110) | `consensus_gap` 173-142 (+3.9%) | with_public_60_64, money_level | yes |
| COOLING | 2026-12-31T20:00 | UWG@LIP | Under 164.5 (-115) | `consensus_gap` 173-142 (+3.9%) | pin_value, money_delta, mined_swing_quiet_game, fade_public_50_59, pin_move, pin_holding+good_number, pin_holding, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-31T21:00 | PRST@MTST | Over 149.5 (-115) | `consensus_gap` 173-142 (+3.9%) | pin_value, pin_move, follow_move, public_65, public_75, with_public_75_84, money_level | yes |
| COOLING | 2026-12-31T22:00 | CP@UCRV | Under 161.5 (-110) | `consensus_gap` 173-142 (+3.9%) | follow_move, public_65, public_75, with_public_75_84, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-31T22:00 | EKY@UWF | Over 147.5 (-110) | `consensus_gap` 173-142 (+3.9%) | pin_value, with_public_65_74, pin_move, public_65, pin_holding+good_number, pin_holding, money_level | yes |
| COOLING | 2026-12-31T23:00 | UNCO@MONT | Over 143.5 (-115) | `consensus_gap` 173-142 (+3.9%) | with_public_65_74, public_65, money_level | yes |
| COOLING | 2027-01-01T01:00 | UNT@WICH | Over 145.5 (-115) | `consensus_gap` 173-142 (+3.9%) | pin_value, with_public_65_74, public_65, money_level | yes |
| COOLING | 2027-01-01T02:00 | UTU@IDHO | Over 154.5 (-110) | `consensus_gap` 173-142 (+3.9%) | pin_value | yes |
| LEAD | 2026-12-31T18:00 | USM@GAST | Over 146.5 (-115) | `pin_value` 395-331 (+3.2%) | with_public_65_74, public_65, money_level | yes |
| LEAD | 2026-12-31T19:00 | NCAT@ELON | Over 146.5 (-110) | `pin_value` 395-331 (+3.2%) | pin_move, public_65, pin_holding+good_number, pin_holding, public_75, with_public_75_84, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T19:00 | FGCU@CARK | Under 154.5 (-110) | `pin_value` 395-331 (+3.2%) | money_delta, mined_swing_quiet_game, fade_public_65_74, pin_move, pin_holding+good_number, pin_holding, fade_public_65 | yes |
| LEAD | 2026-12-31T19:00 | PEAY@QUC | Over 164.5 (-115) | `pin_value` 395-331 (+3.2%) | with_public_50_59, pin_move, follow_move, pin_holding+good_number, pin_holding, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T19:00 | UNA@BELL | Over 144.5 (-115) | `pin_value` 395-331 (+3.2%) | follow_move, public_65, with_public_85_100, public_75, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T20:00 | LT@CCAR | Over 136.5 (-110) | `pin_value` 395-331 (+3.2%) | with_public_65_74, pin_move, follow_move, public_65, pin_holding+good_number, pin_holding, money_level | yes |
| LEAD | 2026-12-31T21:00 | CSB@UVU | Over 152.5 (-115) | `pin_value` 395-331 (+3.2%) | with_public_50_59 | yes |
| LEAD | 2026-12-31T21:00 | FIU@NMSU | Over 153.5 (-110) | `pin_value` 395-331 (+3.2%) | with_public_65_74, public_65, money_level | yes |
| LEAD | 2026-12-31T21:00 | UNF@AC | Under 163.5 (-110) | `pin_value` 395-331 (+3.2%) | with_public_50_59, pin_move, pin_holding+good_number, pin_holding | yes |
| LEAD | 2026-12-31T22:00 | UCSD@CSF | Over 164.5 (-115) | `pin_value` 395-331 (+3.2%) | fade_public_60_64, pin_move, pin_holding+good_number, pin_holding | yes |
| LEAD | 2026-12-31T22:00 | SUU@EWU | Over 150.5 (-115) | `pin_value` 395-331 (+3.2%) | mined_quiet_side_full_limit, fade_public_50_59 | yes |
| LEAD | 2027-01-01T01:00 | COR@GONZ | Under 167.5 (-110) | `pin_value` 395-331 (+3.2%) | follow_move, public_65, with_public_85_100, public_75, money_level | yes |
| LEAD | 2027-01-01T02:00 | UCSB@CBU | Over 139.5 (-115) | `pin_value` 395-331 (+3.2%) | public_65, with_public_85_100, public_75, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-31T19:00 | CAMP@UNCW | Campbell Fighting Camels +7.5 (-115) | `fade_public_65` 97-83 (+3.1%) | justin_quiet_money, justin_fade+line, fade_public_75_84, follow_move, rlm_ratio, rlm_quiet, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T19:00 | DREX@WM | Drexel Dragons +9.5 (-102) | `fade_public_65` 97-83 (+3.1%) | fade_public_65_74, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T19:00 | FGCU@CARK | Florida Gulf Coast Eagles +6.5 (-106) | `fade_public_65` 97-83 (+3.1%) | justin_quiet_money, fade_public_65_74, justin_fade+line, follow_move, rlm_ratio, rlm_quiet, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T19:00 | PEAY@QUC | Austin Peay Governors +7.5 (-106) | `fade_public_65` 97-83 (+3.1%) | fade_public_75_84 | yes |
| COOLING | 2026-12-31T19:00 | UNA@BELL | North Alabama Lions +4.5 (-102) | `fade_public_65` 97-83 (+3.1%) | justin_quiet_money, fade_public_65_74, justin_fade+line, follow_move, rlm_quiet, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T20:00 | UL@GASO | Louisiana Ragin' Cajuns +1.5 (-115) | `fade_public_65` 97-83 (+3.1%) | fade_public_65_74, money_level, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T20:00 | LT@CCAR | Louisiana Tech Bulldogs -1.5 (-104) | `fade_public_65` 97-83 (+3.1%) | fade_public_65_74, money_level, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T20:00 | UWG@LIP | West Georgia Wolves +5.5 (-118) | `fade_public_65` 97-83 (+3.1%) | justin_quiet_money, fade_public_75_84, money_level, follow_move, rlm_ratio, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T20:00 | JAC@UTA | Jacksonville Dolphins +3.5 (-110) | `fade_public_65` 97-83 (+3.1%) | justin_quiet_money, fade_public_75_84, money_level, follow_move, rlm_ratio, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T20:30 | MOSU@SHSU | Missouri State Bears +14.5 (-114) | `fade_public_65` 97-83 (+3.1%) | justin_quiet_money, fade_public_65_74, justin_fade+line, follow_move, rlm_quiet, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T21:00 | NE@COFC | Northeastern Huskies +7.5 (-114) | `fade_public_65` 97-83 (+3.1%) | fade_public_65_74 | yes |
| COOLING | 2026-12-31T21:00 | CSB@UVU | Cal State Bakersfield Roadrunners +6.5 (-114) | `fade_public_65` 97-83 (+3.1%) | pin_value, fade_public_65_74, consensus_gap, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T21:00 | UNF@AC | North Florida Ospreys +6.5 (-102) | `fade_public_65` 97-83 (+3.1%) | fade_public_65_74 | yes |
| COOLING | 2026-12-31T22:00 | UCSD@CSF | UC San Diego Tritons +6.5 (-114) | `fade_public_65` 97-83 (+3.1%) | fade_public_75_84 | yes |
| COOLING | 2026-12-31T23:00 | CHAR@FAU | Florida Atlantic Owls +2.5 (-106) | `fade_public_65` 97-83 (+3.1%) | fade_public_65_74, money_delta | yes |
| COOLING | 2027-01-01T00:00 | CONN@BUT | Butler Bulldogs +8.5 (-110) | `fade_public_65` 97-83 (+3.1%) | fade_public_75_84, money_delta | yes |
| COOLING | 2027-01-01T01:00 | UNT@WICH | North Texas Mean Green +9.5 (-105) | `fade_public_65` 97-83 (+3.1%) | fade_public_75_84, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T02:00 | UTU@IDHO | Utah Tech Trailblazers +5.5 (-102) | `fade_public_65` 97-83 (+3.1%) | justin_quiet_money, justin_fade+line, fade_public_75_84, follow_move, rlm_ratio, rlm_quiet, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T02:00 | UCSB@CBU | California Baptist Lancers +9.5 (-120) | `fade_public_65` 97-83 (+3.1%) | fade_public_75_84, money_delta | yes |
| COOLING | 2026-12-31T20:00 | LT@CCAR | Under 136.5 (-110) | `money_delta` 274-247 (+0.8%) | fade_public_65_74, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2026-12-31T21:00 | PRST@MTST | Under 149.5 (-105) | `money_delta` 274-247 (+0.8%) | fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2026-12-31T22:00 | MARQ@CREI | Under 147.5 (-105) | `money_delta` 274-247 (+0.8%) | fade_public_65_74, fade_public_65 | yes |
| COOLING | 2026-12-31T22:00 | CP@UCRV | Over 161.5 (-110) | `money_delta` 274-247 (+0.8%) | fade_public_75_84, fade_public_65 | yes |
| COOLING | 2026-12-31T23:00 | WKU@KENN | Over 158.5 (-110) | `money_delta` 274-247 (+0.8%) | mined_swing_quiet_game, fade_public_65_74, fade_public_65 | yes |
| COOLING | 2027-01-01T01:00 | COR@GONZ | Over 167.5 (-110) | `money_delta` 274-247 (+0.8%) | fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2027-01-01T01:30 | TNST@USI | Over 149.5 (-115) | `money_delta` 274-247 (+0.8%) | mined_swing_quiet_game, fade_public_50_59 | yes |
| LEAD | 2026-12-31T19:00 | DREX@WM | William & Mary Tribe -9.5 (-120) | `pin_value` 337-291 (+0.3%) | with_public_65_74, money_level, pin_move, follow_move, public_65 | yes |
| LEAD | 2026-12-31T19:00 | UNA@BELL | Bellarmine Knights -4.5 (-120) | `pin_value` 337-291 (+0.3%) | with_public_65_74, money_level, public_65 | yes |
| LEAD | 2026-12-31T21:00 | FIU@NMSU | New Mexico State Aggies -1.5 (-120) | `pin_value` 337-291 (+0.3%) | money_level, consensus_gap, with_public_50_59 | yes |
| LEAD | 2026-12-31T21:00 | UNF@AC | Abilene Christian Wildcats -6.5 (-120) | `pin_value` 337-291 (+0.3%) | with_public_65_74, money_level, pin_move, follow_move, money_moving, sharp_gap, public_65 | yes |
| LEAD | 2026-12-31T22:00 | EKY@UWF | West Florida Argonauts +1.5 (-122) | `pin_value` 337-291 (+0.3%) | consensus_gap | yes |
| LEAD | 2027-01-01T01:00 | COR@GONZ | Gonzaga Bulldogs -32.5 (-110) | `pin_value` 337-291 (+0.3%) | pin_move | yes |
| LEAD | 2026-12-31T21:00 | USA@MRSH | Marshall Thundering Herd -8.5 (-110) | `fade_public_50_59` 24-21 (+2.0%) | money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | NAU@WEB | Weber State Wildcats +4.5 (-110) | `fade_public_50_59` 24-21 (+2.0%) | - | yes |
| LEAD | 2026-12-31T21:00 | PRST@MTST | Portland State Vikings +7.5 (-110) | `fade_public_50_59` 24-21 (+2.0%) | money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | FIU@NMSU | Florida International Golden Panthers +1.5 (-102) | `fade_public_50_59` 24-21 (+2.0%) | justin_quiet_money+pin, justin_quiet_money, pin_move, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T18:00 | TROY@APP | Appalachian State Mountaineers ML -375 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level | yes |
| COOLING | 2026-12-31T18:00 | MONM@STON | Stony Brook Seawolves ML -335 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T18:00 | USM@GAST | Georgia State Panthers ML -275 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| COOLING | 2026-12-31T19:00 | ULM@ODU | Old Dominion Monarchs ML -1250 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level | yes |
| COOLING | 2026-12-31T19:00 | CAMP@UNCW | UNC Wilmington Seahawks ML -300 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T19:00 | NCAT@ELON | Elon Phoenix ML -245 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level | yes |
| COOLING | 2026-12-31T19:00 | ARST@JMU | James Madison Dukes ML -150 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T19:00 | UNA@BELL | Bellarmine Knights ML -210 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T20:00 | UL@GASO | Georgia Southern Eagles ML -115 | `public_75` 68-15 (+0.5%) | with_public_75_84, public_65, money_level, consensus_gap | yes |
| COOLING | 2026-12-31T20:00 | UWG@LIP | Lipscomb Bisons ML -215 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| COOLING | 2026-12-31T20:00 | JAC@UTA | Texas-Arlington Mavericks ML -162 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| COOLING | 2026-12-31T20:30 | MOSU@SHSU | Sam Houston Bearkats ML -1450 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level | yes |
| COOLING | 2026-12-31T21:00 | NE@COFC | Charleston Cougars ML -300 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T21:00 | USA@MRSH | Marshall Thundering Herd ML -385 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| COOLING | 2026-12-31T21:00 | FIU@NMSU | New Mexico State Aggies ML -132 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T21:00 | UNF@AC | Abilene Christian Wildcats ML -295 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, follow_move | yes |
| COOLING | 2026-12-31T21:30 | SEMO@EIU | Southeast Missouri State Redhawks ML -192 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T22:00 | SUU@EWU | Eastern Washington Eagles ML -225 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T22:00 | CP@UCRV | UC Riverside Highlanders ML -111 | `public_75` 68-15 (+0.5%) | with_public_75_84, public_65, money_level, consensus_gap | yes |
| COOLING | 2026-12-31T22:00 | MTU@JVST | Jacksonville State Gamecocks ML -132 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, follow_move, consensus_gap, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T22:00 | EKY@UWF | West Florida Argonauts ML -108 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| COOLING | 2026-12-31T23:00 | UCI@LBSU | UC Irvine Anteaters ML -500 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T23:00 | CHAR@FAU | Charlotte 49ers ML -146 | `public_75` 68-15 (+0.5%) | with_public_75_84, public_65, money_level, follow_move, consensus_gap | yes |
| COOLING | 2027-01-01T00:00 | CONN@BUT | Connecticut Huskies ML -375 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| COOLING | 2027-01-01T01:00 | UNT@WICH | Wichita State Shockers ML -520 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T02:00 | UTU@IDHO | Idaho Vandals ML -245 | `public_75` 68-15 (+0.5%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-31T19:00 | DREX@WM | Under 153.5 (-110) | `fade_public_60_64` 6-3 (+27.8%) | sharp_gap, money_moving | yes |
| TRIAL | 2026-12-31T19:00 | ARST@JMU | Under 163.5 (-110) | `fade_public_60_64` 6-3 (+27.8%) | - | yes |
| TRIAL | 2026-12-31T20:00 | LT@CCAR | Coastal Carolina Chanticleers ML -106 | `with_public_50_59` 2-0 (+89.8%) | money_level | yes |
| TRIAL | 2026-12-31T21:00 | CSN@SAC | Cal State Northridge Matadors ML -122 | `with_public_50_59` 2-0 (+89.8%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T23:00 | WKU@KENN | Kennesaw State Owls ML +110 | `with_public_50_59` 2-0 (+89.8%) | follow_move | yes |
| TRIAL | 2026-12-31T19:00 | CAMP@UNCW | Over 152.5 (-115) | `with_public_65_74` 10-7 (+10.9%) | public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T19:00 | FGCU@CARK | Over 154.5 (-110) | `with_public_65_74` 10-7 (+10.9%) | follow_move, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T20:00 | JAC@UTA | Over 151.5 (-110) | `with_public_65_74` 10-7 (+10.9%) | public_65, money_level | yes |
| TRIAL | 2026-12-31T21:00 | NAU@WEB | Over 152.5 (-115) | `with_public_65_74` 10-7 (+10.9%) | public_65, money_level | yes |
| TRIAL | 2026-12-31T22:00 | MARQ@CREI | Over 147.5 (-115) | `with_public_65_74` 10-7 (+10.9%) | follow_move, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T23:00 | WKU@KENN | Under 158.5 (-110) | `with_public_65_74` 10-7 (+10.9%) | pin_move, follow_move, public_65, pin_holding+good_number, pin_holding, money_level | yes |
| TRIAL | 2026-12-31T19:00 | CAMP@UNCW | UNC Wilmington Seahawks -7.5 (-105) | `with_public_75_84` 5-3 (+16.0%) | public_75, money_level, public_65 | yes |
| TRIAL | 2026-12-31T19:00 | NCAT@ELON | Elon Phoenix -5.5 (-120) | `with_public_75_84` 5-3 (+16.0%) | public_75, money_level, public_65 | yes |
| TRIAL | 2026-12-31T20:00 | UWG@LIP | Lipscomb Bisons -5.5 (-104) | `with_public_75_84` 5-3 (+16.0%) | public_75, public_65 | yes |
| TRIAL | 2026-12-31T20:00 | JAC@UTA | Texas-Arlington Mavericks -3.5 (-110) | `with_public_75_84` 5-3 (+16.0%) | public_75, public_65 | yes |
| TRIAL | 2026-12-31T22:00 | SUU@EWU | Eastern Washington Eagles -5.5 (-110) | `with_public_75_84` 5-3 (+16.0%) | public_75, money_level, public_65 | yes |
| TRIAL | 2027-01-01T00:00 | CONN@BUT | Connecticut Huskies -8.5 (-110) | `with_public_75_84` 5-3 (+16.0%) | public_75, money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2027-01-01T01:00 | UNT@WICH | Wichita State Shockers -9.5 (-115) | `with_public_75_84` 5-3 (+16.0%) | public_75, money_level, public_65 | yes |
| TRIAL | 2026-12-31T21:30 | SEMO@EIU | Southeast Missouri State Redhawks -4.5 (-112) | `fade_public_60_64` 7-6 (+4.1%) | - | yes |
| TRIAL | 2026-12-31T21:00 | USA@MRSH | Under 146.5 (-110) | `justin_fade+line` 15-14 (+0.1%) | follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2026-12-31T23:00 | UCI@LBSU | Under 143.5 (-105) | `justin_fade+line` 15-14 (+0.1%) | follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2027-01-01T02:00 | UCSB@CBU | Under 139.5 (-105) | `justin_fade+line` 15-14 (+0.1%) | follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2026-12-31T19:00 | PEAY@QUC | Under 164.5 (-105) | `fade_public_50_59` 10-9 (+0.4%) | - | yes |
| TRIAL | 2026-12-31T21:00 | NE@COFC | Over 162.5 (-115) | `fade_public_50_59` 10-9 (+0.4%) | - | yes |
| TRIAL | 2026-12-31T23:00 | CHAR@FAU | Under 151.5 (-114) | `fade_public_50_59` 10-9 (+0.4%) | - | yes |
| TRIAL | 2026-12-31T20:00 | UWG@LIP | Over 164.5 (-105) | `with_public_50_59` 9-10 (-9.9%) | - | yes |
| TRIAL | 2026-12-31T21:00 | NE@COFC | Under 162.5 (-105) | `with_public_50_59` 9-10 (-9.9%) | sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T21:00 | CSN@SAC | Under 167.5 (-110) | `with_public_50_59` 9-10 (-9.9%) | money_level | yes |
| TRIAL | 2026-12-31T22:00 | SUU@EWU | Under 150.5 (-105) | `with_public_50_59` 9-10 (-9.9%) | follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T23:00 | CHAR@FAU | Over 151.5 (-106) | `with_public_50_59` 9-10 (-9.9%) | follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2027-01-01T01:30 | TNST@USI | Under 149.5 (-105) | `with_public_50_59` 9-10 (-9.9%) | pin_move, follow_move, pin_holding+good_number, pin_holding, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T21:00 | CSN@SAC | Cal State Northridge Matadors -1.5 (-110) | `with_public_60_64` 6-7 (-14.1%) | - | yes |
| TRIAL | 2026-12-31T21:30 | SEMO@EIU | Eastern Illinois Panthers +4.5 (-108) | `with_public_60_64` 6-7 (-14.1%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T19:00 | UNA@BELL | North Alabama Lions ML +172 | `auto_consensus_gap+fade60+pin_hold` 1-3 (-43.8%) | follow_move, rlm_quiet, consensus_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T20:00 | LT@CCAR | Louisiana Tech Bulldogs ML -113 | `fade_public_50_59` 0-2 (-100.0%) | justin_quiet_money, money_delta, follow_move, consensus_gap, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T21:00 | CSN@SAC | Sacramento State Hornets ML +102 | `fade_public_50_59` 0-2 (-100.0%) | follow_move, rlm_quiet, consensus_gap | yes |
| TRIAL | 2026-12-31T19:00 | CAMP@UNCW | Under 152.5 (-105) | `fade_public_65_74` 7-10 (-21.3%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T23:00 | UNCO@MONT | Under 143.5 (-105) | `fade_public_65_74` 7-10 (-21.3%) | pin_move, sharp_gap, fade_public_65, money_moving | yes |
| TRIAL | 2026-12-31T20:00 | UL@GASO | Louisiana Ragin' Cajuns ML -104 | `fade_public_75_84` 2-5 (-39.3%) | justin_quiet_money, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-31T22:00 | MARQ@CREI | Marquette Golden Eagles ML +114 | `fade_public_75_84` 2-5 (-39.3%) | money_delta, fade_public_65 | yes |
| TRIAL | 2026-12-31T22:00 | CP@UCRV | Cal Poly Mustangs ML -108 | `fade_public_75_84` 2-5 (-39.3%) | justin_quiet_money, money_delta, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65 | yes |
| TRIAL | 2026-12-31T23:00 | CHAR@FAU | Florida Atlantic Owls ML +122 | `fade_public_75_84` 2-5 (-39.3%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T19:00 | ARST@JMU | Over 163.5 (-110) | `with_public_60_64` 3-6 (-35.4%) | pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T22:00 | UCSD@CSF | Under 164.5 (-105) | `with_public_60_64` 3-6 (-35.4%) | follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T18:00 | TROY@APP | Appalachian State Mountaineers -8.5 (-110) | `with_public_65_74` 10-14 (-22.2%) | money_level, public_65 | yes |
| TRIAL | 2026-12-31T18:00 | MONM@STON | Stony Brook Seawolves -7.5 (-115) | `with_public_65_74` 10-14 (-22.2%) | money_level, public_65 | yes |
| TRIAL | 2026-12-31T18:00 | USM@GAST | Georgia State Panthers -6.5 (-110) | `with_public_65_74` 10-14 (-22.2%) | money_level, consensus_gap, public_65 | yes |
| TRIAL | 2026-12-31T20:00 | UL@GASO | Georgia Southern Eagles -1.5 (-105) | `with_public_65_74` 10-14 (-22.2%) | public_65 | yes |
| TRIAL | 2026-12-31T20:00 | LT@CCAR | Coastal Carolina Chanticleers +1.5 (-118) | `with_public_65_74` 10-14 (-22.2%) | public_65 | yes |
| TRIAL | 2026-12-31T20:30 | MOSU@SHSU | Sam Houston Bearkats -14.5 (-106) | `with_public_65_74` 10-14 (-22.2%) | money_level, public_65 | yes |
| TRIAL | 2026-12-31T21:00 | NE@COFC | Charleston Cougars -7.5 (-106) | `with_public_65_74` 10-14 (-22.2%) | money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T23:00 | CHAR@FAU | Charlotte 49ers -2.5 (-114) | `with_public_65_74` 10-14 (-22.2%) | money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T19:00 | ULM@ODU | Louisiana-Monroe Warhawks ML +760 | `justin_quiet_money` 6-17 (-36.9%) | money_delta, follow_move, rlm_quiet, consensus_gap, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T19:00 | FGCU@CARK | Florida Gulf Coast Eagles ML +225 | `justin_quiet_money` 6-17 (-36.9%) | money_delta, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T20:00 | JAC@UTA | Jacksonville Dolphins ML +136 | `justin_quiet_money` 6-17 (-36.9%) | money_delta, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T20:30 | MOSU@SHSU | Missouri State Bears ML +860 | `justin_quiet_money` 6-17 (-36.9%) | money_delta, follow_move, rlm_ratio, money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T23:00 | UNCO@MONT | Northern Colorado Bears ML +176 | `justin_quiet_money` 6-17 (-36.9%) | money_delta, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2027-01-01T00:00 | CONN@BUT | Butler Bulldogs ML +290 | `justin_quiet_money` 6-17 (-36.9%) | follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | USA@MRSH | Over 146.5 (-110) | `pin_move` 433-400 (-0.8%) | public_65, pin_holding+good_number, pin_holding, with_public_85_100, public_75, money_level | yes |
| BENCH | 2026-12-31T19:00 | ULM@ODU | Old Dominion Monarchs -13.5 (-120) | `money_level` 665-614 (-1.2%) | money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T19:00 | ARST@JMU | James Madison Dukes -2.5 (-120) | `money_level` 665-614 (-1.2%) | money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T21:00 | USA@MRSH | South Alabama Jaguars +8.5 (-110) | `money_level` 665-614 (-1.2%) | follow_move, with_public_50_59 | yes |
| BENCH | 2026-12-31T22:00 | MARQ@CREI | Marquette Golden Eagles +2.5 (-114) | `money_level` 665-614 (-1.2%) | with_public_50_59 | yes |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Under 154.5 (-110) | `follow_move` 625-584 (-1.2%) | sharp_gap, money_moving, money_level | yes |
| BENCH | 2026-12-31T19:00 | ULM@ODU | Louisiana-Monroe Warhawks +13.5 (-102) | `follow_move` 505-486 (-2.2%) | - | yes |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Jacksonville State Gamecocks -1.5 (-120) | `follow_move` 505-486 (-2.2%) | consensus_gap |  |
| BENCH | 2026-12-31T22:00 | EKY@UWF | Eastern Kentucky Colonels -1.5 (-100) | `follow_move` 505-486 (-2.2%) | - | yes |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | UC Irvine Anteaters -10.5 (-102) | `follow_move` 505-486 (-2.2%) | - | yes |
| BENCH | 2027-01-01T01:00 | COR@GONZ | Cornell Big Red +32.5 (-110) | `follow_move` 505-486 (-2.2%) | - | yes |
| BENCH | 2026-12-31T19:00 | ULM@ODU | Over 137.5 (-105) | `public_65` 42-39 (-1.6%) | with_public_85_100, public_75, money_level | yes |
| BENCH | 2026-12-31T20:00 | UL@GASO | Over 138.5 (-110) | `public_65` 42-39 (-1.6%) | with_public_85_100, public_75, money_level | yes |
| BENCH | 2026-12-31T20:30 | MOSU@SHSU | Over 143.5 (-110) | `public_65` 42-39 (-1.6%) | public_75, with_public_75_84, money_level | yes |
| BENCH | 2026-12-31T21:30 | SEMO@EIU | Over 139.5 (-110) | `public_65` 42-39 (-1.6%) | with_public_85_100, public_75 | yes |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Over 139.5 (-115) | `public_65` 42-39 (-1.6%) | with_public_85_100, public_75, sharp_gap, money_moving, money_level | yes |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | Over 143.5 (-115) | `public_65` 42-39 (-1.6%) | with_public_85_100, public_75, sharp_gap, money_moving, money_level | yes |
| BENCH | 2027-01-01T00:00 | CONN@BUT | Over 143.5 (-110) | `public_65` 42-39 (-1.6%) | with_public_85_100, public_75, money_level | yes |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | Long Beach State 49ers +10.5 (-120) | `consensus_gap` 118-107 (-2.4%) | - | yes |
| BENCH | 2026-12-31T19:00 | NCAT@ELON | Under 146.5 (-110) | `fade_public_75_84` 15-15 (-3.5%) | fade_public_65 | yes |
| BENCH | 2026-12-31T19:00 | UNA@BELL | Under 144.5 (-105) | `fade_public_85_100` 17-17 (-4.5%) | fade_public_65 | yes |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Under 139.5 (-105) | `fade_public_85_100` 17-17 (-4.5%) | fade_public_65 | yes |
| BENCH | 2026-12-31T19:00 | DREX@WM | Drexel Dragons ML +385 | `money_delta` 135-303 (-8.0%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | NAU@WEB | Weber State Wildcats ML +160 | `money_delta` 135-303 (-8.0%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T19:00 | CAMP@UNCW | Campbell Fighting Camels ML +240 | `follow_move` 592-595 (-8.3%) | rlm_quiet, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | NE@COFC | Northeastern Huskies ML +245 | `follow_move` 592-595 (-8.3%) | rlm_quiet, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:30 | SEMO@EIU | Eastern Illinois Panthers ML +160 | `follow_move` 592-595 (-8.3%) | rlm_quiet, consensus_gap, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Utah Tech Trailblazers ML +202 | `follow_move` 592-595 (-8.3%) | rlm_quiet, justin_fade+line, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | UNF@AC | North Florida Ospreys ML +240 | `consensus_gap` 345-285 (-12.8%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | Long Beach State 49ers ML +385 | `consensus_gap` 345-285 (-12.8%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T19:00 | PEAY@QUC | Austin Peay Governors ML +265 | `fade_public_65` 92-339 (-30.5%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | CSB@UVU | Cal State Bakersfield Roadrunners ML +205 | `fade_public_65` 92-339 (-30.5%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | PRST@MTST | Portland State Vikings ML +255 | `fade_public_65` 92-339 (-30.5%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T22:00 | UCSD@CSF | UC San Diego Tritons ML +210 | `fade_public_65` 92-339 (-30.5%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Middle Tennessee Blue Raiders ML +110 | `fade_public_65` 92-339 (-30.5%) | fade_public_85_100 | yes |
| BENCH | 2027-01-01T01:30 | TNST@USI | Southern Indiana Screaming Eagles ML +310 | `fade_public_65` 92-339 (-30.5%) | fade_public_85_100 | yes |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | California Baptist Lancers ML +330 | `fade_public_65` 92-339 (-30.5%) | fade_public_85_100 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
