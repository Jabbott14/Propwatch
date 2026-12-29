# CBB methods, ranked

Generated 2026-12-29 18:21 UTC by `methods.py` from 2025 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (11)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 52-88 (+22.8%) | -5.2u COOLING | 81-143 (-2.0%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 81-58 (+11.9%) | -0.9u COOLING | 158-159 (-4.3%) | 1-1 (-2.4%) | 1-1 (-2.4%) | 2026-12-03 |
| 3 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 131-103 (+7.5%) | -0.9u COOLING | 77-66 (+3.2%) | 1-1 (-2.4%) | 1-1 (-2.4%) | 2026-11-21 |
| 4 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 51-38 (+9.2%) | -2.9u COOLING | 25-24 (-2.5%) | 0-0 | 0-0 | 2026-11-21 |
| 5 | moneyline | `pin_move` | Pinnacle moved this way | 242-260 (+5.5%) | -1.4u COOLING | 104-106 (+1.8%) | 2-1 (-23.0%) | 1-1 (-47.5%) | 2026-11-21 |
| 6 | total | `consensus_gap` | FanDuel better than the other books | 164-130 (+5.5%) | +0.7u | 107-102 (-3.3%) | 3-1 (+42.4%) | 0-1 (-100.0%) | 2026-11-21 |
| 7 | total | `pin_value` | FanDuel's number better than Pinnacle's | 369-307 (+3.5%) | +2.7u | 181-161 (+0.5%) | 4-2 (+26.6%) | 2-1 (+26.0%) | 2026-11-21 |
| 8 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 27-64 (+4.7%) | -4.0u COOLING | 18-55 (+13.5%) | 0-0 | 0-0 | 2026-11-21 |
| 9 | spread | `fade_public_65` | 65%+ of tickets on the other side | 73-63 (+3.0%) | +5.0u | 284-254 (+1.0%) | 2-1 (+29.6%) | 2-1 (+28.4%) | 2026-12-13 |
| 10 | total | `money_delta` | big money swing this way | 247-222 (+1.0%) | -6.7u COOLING | 147-135 (-0.2%) | 3-3 (-3.1%) | 1-3 (-51.2%) | 2026-11-21 |
| 11 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 198-179 (+0.8%) | -6.5u COOLING | 122-104 (+3.4%) | 2-3 (-23.6%) | 1-3 (-52.3%) | 2026-11-21 |

## TRIAL (63)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 12 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 4-0 (+89.4%) | +3.6u | 456-476 (-6.4%) | 3-1 (+41.3%) | 3-0 (+88.4%) | 2026-12-27 |
| 13 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 3-0 (+91.5%) | +2.7u | 123-100 (+5.6%) | 1-0 (+90.9%) | 1-0 (+90.9%) | 2026-12-27 |
| 14 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 3-0 (+91.5%) | +2.7u | 193-178 (-0.5%) | 2-0 (+87.1%) | 1-0 (+90.9%) | 2026-12-27 |
| 15 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 3-0 (+88.9%) | +2.7u | 365-372 (-5.7%) | 3-1 (+41.3%) | 3-0 (+88.4%) | 2026-12-27 |
| 16 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 2-0 (+93.5%) | +1.9u | 128-113 (+2.3%) | 0-0 | 0-0 | 2026-12-27 |
| 17 | total | `with_public_85_100` | 85-100% of tickets on this side | 2-0 (+88.9%) | +1.8u | 375-365 (-4.0%) | 5-1 (+59.0%) | 3-0 (+88.3%) | 2026-12-27 |
| 18 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 5-3 (+20.9%) | +1.7u | 209-207 (-3.6%) | 5-2 (+38.2%) | 5-2 (+38.2%) | 2026-12-27 |
| 19 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+96.2%) | +1.0u | 148-170 (-10.9%) | 1-1 (-1.0%) | 0-0 | 2026-12-27 |
| 20 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-0 (+95.2%) | +0.9u | 142-146 (-5.3%) | 1-1 (-2.4%) | 1-1 (-2.4%) | 2026-12-27 |
| 21 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 35-14 (+36.7%) | 1-0 (+94.3%) | 1-0 (+94.3%) | 2026-12-27 |
| 22 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-0 (+90.9%) | +0.9u | 71-55 (+8.5%) | 0-0 | 0-0 | 2026-12-27 |
| 23 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 181-175 (-2.5%) | 2-1 (+27.3%) | 1-0 (+90.9%) | 2026-12-27 |
| 24 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 7-0 (+10.0%) | +0.7u | 1104-316 (-3.9%) | 7-0 (+9.6%) | 7-0 (+8.7%) | 2026-12-27 |
| 25 | moneyline | `public_75` | 75%+ of tickets on this side | 7-0 (+10.0%) | +0.7u | 1203-396 (-4.0%) | 7-0 (+9.6%) | 7-0 (+8.7%) | 2026-12-27 |
| 26 | moneyline | `public_65` | 65%+ of tickets on this side | 7-0 (+10.0%) | +0.7u | 1238-434 (-4.4%) | 7-0 (+9.6%) | 7-0 (+8.7%) | 2026-12-27 |
| 27 | spread | `with_public_50_59` | 50-59% of tickets on this side | 4-3 (+7.4%) | +0.5u | 395-390 (-4.2%) | 4-5 (-14.8%) | 4-4 (-5.1%) | 2026-12-27 |
| 28 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 3-3 (-2.4%) | -0.1u | 386-360 (-0.9%) | 3-3 (-3.8%) | 3-3 (-3.1%) | 2026-12-27 |
| 29 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 2-2 (-2.4%) | -0.1u | 292-307 (-6.3%) | 4-4 (-4.0%) | 3-3 (-3.1%) | 2026-12-27 |
| 30 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-1 (-2.4%) | -0.1u | 218-193 (+1.7%) | 1-1 (-2.4%) | 1-1 (-2.4%) | 2026-12-27 |
| 31 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 3-3 (-3.8%) | -0.2u | 392-339 (+2.2%) | 3-3 (-3.8%) | 3-3 (-3.1%) | 2026-12-27 |
| 32 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 3-3 (-3.8%) | -0.2u | 501-457 (-0.1%) | 3-3 (-3.8%) | 3-3 (-3.1%) | 2026-12-27 |
| 33 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 1-1 (-3.7%) | -0.1u | 224-226 (-4.8%) | 2-1 (+29.6%) | 1-1 (-4.5%) | 2026-12-27 |
| 34 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-0 | +0.0u | 26-81 (+33.0%) | 0-0 | 0-0 | 2026-12-27 |
| 35 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 44-94 (+30.4%) | 0-0 | 0-0 | 2026-12-27 |
| 36 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-0 | +0.0u | 44-109 (+28.0%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 37 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 0-0 | +0.0u | 98-54 (+22.8%) | 0-0 | 0-0 | 2026-12-28 |
| 38 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 0-0 | +0.0u | 72-39 (+24.1%) | 0-0 | 0-0 | 2026-12-28 |
| 39 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 0-0 | +0.0u | 84-50 (+18.6%) | 0-0 | 0-0 | 2026-12-28 |
| 40 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 173-137 (+6.6%) | 1-0 (+90.9%) | 0-0 | 2026-12-27 |
| 41 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 96-76 (+7.1%) | 0-0 | 0-0 | 2026-12-27 |
| 42 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 20-13 (+11.8%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 138-133 (+4.1%) | 1-0 (+26.0%) | 0-0 | 2026-12-27 |
| 44 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 36-30 (+5.3%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 38-35 (+5.0%) | 0-0 | 0-0 | 2026-12-27 |
| 46 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 92-79 (+2.9%) | 1-0 (+95.2%) | 0-0 | 2026-12-27 |
| 47 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 80-99 (+0.3%) | 0-0 | 0-0 | 2026-12-27 |
| 48 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 33-32 (+0.0%) | 0-0 | 0-0 | 2026-12-27 |
| 52 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 99-80 (-4.6%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | spread | `with_public_65_74` | 65-74% of tickets on this side | 1-1 (-4.5%) | -0.1u | 226-224 (-4.6%) | 1-2 (-36.4%) | 1-1 (-4.5%) | 2026-12-27 |
| 54 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 32-33 (-8.7%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 66-73 (-8.9%) | 0-0 | 0-0 | 2026-12-27 |
| 56 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 35-38 (-12.4%) | 0-0 | 0-0 | 2026-12-27 |
| 57 | total | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 79-92 (-12.0%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 58 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 13-20 (-21.0%) | 0-0 | 0-0 | 2026-12-27 |
| 59 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 76-96 (-16.4%) | 0-0 | 0-0 | 2026-12-27 |
| 60 | total | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 137-173 (-15.7%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 61 | total | `public_75` | 75%+ of tickets on this side | 5-5 (-5.3%) | -0.5u | 582-574 (-4.5%) | 6-4 (+14.5%) | 5-5 (-5.6%) | 2026-12-27 |
| 62 | total | `public_65` | 65%+ of tickets on this side | 5-6 (-13.9%) | -1.5u | 757-755 (-4.9%) | 6-5 (+3.7%) | 5-6 (-14.2%) | 2026-12-27 |
| 63 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 3-4 (-18.2%) | -1.3u | 390-395 (-5.0%) | 5-4 (+5.6%) | 4-4 (-3.9%) | 2026-12-27 |
| 64 | spread | `public_65` | 65%+ of tickets on this side | 1-2 (-36.4%) | -1.1u | 316-355 (-10.6%) | 1-2 (-36.4%) | 1-2 (-36.4%) | 2026-12-27 |
| 65 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 170-148 (+1.6%) | 1-1 (-8.4%) | 0-0 | 2026-12-27 |
| 66 | total | `with_public_65_74` | 65-74% of tickets on this side | 0-1 (-100.0%) | -1.0u | 175-181 (-6.3%) | 1-2 (-37.7%) | 0-1 (-100.0%) | 2026-12-27 |
| 67 | spread | `public_75` | 75%+ of tickets on this side | 0-1 (-100.0%) | -1.0u | 90-131 (-22.8%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 68 | spread | `with_public_85_100` | 85-100% of tickets on this side | 0-1 (-100.0%) | -1.0u | 14-35 (-45.3%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 69 | total | `with_public_75_84` | 75-84% of tickets on this side | 3-5 (-28.8%) | -2.3u | 207-209 (-5.5%) | 2-5 (-45.9%) | 2-5 (-45.9%) | 2026-12-27 |
| 70 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-2 (-100.0%) | -2.0u | 82-140 (+15.9%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 71 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-2 (-100.0%) | -2.0u | 365-375 (-5.2%) | 1-5 (-68.2%) | 0-3 (-100.0%) | 2026-12-27 |
| 72 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-2 (-100.0%) | -2.0u | 149-344 (-8.4%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 73 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 1-3 (-73.8%) | -3.0u | 266-297 (+2.8%) | 2-1 (-23.0%) | 1-1 (-47.5%) | 2026-12-27 |
| 74 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-3 (-100.0%) | -3.0u | 99-157 (+21.0%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 75 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-3 (-100.0%) | -3.0u | 70-128 (+13.5%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 76 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-4 (-100.0%) | -4.0u | 193-473 (-8.8%) | 0-3 (-100.0%) | 0-3 (-100.0%) | 2026-12-27 |
| 77 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-7 (-100.0%) | -7.0u | 316-1104 (-19.3%) | 0-7 (-100.0%) | 0-7 (-100.0%) | 2026-12-27 |

## BENCH (28)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 78 | total | `pin_move` | Pinnacle moved this way | 404-369 (-0.2%) | +6.6u | 202-195 (-2.7%) | 3-3 (-3.8%) | 3-3 (-3.1%) | 2026-11-21 |
| 79 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 314-277 (-0.7%) | +4.3u | 163-150 (-2.5%) | 5-2 (+34.2%) | 4-1 (+51.2%) | 2026-11-21 |
| 80 | spread | `money_level` | majority of the money | 614-568 (-1.2%) | +2.9u | 320-335 (-7.1%) | 6-5 (+4.1%) | 7-4 (+21.1%) | 2026-11-21 |
| 81 | spread | `follow_move` | FanDuel moved this way | 471-451 (-2.0%) | +1.1u | 250-266 (-7.5%) | 9-1 (+70.6%) | 6-1 (+63.8%) | 2026-11-21 |
| 82 | total | `follow_move` | FanDuel moved this way | 577-550 (-2.1%) | +1.0u | 301-305 (-5.0%) | 6-5 (+4.2%) | 4-6 (-23.2%) | 2026-11-21 |
| 83 | spread | `pin_move` | Pinnacle moved this way | 380-363 (-2.2%) | +2.9u | 195-216 (-9.3%) | 3-1 (+41.3%) | 3-1 (+41.3%) | 2026-11-21 |
| 84 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 243-237 (-2.6%) | +1.1u | 88-108 (-14.0%) | 4-4 (-4.0%) | 3-3 (-3.1%) | 2026-11-21 |
| 85 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 121-120 (-3.1%) | +3.1u | 47-47 (-3.7%) | 2-0 (+93.5%) | 2-0 (+93.5%) | 2026-11-21 |
| 86 | spread | `consensus_gap` | FanDuel better than the other books | 110-102 (-3.4%) | -3.4u | 86-75 (-1.0%) | 1-1 (-8.4%) | 0-0 | 2026-11-21 |
| 87 | spread | `old_strong` | 3 of the 5 original signals | 49-48 (-3.2%) | +1.0u | 77-78 (-4.3%) | 0-0 | 0-0 | 2026-12-03 |
| 88 | spread | `money_moving` | money shifting this way | 580-580 (-4.8%) | +4.9u | 326-321 (-4.2%) | 8-3 (+39.4%) | 8-3 (+38.9%) | 2026-11-21 |
| 89 | total | `fade_public_65` | 65%+ of tickets on the other side | 174-178 (-5.1%) | -2.7u | 587-584 (-3.8%) | 5-6 (-12.8%) | 6-5 (+5.3%) | 2026-12-13 |
| 90 | total | `sharp_gap` | money % above ticket % | 621-630 (-5.1%) | -6.5u | 328-345 (-6.8%) | 3-8 (-48.3%) | 5-6 (-12.1%) | 2026-11-21 |
| 91 | moneyline | `money_level` | majority of the money | 839-356 (-5.1%) | +3.2u | 423-160 (-4.2%) | 7-0 (+9.6%) | 7-0 (+8.7%) | 2026-11-21 |
| 92 | spread | `sharp_gap` | money % above ticket % | 575-585 (-5.7%) | +3.0u | 329-318 (-3.3%) | 6-5 (+4.7%) | 7-4 (+21.1%) | 2026-11-21 |
| 93 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 62-64 (-5.9%) | -4.8u | 42-44 (-6.8%) | 0-0 | 0-0 | 2026-11-21 |
| 94 | spread | `money_delta` | big money swing this way | 186-191 (-5.9%) | -0.9u | 125-128 (-5.6%) | 3-3 (-3.7%) | 3-3 (-3.7%) | 2026-11-21 |
| 95 | total | `money_moving` | money shifting this way | 617-641 (-6.3%) | -8.5u | 323-353 (-8.6%) | 5-6 (-13.6%) | 3-8 (-47.9%) | 2026-11-21 |
| 96 | total | `money_level` | majority of the money | 643-669 (-7.0%) | +1.0u | 358-329 (-0.6%) | 7-4 (+21.1%) | 5-6 (-14.2%) | 2026-11-21 |
| 97 | moneyline | `follow_move` | FanDuel moved this way | 550-559 (-7.9%) | -7.3u | 321-205 (-3.8%) | 3-3 (-46.8%) | 3-3 (-47.2%) | 2026-11-21 |
| 98 | moneyline | `money_delta` | big money swing this way | 125-285 (-8.5%) | -16.1u | 50-169 (-20.4%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 99 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 74-198 (-10.0%) | -2.0u | 39-77 (+17.1%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 100 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 149-378 (-11.4%) | -15.0u | 54-110 (-1.5%) | 0-3 (-100.0%) | 0-3 (-100.0%) | 2026-11-21 |
| 101 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 96-247 (-12.0%) | -11.2u | 39-80 (+1.9%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 102 | moneyline | `money_moving` | money shifting this way | 483-619 (-11.8%) | -7.5u | 214-321 (-8.3%) | 2-5 (-70.9%) | 4-3 (-38.1%) | 2026-11-21 |
| 103 | moneyline | `consensus_gap` | FanDuel better than the other books | 324-267 (-12.1%) | -8.8u | 141-279 (-20.0%) | 3-3 (-46.3%) | 0-1 (-100.0%) | 2026-11-21 |
| 104 | moneyline | `sharp_gap` | money % above ticket % | 479-627 (-12.1%) | -10.0u | 206-331 (-10.0%) | 2-5 (-70.2%) | 2-4 (-66.1%) | 2026-11-21 |
| 105 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 73-275 (-29.1%) | -17.7u | 361-970 (-13.2%) | 0-7 (-100.0%) | 0-7 (-100.0%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 0-0 | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 0-0 | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 0-1 (-100.0%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 3-5 (-28.8%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 2-0 (+88.9%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 4-3 (+7.4%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 0-1 (-100.0%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 1-1 (-4.5%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 0-0 | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 0-1 (-100.0%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 0-0 | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-0 | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 0-0 | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 0-0 | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 7-0 (+10.0%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-29T23:00 | ME@BRWN | Maine Black Bears ML +340 | `old_strong` 52-88 (+22.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | DRKE@INST | Indiana State Sycamores ML +142 | `old_strong` 52-88 (+22.8%) | pin_move, justin_quiet_money+pin, justin_quiet_money, justin_fade+line+pin, justin_fade+line, fade_public_85_100, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | SIE@FAIR | Fairfield Stags ML +125 | `old_strong` 52-88 (+22.8%) | pin_move, justin_fade+line+pin, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-30T01:00 | DEN@COLO | Denver Pioneers ML +720 | `old_strong` 52-88 (+22.8%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-30T03:00 | SDSU@UCLA | San Diego State Aztecs ML +350 | `old_strong` 52-88 (+22.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, pin_rlm, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-29T19:00 | STNH@DART | Under 137.5 (-110) | `old_strong` 81-58 (+11.9%) | pin_rlm, money_delta, rlm_ratio, justin_fade+line+pin, justin_quiet_money, justin_fade+line, justin_quiet_money+pin, fade_public_85_100, pin_move, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-29T19:00 | HCU@OKST | Under 155.5 (-105) | `old_strong` 81-58 (+11.9%) | justin_fade+line+pin, justin_fade+line, pin_holding, fade_public_60_64, pin_move, follow_move, rlm_quiet | yes |
| COOLING | 2026-12-29T23:00 | SYR@FSU | Under 153.5 (-105) | `old_strong` 81-58 (+11.9%) | pin_rlm, pin_value, money_delta, rlm_ratio, justin_fade+line+pin, justin_quiet_money, justin_fade+line, justin_quiet_money+pin, pin_holding+good_number, pin_holding, fade_public_85_100, pin_move, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:00 | QUIN@RID | Under 140.5 (-110) | `old_strong` 81-58 (+11.9%) | pin_rlm, pin_value, money_delta, rlm_ratio, justin_quiet_money, justin_quiet_money+pin, pin_holding+good_number, pin_holding, mined_swing_quiet_game, fade_public_85_100, pin_move, follow_move, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T00:00 | MRST@MSM | Under 126.5 (-110) | `old_strong` 81-58 (+11.9%) | pin_rlm, rlm_ratio, justin_fade+line+pin, justin_quiet_money, justin_fade+line, justin_quiet_money+pin, fade_public_85_100, pin_move, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:00 | SIE@FAIR | Over 167.5 (-110) | `old_strong` 81-58 (+11.9%) | pin_rlm, money_delta, rlm_ratio, fade_public_75_84, justin_fade+line+pin, justin_quiet_money, justin_fade+line, justin_quiet_money+pin, pin_holding+good_number, pin_holding, pin_move, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:00 | NORF@TENN | Under 140.5 (-114) | `old_strong` 81-58 (+11.9%) | pin_rlm, rlm_ratio, justin_quiet_money, justin_quiet_money+pin, pin_holding+good_number, pin_holding, fade_public_85_100, pin_move, follow_move, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T01:00 | PV@TXAM | Over 165.5 (-108) | `old_strong` 81-58 (+11.9%) | fade_public_75_84, justin_fade+line+pin, justin_fade+line, pin_holding, pin_move, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-30T03:00 | SDSU@UCLA | Under 147.5 (-110) | `old_strong` 81-58 (+11.9%) | justin_fade+line+pin, justin_fade+line, fade_public_85_100, pin_move, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-29T23:00 | DSU@RUTG | Rutgers Scarlet Knights -27.5 (-120) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, pin_holding, pin_holding+good_number, fade_public_75_84, pin_value, money_level, pin_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | UNF@UGA | Georgia Bulldogs -25.5 (-108) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, pin_holding, pin_holding+good_number, fade_public_65_74, pin_value, money_level, pin_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | FDU@VILL | Villanova Wildcats -27.5 (-120) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, pin_holding, justin_quiet_money+pin, justin_quiet_money, pin_holding+good_number, fade_public_65_74, pin_value, money_level, follow_move, pin_move, old_strong, money_moving, sharp_gap, rlm_ratio | yes |
| COOLING | 2026-12-30T01:00 | DEN@COLO | Denver Pioneers +13.5 (-110) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, pin_holding, justin_quiet_money+pin, justin_quiet_money, pin_holding+good_number, fade_public_75_84, money_level, follow_move, pin_move, old_strong, money_moving, sharp_gap, rlm_ratio, money_delta | yes |
| COOLING | 2026-12-30T01:30 | MORG@AUB | Auburn Tigers -39.5 (-105) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, pin_holding, pin_holding+good_number, fade_public_75_84, pin_move, money_moving, sharp_gap, money_delta | yes |
| COOLING | 2026-12-29T19:00 | HARV@BRY | Harvard Crimson ML -115 | `pin_move` 242-260 (+5.5%) | pin_holding+good_number, with_public_50_59, pin_holding, consensus_gap | yes |
| COOLING | 2026-12-29T23:00 | SYR@FSU | Syracuse Orange ML -132 | `pin_move` 242-260 (+5.5%) | public_65, with_public_65_74, money_level, follow_move, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | IONA@MRMK | Merrimack Warriors ML -172 | `pin_move` 242-260 (+5.5%) | with_public_85_100, public_75, public_65, pin_holding+good_number, pin_holding, money_level | yes |
| COOLING | 2026-12-30T00:00 | QUIN@RID | Quinnipiac Bobcats ML -285 | `pin_move` 242-260 (+5.5%) | with_public_85_100, public_75, public_65, pin_holding+good_number, pin_holding, money_level, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | MRST@MSM | Marist Red Foxes ML -137 | `pin_move` 242-260 (+5.5%) | public_65, pin_holding+good_number, with_public_65_74, pin_holding, money_level, follow_move, money_moving, consensus_gap, sharp_gap | yes |
| COOLING | 2026-12-30T00:30 | NWST@SFA | Stephen F. Austin Lumberjacks ML -360 | `pin_move` 242-260 (+5.5%) | with_public_85_100, public_75, public_65, pin_holding+good_number, pin_holding, money_level, follow_move, money_moving, consensus_gap, sharp_gap | yes |
| COOLING | 2026-12-30T01:00 | ILST@EVAN | Evansville Purple Aces ML +215 | `pin_move` 242-260 (+5.5%) | pin_holding, fade_public_85_100, money_delta, pin_rlm, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T02:00 | VALP@BRAD | Valparaiso Beacons ML -250 | `pin_move` 242-260 (+5.5%) | with_public_85_100, public_75, public_65, money_level, follow_move | yes |
| COOLING | 2026-12-30T03:00 | AFA@UTAH | Air Force Falcons ML +550 | `pin_move` 242-260 (+5.5%) | pin_value, auto_pin_value+fade60+pin_hold, auto_consensus_gap+fade60+fd_ok, auto_consensus_gap+fade60+pin_hold, pin_holding+good_number, pin_holding, fade_public_85_100, money_delta, pin_rlm, money_moving, consensus_gap, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T03:00 | PEPP@LMU | Pepperdine Waves ML -150 | `pin_move` 242-260 (+5.5%) | public_75, public_65, with_public_75_84, pin_holding, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2026-12-29T19:00 | STNH@DART | Over 137.5 (-110) | `consensus_gap` 164-130 (+5.5%) | pin_value, with_public_85_100, public_75, public_65, money_level | yes |
| LEAD | 2026-12-29T23:00 | SCST@SCAR | Over 140.5 (-114) | `consensus_gap` 164-130 (+5.5%) | pin_value, with_public_85_100, pin_holding+good_number, pin_holding, public_75, public_65, pin_move, follow_move, money_level | yes |
| LEAD | 2026-12-29T23:30 | CLMB@ALBY | Over 147.5 (-110) | `consensus_gap` 164-130 (+5.5%) | public_65, with_public_65_74, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T00:00 | SEA@ILL | Over 167.5 (-115) | `consensus_gap` 164-130 (+5.5%) | money_delta, fade_public_65_74, fade_public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | NCST@MIA | Over 150.5 (-115) | `consensus_gap` 164-130 (+5.5%) | public_65, with_public_65_74, money_level | yes |
| LEAD | 2026-12-30T01:00 | UTSA@MINN | Over 146.5 (-115) | `consensus_gap` 164-130 (+5.5%) | public_75, public_65, with_public_75_84, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | ILST@EVAN | Over 146.5 (-110) | `consensus_gap` 164-130 (+5.5%) | pin_value, with_public_85_100, public_75, public_65, pin_move, money_level | yes |
| LEAD | 2026-12-30T01:00 | PENN@MSU | Over 151.5 (-115) | `consensus_gap` 164-130 (+5.5%) | pin_value, pin_holding+good_number, pin_holding, with_public_60_64, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | PV@TXAM | Under 165.5 (-112) | `consensus_gap` 164-130 (+5.5%) | pin_value, public_75, public_65, with_public_75_84, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | LSUNO@KU | Under 156.5 (-115) | `consensus_gap` 164-130 (+5.5%) | pin_value, pin_holding+good_number, pin_holding, with_public_50_59, pin_move, follow_move, money_level | yes |
| LEAD | 2026-12-30T02:00 | VALP@BRAD | Over 138.5 (-110) | `consensus_gap` 164-130 (+5.5%) | pin_value, with_public_85_100, public_75, public_65, money_level | yes |
| LEAD | 2026-12-30T02:00 | LAM@BSU | Over 169.5 (-115) | `consensus_gap` 164-130 (+5.5%) | pin_value, fade_public_75_84, fade_public_65 | yes |
| LEAD | 2026-12-30T03:00 | PEPP@LMU | Over 146.5 (-110) | `consensus_gap` 164-130 (+5.5%) | pin_value, pin_holding+good_number, pin_holding, public_75, public_65, with_public_75_84, pin_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-29T19:00 | HCU@OKST | Over 155.5 (-115) | `pin_value` 369-307 (+3.5%) | with_public_60_64, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-29T22:00 | COOK@CIN | Over 147.5 (-115) | `pin_value` 369-307 (+3.5%) | public_65, with_public_65_74, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-29T23:00 | ME@BRWN | Over 134.5 (-115) | `pin_value` 369-307 (+3.5%) | with_public_85_100, public_75, public_65, money_level | yes |
| LEAD | 2026-12-29T23:00 | DSU@RUTG | Under 150.5 (-110) | `pin_value` 369-307 (+3.5%) | with_public_50_59, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T00:00 | DRKE@INST | Under 140.5 (-110) | `pin_value` 369-307 (+3.5%) | fade_public_85_100, fade_public_65 | yes |
| LEAD | 2026-12-30T00:00 | UNI@BEL | Over 144.5 (-115) | `pin_value` 369-307 (+3.5%) | public_75, public_65, with_public_75_84, money_level | yes |
| LEAD | 2026-12-30T00:00 | IONA@MRMK | Over 127.5 (-110) | `pin_value` 369-307 (+3.5%) | with_public_85_100, public_75, public_65, money_level | yes |
| LEAD | 2026-12-30T00:00 | UNF@UGA | Under 168.5 (-110) | `pin_value` 369-307 (+3.5%) | with_public_50_59 | yes |
| LEAD | 2026-12-30T00:00 | MVSU@BAY | Under 145.5 (-110) | `pin_value` 369-307 (+3.5%) | pin_holding+good_number, pin_holding, fade_public_60_64, pin_move, sharp_gap, money_moving | yes |
| LEAD | 2026-12-30T00:00 | FDU@VILL | Over 145.5 (-115) | `pin_value` 369-307 (+3.5%) | with_public_85_100, pin_holding+good_number, pin_holding, public_75, public_65, pin_move, follow_move, money_level | yes |
| LEAD | 2026-12-30T01:00 | DEN@COLO | Under 145.5 (-105) | `pin_value` 369-307 (+3.5%) | fade_public_75_84, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-30T01:00 | ALCN@VAN | Over 166.5 (-115) | `pin_value` 369-307 (+3.5%) | fade_public_65_74, justin_quiet_money, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-30T01:00 | CHS@NW | Over 134.5 (-110) | `pin_value` 369-307 (+3.5%) | with_public_85_100, pin_holding+good_number, pin_holding, public_75, public_65, pin_move, money_level | yes |
| LEAD | 2026-12-30T01:00 | UNH@ISU | Over 135.5 (-110) | `pin_value` 369-307 (+3.5%) | with_public_85_100, public_75, public_65, follow_move, money_level | yes |
| LEAD | 2026-12-30T01:30 | SDAK@IOWA | Over 134.5 (-110) | `pin_value` 369-307 (+3.5%) | with_public_85_100, public_75, public_65 | yes |
| LEAD | 2026-12-30T02:00 | SIU@ASU | Under 147.5 (-105) | `pin_value` 369-307 (+3.5%) | fade_public_50_59 | yes |
| LEAD | 2026-12-30T02:00 | PAC@USU | Over 153.5 (-110) | `pin_value` 369-307 (+3.5%) | pin_holding+good_number, pin_holding, with_public_50_59, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T03:00 | SDST@NEV | Under 149.5 (-110) | `pin_value` 369-307 (+3.5%) | with_public_50_59 | yes |
| LEAD | 2026-12-30T03:00 | AFA@UTAH | Under 162.5 (-110) | `pin_value` 369-307 (+3.5%) | public_65, with_public_65_74, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T03:00 | SAM@ALA | Under 169.5 (-110) | `pin_value` 369-307 (+3.5%) | public_65, with_public_65_74, follow_move, money_level | yes |
| COOLING | 2026-12-30T01:00 | CHS@NW | Chicago State Cougars ML +1060 | `pin_value` 27-64 (+4.7%) | auto_pin_value+fade60+pin_hold, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2026-12-30T02:00 | SIU@ASU | Southern Illinois Salukis ML +1280 | `pin_value` 27-64 (+4.7%) | auto_consensus_gap+fade60+fd_ok, fade_public_85_100, consensus_gap, fade_public_65 | yes |
| LEAD | 2026-12-29T19:00 | HARV@BRY | Harvard Crimson -1.5 (-106) | `fade_public_65` 73-63 (+3.0%) | fade_public_65_74 | yes |
| LEAD | 2026-12-30T00:00 | MVSU@BAY | Baylor Bears -36.5 (-110) | `fade_public_65` 73-63 (+3.0%) | fade_public_65_74, pin_value, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | ORU@TCU | Oral Roberts Golden Eagles +23.5 (-102) | `fade_public_65` 73-63 (+3.0%) | fade_public_75_84, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | UTSA@MINN | UTSA Roadrunners +21.5 (-102) | `fade_public_65` 73-63 (+3.0%) | justin_quiet_money, fade_public_65_74, follow_move, rlm_quiet, money_moving, sharp_gap, rlm_ratio, money_delta | yes |
| LEAD | 2026-12-30T01:00 | PENN@MSU | Pennsylvania Quakers +24.5 (-110) | `fade_public_65` 73-63 (+3.0%) | fade_public_65_74, money_delta | yes |
| LEAD | 2026-12-30T01:00 | PV@TXAM | Texas A&M Aggies -36.5 (-105) | `fade_public_65` 73-63 (+3.0%) | fade_public_75_84, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | UNH@ISU | Iowa State Cyclones -36.5 (-110) | `fade_public_65` 73-63 (+3.0%) | fade_public_85_100, money_delta | yes |
| LEAD | 2026-12-30T01:00 | LSUNO@KU | Kansas Jayhawks -37.5 (-120) | `fade_public_65` 73-63 (+3.0%) | fade_public_65_74, pin_value, money_moving, sharp_gap, money_delta | yes |
| LEAD | 2026-12-30T02:00 | PAC@USU | Pacific Tigers +21.5 (-102) | `fade_public_65` 73-63 (+3.0%) | pin_holding, pin_holding+good_number, fade_public_65_74, pin_move, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T02:00 | FRES@UCI | Fresno State Bulldogs +10.5 (-102) | `fade_public_65` 73-63 (+3.0%) | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet | yes |
| LEAD | 2026-12-30T03:00 | SDSU@UCLA | San Diego State Aztecs +9.5 (-110) | `fade_public_65` 73-63 (+3.0%) | fade_public_65_74, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T03:00 | SDST@NEV | South Dakota State Jackrabbits +17.5 (-110) | `fade_public_65` 73-63 (+3.0%) | pin_holding, fade_public_75_84, pin_move, money_delta | yes |
| COOLING | 2026-12-29T22:00 | COOK@CIN | Under 147.5 (-105) | `money_delta` 247-222 (+1.0%) | fade_public_65_74, fade_public_65 | yes |
| COOLING | 2026-12-29T23:00 | ME@BRWN | Under 134.5 (-105) | `money_delta` 247-222 (+1.0%) | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | UNI@BEL | Under 144.5 (-105) | `money_delta` 247-222 (+1.0%) | fade_public_75_84, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:00 | IONA@MRMK | Under 127.5 (-110) | `money_delta` 247-222 (+1.0%) | rlm_ratio, justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:00 | FDU@VILL | Under 145.5 (-105) | `money_delta` 247-222 (+1.0%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | NCST@MIA | Under 150.5 (-105) | `money_delta` 247-222 (+1.0%) | rlm_ratio, fade_public_65_74, justin_quiet_money, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | NEOM@KSU | Under 147.5 (-105) | `money_delta` 247-222 (+1.0%) | rlm_ratio, fade_public_75_84, justin_quiet_money, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | UNH@ISU | Under 135.5 (-110) | `money_delta` 247-222 (+1.0%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:30 | SDAK@IOWA | Under 134.5 (-110) | `money_delta` 247-222 (+1.0%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T02:00 | PAC@USU | Under 153.5 (-110) | `money_delta` 247-222 (+1.0%) | fade_public_50_59 | yes |
| COOLING | 2026-12-30T02:00 | FRES@UCI | Under 147.5 (-105) | `money_delta` 247-222 (+1.0%) | rlm_ratio, fade_public_65_74, justin_quiet_money, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T03:00 | SDST@NEV | Over 149.5 (-110) | `money_delta` 247-222 (+1.0%) | justin_quiet_money, fade_public_50_59, follow_move, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T03:00 | SAM@ALA | Over 169.5 (-110) | `money_delta` 247-222 (+1.0%) | fade_public_65_74, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T03:00 | YALE@SF | Under 135.5 (-110) | `money_delta` 247-222 (+1.0%) | mined_swing_quiet_game, fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-29T19:00 | HARV@BRY | Under 131.5 (-110) | `rlm_ratio` 198-179 (+0.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:30 | NWST@SFA | Under 138.5 (-110) | `rlm_ratio` 198-179 (+0.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | UIC@MURR | Under 149.5 (-110) | `rlm_ratio` 198-179 (+0.8%) | fade_public_65_74, justin_quiet_money, follow_move, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | ILST@EVAN | Under 146.5 (-110) | `rlm_ratio` 198-179 (+0.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | CHS@NW | Under 134.5 (-110) | `rlm_ratio` 198-179 (+0.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T02:00 | VALP@BRAD | Under 138.5 (-110) | `rlm_ratio` 198-179 (+0.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-29T19:00 | STNH@DART | Dartmouth Big Green -6.5 (-114) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, with_public_50_59, mined_sharp_steady_low_total, pin_value, money_level, pin_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T23:00 | SYR@FSU | Syracuse Orange -2.5 (-104) | `pin_holding` 4-0 (+89.4%) | with_public_50_59, follow_move, pin_move, money_moving | yes |
| TRIAL | 2026-12-29T23:00 | SCST@SCAR | South Carolina Gamecocks -24.5 (-120) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, fade_public_50_59, pin_value, money_level, pin_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | DRKE@INST | Indiana State Sycamores +4.5 (-120) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_value, follow_move, pin_move, consensus_gap |  |
| TRIAL | 2026-12-30T00:00 | QUIN@RID | Quinnipiac Bobcats -6.5 (-114) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_value, follow_move, pin_move |  |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Marist Red Foxes -2.5 (-108) | `pin_holding` 4-0 (+89.4%) | follow_move, pin_move | yes |
| TRIAL | 2026-12-30T00:00 | SIE@FAIR | Fairfield Stags +3.5 (-120) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_move |  |
| TRIAL | 2026-12-30T00:00 | NORF@TENN | Norfolk State Spartans +30.5 (-115) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, with_public_50_59, pin_value, pin_move | yes |
| TRIAL | 2026-12-30T00:00 | MVSU@BAY | Mississippi Valley State Delta Devils +36.5 (-110) | `pin_holding` 4-0 (+89.4%) | with_public_65_74, public_65, follow_move, pin_move | yes |
| TRIAL | 2026-12-30T00:30 | NWST@SFA | Stephen F. Austin Lumberjacks -8.5 (-110) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, follow_move, pin_move |  |
| TRIAL | 2026-12-30T01:00 | ILST@EVAN | Evansville Purple Aces +6.5 (-110) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_move |  |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Michigan State Spartans -24.5 (-110) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, with_public_65_74, public_65, pin_value, money_level, follow_move, pin_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | ALCN@VAN | Alcorn State Braves +48.5 (-104) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, follow_move, pin_move |  |
| TRIAL | 2026-12-30T01:30 | SDAK@IOWA | South Dakota Coyotes +21.5 (-102) | `pin_holding` 4-0 (+89.4%) | follow_move, pin_move | yes |
| TRIAL | 2026-12-30T02:00 | SIU@ASU | Arizona State Sun Devils -17.5 (-120) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_value, follow_move, pin_move, consensus_gap |  |
| TRIAL | 2026-12-30T02:00 | VALP@BRAD | Valparaiso Beacons -6.5 (-104) | `pin_holding` 4-0 (+89.4%) | follow_move, pin_move | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Boise State Broncos -18.5 (-120) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_value, pin_move, consensus_gap |  |
| TRIAL | 2026-12-30T03:00 | AFA@UTAH | Air Force Falcons +11.5 (-104) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_move | yes |
| TRIAL | 2026-12-30T03:00 | PEPP@LMU | Pepperdine Waves -2.5 (-115) | `pin_holding` 4-0 (+89.4%) | pin_holding+good_number, pin_value, follow_move, pin_move |  |
| TRIAL | 2026-12-29T19:00 | AMCC@HOU | Texas A&M-CC Islanders +33.5 (-104) | `justin_quiet_money` 3-0 (+91.5%) | fade_public_50_59, money_level, follow_move, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2026-12-29T23:00 | LIU@FLA | Florida Gators -41.5 (-110) | `justin_quiet_money` 3-0 (+91.5%) | fade_public_60_64, money_level, follow_move, money_moving, sharp_gap, rlm_ratio | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Texas Rio Grande Valley Vaqueros +22.5 (-102) | `justin_fade+line` 2-0 (+93.5%) | fade_public_60_64, follow_move, rlm_quiet | yes |
| TRIAL | 2026-12-30T03:00 | SAM@ALA | Samford Bulldogs +25.5 (-104) | `justin_fade+line` 2-0 (+93.5%) | fade_public_60_64, follow_move, rlm_quiet | yes |
| TRIAL | 2026-12-29T19:00 | HARV@BRY | Over 131.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-29T19:00 | AMCC@HOU | Over 138.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, follow_move, money_level | yes |
| TRIAL | 2026-12-29T23:00 | SYR@FSU | Over 153.5 (-115) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-29T23:00 | COPP@UMBC | Over 134.5 (-115) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-29T23:30 | RAD@MD | Over 144.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T00:00 | DRKE@INST | Over 140.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T00:00 | QUIN@RID | Over 140.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65 | yes |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Over 126.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T00:00 | NORF@TENN | Over 140.5 (-106) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65 | yes |
| TRIAL | 2026-12-30T00:30 | NWST@SFA | Over 138.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | Over 147.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | public_75, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T03:00 | YALE@SF | Over 135.5 (-110) | `with_public_85_100` 2-0 (+88.9%) | pin_holding+good_number, pin_holding, public_75, public_65, pin_move, follow_move, money_level | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | Under 146.5 (-105) | `fade_public_75_84` 5-3 (+20.9%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Under 144.5 (-110) | `fade_public_75_84` 5-3 (+20.9%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | PEPP@LMU | Under 146.5 (-110) | `fade_public_75_84` 5-3 (+20.9%) | justin_fade+line, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | ETAM@TEX | Texas Longhorns -36.5 (-114) | `fade_public_60_64` 1-0 (+96.2%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T23:00 | LIU@FLA | Under 147.5 (-105) | `fade_public_65_74` 1-0 (+90.9%) | justin_quiet_money, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-29T23:30 | CLMB@ALBY | Under 147.5 (-110) | `fade_public_65_74` 1-0 (+90.9%) | justin_fade+line, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | ETAM@TEX | Under 155.5 (-105) | `fade_public_65_74` 1-0 (+90.9%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T01:30 | MORG@AUB | Under 155.5 (-114) | `fade_public_65_74` 1-0 (+90.9%) | fade_public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T03:00 | AFA@UTAH | Over 162.5 (-110) | `fade_public_65_74` 1-0 (+90.9%) | fade_public_65 | yes |
| TRIAL | 2026-12-29T19:00 | STNH@DART | Dartmouth Big Green ML -275 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-29T19:00 | HCU@OKST | Oklahoma State Cowboys ML -8000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T22:00 | COOK@CIN | Cincinnati Bearcats ML -8000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| TRIAL | 2026-12-29T23:00 | SCST@SCAR | South Carolina Gamecocks ML -20000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T23:00 | ME@BRWN | Brown Bears ML -450 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-29T23:00 | COPP@UMBC | UMBC Retrievers ML -235 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move, consensus_gap | yes |
| TRIAL | 2026-12-29T23:30 | RAD@MD | Maryland Terrapins ML -7000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-29T23:30 | CLMB@ALBY | Columbia Lions ML -300 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move, consensus_gap | yes |
| TRIAL | 2026-12-30T00:00 | DRKE@INST | Drake Bulldogs ML -176 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T00:00 | UNI@BEL | Belmont Bruins ML -250 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | SIE@FAIR | Siena Saints ML -150 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | UNF@UGA | Georgia Bulldogs ML -20000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T00:00 | FDU@VILL | Villanova Wildcats ML -20000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Miami (FL) Hurricanes ML -385 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | NEOM@KSU | Kansas State Wildcats ML -3000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | TCU Horned Frogs ML -10000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | Minnesota Golden Gophers ML -7000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | DEN@COLO | Colorado Buffaloes ML -1100 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | Murray State Racers ML -630 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | ILST@EVAN | Illinois State Redbirds ML -265 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Michigan State Spartans ML -20000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | CHS@NW | Northwestern Wildcats ML -2000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Arkansas Razorbacks ML -8000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:30 | SDAK@IOWA | Iowa Hawkeyes ML -7000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T02:00 | SIU@ASU | Arizona State Sun Devils ML -3000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T02:00 | PAC@USU | Utah State Aggies ML -8000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | UC Irvine Anteaters ML -650 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Boise State Broncos ML -3500 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | UCLA Bruins ML -450 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, consensus_gap | yes |
| TRIAL | 2026-12-30T03:00 | SDST@NEV | Nevada Wolf Pack ML -2800 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | AFA@UTAH | Utah Utes ML -780 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T03:00 | PRIN@SMC | Saint Mary's Gaels ML -1400 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | SAM@ALA | Alabama Crimson Tide ML -20000 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T03:00 | YALE@SF | San Francisco Dons ML -240 | `with_public_85_100` 7-0 (+10.0%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-29T19:00 | HCU@OKST | Houston Christian Huskies +23.5 (-110) | `with_public_50_59` 4-3 (+7.4%) | money_level | yes |
| TRIAL | 2026-12-29T19:00 | AMCC@HOU | Houston Cougars -33.5 (-118) | `with_public_50_59` 4-3 (+7.4%) | - | yes |
| TRIAL | 2026-12-29T22:00 | COOK@CIN | Bethune-Cookman Wildcats +22.5 (-110) | `with_public_50_59` 4-3 (+7.4%) | follow_move | yes |
| TRIAL | 2026-12-29T23:00 | SCST@SCAR | South Carolina State Bulldogs +24.5 (-102) | `with_public_50_59` 4-3 (+7.4%) | - | yes |
| TRIAL | 2026-12-29T23:30 | RAD@MD | Maryland Terrapins -21.5 (-110) | `with_public_50_59` 4-3 (+7.4%) | money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Illinois Fighting Illini -28.5 (-110) | `with_public_50_59` 4-3 (+7.4%) | money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Miami (FL) Hurricanes -8.5 (-110) | `with_public_50_59` 4-3 (+7.4%) | money_level, sharp_gap | yes |
| TRIAL | 2026-12-29T23:30 | RAD@MD | Under 144.5 (-110) | `justin_quiet_money` 3-3 (-2.4%) | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T00:00 | UNF@UGA | Over 168.5 (-110) | `pin_holding` 3-3 (-3.8%) | fade_public_50_59, pin_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T03:00 | PEPP@LMU | Loyola Marymount Lions ML +125 | `auto_consensus_gap+fade60+fd_ok` 0-0 | auto_consensus_gap+fade60+pin_hold, fade_public_75_84, consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | QUIN@RID | Rider Broncs ML +230 | `auto_consensus_gap+fade60+pin_hold` 0-0 | fade_public_85_100, consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T19:00 | HARV@BRY | Bryant Bulldogs +1.5 (-114) | `mined_sharp_steady_low_total` 0-0 | with_public_65_74, public_65, pin_value, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T23:00 | DSU@RUTG | Over 150.5 (-110) | `fade_public_50_59` 0-0 | pin_move, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | LSUNO@KU | Over 156.5 (-105) | `fade_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-29T23:00 | SYR@FSU | Florida State Seminoles ML +110 | `fade_public_65_74` 0-0 | money_moving, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Mount St. Mary's Mountaineers ML +114 | `fade_public_65_74` 0-0 | fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | Under 152.5 (-105) | `fade_public_60_64` 0-0 | sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Under 151.5 (-105) | `fade_public_60_64` 0-0 | - | yes |
| TRIAL | 2026-12-29T19:00 | HARV@BRY | Bryant Bulldogs ML -104 | `fade_public_50_59` 0-0 | justin_quiet_money, money_level, follow_move, rlm_ratio, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | UNF@UGA | North Florida Ospreys +25.5 (-112) | `with_public_65_74` 1-1 (-4.5%) | public_65 | yes |
| TRIAL | 2026-12-30T00:00 | FDU@VILL | Fairleigh Dickinson Knights +27.5 (-102) | `with_public_65_74` 1-1 (-4.5%) | public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | Minnesota Golden Gophers -21.5 (-120) | `with_public_65_74` 1-1 (-4.5%) | public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | LSUNO@KU | New Orleans Privateers +37.5 (-102) | `with_public_65_74` 1-1 (-4.5%) | public_65 | yes |
| TRIAL | 2026-12-30T02:00 | PAC@USU | Utah State Aggies -21.5 (-120) | `with_public_65_74` 1-1 (-4.5%) | public_65, money_level | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | UCLA Bruins -9.5 (-110) | `with_public_65_74` 1-1 (-4.5%) | public_65 | yes |
| TRIAL | 2026-12-30T00:00 | MVSU@BAY | Over 145.5 (-110) | `with_public_60_64` 0-0 | money_level | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | Over 152.5 (-115) | `with_public_60_64` 0-0 | money_level | yes |
| TRIAL | 2026-12-29T23:00 | DSU@RUTG | Delaware State Hornets +27.5 (-102) | `with_public_75_84` 0-0 | public_65, public_75 | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | TCU Horned Frogs -23.5 (-120) | `with_public_75_84` 0-0 | public_65, public_75, money_level | yes |
| TRIAL | 2026-12-30T01:00 | DEN@COLO | Colorado Buffaloes -13.5 (-110) | `with_public_75_84` 0-0 | public_65, public_75 | yes |
| TRIAL | 2026-12-30T01:00 | PV@TXAM | Prairie View A&M Panthers +36.5 (-115) | `with_public_75_84` 0-0 | public_65, public_75 | yes |
| TRIAL | 2026-12-30T01:30 | MORG@AUB | Morgan State Bears +39.5 (-115) | `with_public_75_84` 0-0 | public_65, public_75, money_level | yes |
| TRIAL | 2026-12-30T03:00 | SDST@NEV | Nevada Wolf Pack -17.5 (-110) | `with_public_75_84` 0-0 | public_65, public_75, pin_value, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T02:00 | SIU@ASU | Over 147.5 (-115) | `with_public_50_59` 0-0 | sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T00:00 | SIE@FAIR | Under 167.5 (-110) | `public_75` 5-5 (-5.3%) | public_65, with_public_75_84, money_level | yes |
| TRIAL | 2026-12-30T01:00 | NEOM@KSU | Over 147.5 (-115) | `public_75` 5-5 (-5.3%) | public_65, with_public_75_84, money_level | yes |
| TRIAL | 2026-12-30T01:00 | DEN@COLO | Over 145.5 (-115) | `public_75` 5-5 (-5.3%) | public_65, with_public_75_84, money_level | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Over 144.5 (-110) | `public_75` 5-5 (-5.3%) | public_65, with_public_75_84, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Under 169.5 (-105) | `public_75` 5-5 (-5.3%) | public_65, with_public_75_84, follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-29T23:00 | LIU@FLA | Over 147.5 (-115) | `public_65` 5-6 (-13.9%) | with_public_65_74, money_level | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Under 167.5 (-105) | `public_65` 5-6 (-13.9%) | with_public_65_74, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | Over 149.5 (-110) | `public_65` 5-6 (-13.9%) | with_public_65_74, money_level | yes |
| TRIAL | 2026-12-30T01:00 | ETAM@TEX | Over 155.5 (-115) | `public_65` 5-6 (-13.9%) | with_public_65_74, follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T01:00 | ALCN@VAN | Under 166.5 (-105) | `public_65` 5-6 (-13.9%) | with_public_65_74, money_level | yes |
| TRIAL | 2026-12-30T01:30 | MORG@AUB | Over 155.5 (-106) | `public_65` 5-6 (-13.9%) | with_public_65_74 | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | Over 147.5 (-115) | `public_65` 5-6 (-13.9%) | with_public_65_74, money_level | yes |
| TRIAL | 2026-12-29T19:00 | STNH@DART | Stonehill Skyhawks +6.5 (-106) | `fade_public_50_59` 3-4 (-18.2%) | follow_move | yes |
| TRIAL | 2026-12-29T19:00 | HCU@OKST | Oklahoma State Cowboys -23.5 (-110) | `fade_public_50_59` 3-4 (-18.2%) | money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2026-12-29T22:00 | COOK@CIN | Cincinnati Bearcats -22.5 (-110) | `fade_public_50_59` 3-4 (-18.2%) | money_level, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2026-12-29T23:00 | SYR@FSU | Florida State Seminoles +2.5 (-118) | `fade_public_50_59` 3-4 (-18.2%) | pin_value, money_level, consensus_gap, sharp_gap | yes |
| TRIAL | 2026-12-29T23:30 | RAD@MD | Radford Highlanders +21.5 (-110) | `fade_public_50_59` 3-4 (-18.2%) | money_delta | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Seattle Redhawks +28.5 (-110) | `fade_public_50_59` 3-4 (-18.2%) | money_delta | yes |
| TRIAL | 2026-12-30T00:00 | NORF@TENN | Tennessee Volunteers -30.5 (-105) | `fade_public_50_59` 3-4 (-18.2%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | North Carolina State Wolfpack +8.5 (-110) | `fade_public_50_59` 3-4 (-18.2%) | follow_move, money_moving, money_delta | yes |
| TRIAL | 2026-12-30T01:00 | UNH@ISU | New Hampshire Wildcats +36.5 (-110) | `public_65` 1-2 (-36.4%) | public_75, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | UC Irvine Anteaters -10.5 (-120) | `public_65` 1-2 (-36.4%) | public_75, with_public_85_100, money_level, consensus_gap | yes |
| TRIAL | 2026-12-29T23:00 | LIU@FLA | LIU Sharks +41.5 (-110) | `with_public_60_64` 0-1 (-100.0%) | consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | ETAM@TEX | East Texas A&M Lions +36.5 (-106) | `with_public_60_64` 0-1 (-100.0%) | pin_value, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Arkansas Razorbacks -22.5 (-120) | `with_public_60_64` 0-1 (-100.0%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | SAM@ALA | Alabama Crimson Tide -25.5 (-118) | `with_public_60_64` 0-1 (-100.0%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-29T19:00 | AMCC@HOU | Under 138.5 (-110) | `fade_public_85_100` 0-2 (-100.0%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-29T23:00 | SCST@SCAR | Under 140.5 (-106) | `fade_public_85_100` 0-2 (-100.0%) | fade_public_65 | yes |
| TRIAL | 2026-12-29T23:00 | COPP@UMBC | Under 134.5 (-105) | `fade_public_85_100` 0-2 (-100.0%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-29T19:00 | STNH@DART | Stonehill Skyhawks ML +225 | `justin_quiet_money` 0-2 (-100.0%) | justin_fade+line, fade_public_85_100, follow_move, money_delta, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | IONA@MRMK | Iona Gaels ML +142 | `justin_quiet_money` 0-2 (-100.0%) | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | North Carolina State Wolfpack ML +310 | `justin_quiet_money` 0-2 (-100.0%) | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | UTSA Roadrunners ML +2000 | `justin_quiet_money` 0-2 (-100.0%) | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:30 | SDAK@IOWA | South Dakota Coyotes ML +2000 | `justin_quiet_money` 0-2 (-100.0%) | justin_fade+line, fade_public_85_100, follow_move, money_delta, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | Fresno State Bulldogs ML +480 | `justin_quiet_money` 0-2 (-100.0%) | justin_fade+line, fade_public_85_100, follow_move, money_delta, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T22:00 | COOK@CIN | Bethune-Cookman Wildcats ML +2000 | `justin_fade+line` 0-4 (-100.0%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | UNI@BEL | Northern Iowa Panthers ML +205 | `justin_fade+line` 0-4 (-100.0%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | UIC Flames ML +460 | `justin_fade+line` 0-4 (-100.0%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | PRIN@SMC | Princeton Tigers ML +810 | `justin_fade+line` 0-4 (-100.0%) | fade_public_85_100, follow_move, rlm_quiet, consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | YALE@SF | Yale Bulldogs ML +198 | `justin_fade+line` 0-4 (-100.0%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-29T19:00 | HCU@OKST | Houston Christian Huskies ML +2200 | `fade_public_85_100` 0-7 (-100.0%) | fade_public_65 | yes |
| TRIAL | 2026-12-29T23:00 | SCST@SCAR | South Carolina State Bulldogs ML +2400 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T23:00 | COPP@UMBC | Coppin State Eagles ML +190 | `fade_public_85_100` 0-7 (-100.0%) | money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T23:30 | RAD@MD | Radford Highlanders ML +2000 | `fade_public_85_100` 0-7 (-100.0%) | money_moving, consensus_gap, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-29T23:30 | CLMB@ALBY | Albany Great Danes ML +240 | `fade_public_85_100` 0-7 (-100.0%) | money_delta, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | UNF@UGA | North Florida Ospreys ML +2500 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | FDU@VILL | Fairleigh Dickinson Knights ML +3500 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:30 | NWST@SFA | Northwestern State Demons ML +280 | `fade_public_85_100` 0-7 (-100.0%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | NEOM@KSU | Omaha Mavericks ML +1280 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | Oral Roberts Golden Eagles ML +2200 | `fade_public_85_100` 0-7 (-100.0%) | money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Pennsylvania Quakers ML +2400 | `fade_public_85_100` 0-7 (-100.0%) | money_moving, consensus_gap, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Texas Rio Grande Valley Vaqueros ML +2200 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | PAC@USU | Pacific Tigers ML +2000 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | VALP@BRAD | Bradley Braves ML +205 | `fade_public_85_100` 0-7 (-100.0%) | money_delta, money_moving, consensus_gap, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Lamar Cardinals ML +1400 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | SDST@NEV | South Dakota State Jackrabbits ML +1160 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | SAM@ALA | Samford Bulldogs ML +2500 | `fade_public_85_100` 0-7 (-100.0%) | consensus_gap, fade_public_65 | yes |
| BENCH | 2026-12-30T00:00 | UNI@BEL | Belmont Bruins -5.5 (-122) | `pin_value` 314-277 (-0.7%) | consensus_gap | yes |
| BENCH | 2026-12-30T00:00 | IONA@MRMK | Merrimack Warriors -3.5 (-120) | `pin_value` 314-277 (-0.7%) | consensus_gap | yes |
| BENCH | 2026-12-30T00:00 | MRST@MSM | Mount St. Mary's Mountaineers +2.5 (-112) | `pin_value` 314-277 (-0.7%) | - | yes |
| BENCH | 2026-12-30T01:30 | SDAK@IOWA | Iowa Hawkeyes -21.5 (-120) | `pin_value` 314-277 (-0.7%) | - | yes |
| BENCH | 2026-12-30T02:00 | VALP@BRAD | Bradley Braves +6.5 (-118) | `pin_value` 314-277 (-0.7%) | - | yes |
| BENCH | 2026-12-30T03:00 | YALE@SF | San Francisco Dons -5.5 (-120) | `pin_value` 314-277 (-0.7%) | - | yes |
| BENCH | 2026-12-29T23:00 | ME@BRWN | Maine Black Bears +9.5 (-114) | `follow_move` 471-451 (-2.0%) | - |  |
| BENCH | 2026-12-29T23:30 | CLMB@ALBY | Columbia Lions -7.5 (-104) | `follow_move` 471-451 (-2.0%) | - |  |
| BENCH | 2026-12-30T00:00 | UNI@BEL | Northern Iowa Panthers +5.5 (-100) | `follow_move` 471-451 (-2.0%) | - | yes |
| BENCH | 2026-12-30T00:00 | IONA@MRMK | Iona Gaels +3.5 (-102) | `follow_move` 471-451 (-2.0%) | - | yes |
| BENCH | 2026-12-30T01:00 | NEOM@KSU | Kansas State Wildcats -18.5 (-110) | `follow_move` 471-451 (-2.0%) | - |  |
| BENCH | 2026-12-30T01:00 | UIC@MURR | UIC Flames +10.5 (-102) | `follow_move` 471-451 (-2.0%) | - | yes |
| BENCH | 2026-12-30T01:00 | CHS@NW | Northwestern Wildcats -15.5 (-110) | `follow_move` 471-451 (-2.0%) | - |  |
| BENCH | 2026-12-30T03:00 | AFA@UTAH | Utah Utes -11.5 (-118) | `follow_move` 471-451 (-2.0%) | - | yes |
| BENCH | 2026-12-30T03:00 | YALE@SF | Yale Bulldogs +5.5 (-102) | `follow_move` 471-451 (-2.0%) | - | yes |
| BENCH | 2026-12-30T01:00 | UIC@MURR | Murray State Racers -10.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - | yes |
| BENCH | 2026-12-30T03:00 | PRIN@SMC | Over 153.5 (-110) | `sharp_gap` 621-630 (-5.1%) | money_moving, money_level |  |

## What the search added this run

No search this run (trial slots or weekly quota full).
