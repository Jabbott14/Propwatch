# CBB methods, ranked

Generated 2026-12-29 23:58 UTC by `methods.py` from 2030 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (11)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 52-88 (+22.8%) | -5.2u COOLING | 81-143 (-2.0%) | 1-2 (+8.3%) | 0-2 (-100.0%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 83-58 (+13.1%) | -0.8u COOLING | 158-159 (-4.3%) | 3-1 (+44.2%) | 3-1 (+45.3%) | 2026-12-03 |
| 3 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 132-103 (+7.9%) | -0.8u COOLING | 77-66 (+3.2%) | 2-1 (+28.7%) | 2-1 (+28.7%) | 2026-11-21 |
| 4 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 51-38 (+9.2%) | -2.9u COOLING | 25-24 (-2.5%) | 0-0 | 0-0 | 2026-11-21 |
| 5 | moneyline | `pin_move` | Pinnacle moved this way | 244-260 (+5.6%) | -2.7u COOLING | 104-106 (+1.8%) | 4-1 (+48.6%) | 2-1 (-2.7%) | 2026-11-21 |
| 6 | total | `consensus_gap` | FanDuel better than the other books | 164-130 (+5.5%) | +0.7u | 107-102 (-3.3%) | 3-3 (-5.1%) | 0-2 (-100.0%) | 2026-11-21 |
| 7 | total | `pin_value` | FanDuel's number better than Pinnacle's | 369-309 (+3.2%) | +0.8u | 181-161 (+0.5%) | 5-4 (+5.6%) | 2-4 (-37.0%) | 2026-11-21 |
| 8 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 27-64 (+4.7%) | -4.0u COOLING | 18-55 (+13.5%) | 0-0 | 0-0 | 2026-11-21 |
| 9 | spread | `fade_public_65` | 65%+ of tickets on the other side | 74-63 (+3.7%) | +5.0u | 284-254 (+1.0%) | 4-1 (+55.9%) | 3-1 (+44.9%) | 2026-12-13 |
| 10 | total | `money_delta` | big money swing this way | 250-222 (+1.5%) | -2.9u COOLING | 147-135 (-0.2%) | 5-3 (+20.4%) | 2-3 (-22.8%) | 2026-11-21 |
| 11 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 201-179 (+1.5%) | -0.8u COOLING | 122-104 (+3.4%) | 5-3 (+18.9%) | 3-3 (-4.6%) | 2026-11-21 |

## TRIAL (63)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 12 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 3-0 (+93.8%) | +2.8u | 142-146 (-5.3%) | 3-1 (+44.2%) | 3-1 (+45.3%) | 2026-12-27 |
| 13 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 3-0 (+91.5%) | +2.7u | 123-100 (+5.6%) | 1-0 (+90.9%) | 1-0 (+90.9%) | 2026-12-27 |
| 14 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 5-2 (+38.2%) | +2.7u | 292-307 (-6.3%) | 8-4 (+27.4%) | 6-3 (+28.7%) | 2026-12-27 |
| 15 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 6-3 (+28.3%) | +2.5u | 386-360 (-0.9%) | 6-3 (+27.4%) | 5-3 (+20.4%) | 2026-12-27 |
| 16 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 2-0 (+93.5%) | +1.9u | 128-113 (+2.3%) | 0-0 | 0-0 | 2026-12-27 |
| 17 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 3-1 (+43.6%) | +1.7u | 193-178 (-0.5%) | 2-1 (+24.7%) | 1-1 (-4.5%) | 2026-12-27 |
| 18 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 5-3 (+20.9%) | +1.7u | 209-207 (-3.6%) | 5-2 (+38.2%) | 5-2 (+38.2%) | 2026-12-27 |
| 19 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 4-2 (+26.3%) | +1.6u | 456-476 (-6.4%) | 3-3 (-5.8%) | 3-2 (+13.0%) | 2026-12-27 |
| 20 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+96.2%) | +1.0u | 148-170 (-10.9%) | 4-1 (+52.6%) | 0-0 | 2026-12-27 |
| 21 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+95.2%) | +0.9u | 92-79 (+2.9%) | 3-0 (+92.3%) | 1-0 (+95.2%) | 2026-12-27 |
| 22 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 35-14 (+36.7%) | 1-0 (+94.3%) | 1-0 (+94.3%) | 2026-12-27 |
| 23 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-0 (+90.9%) | +0.9u | 71-55 (+8.5%) | 0-0 | 0-0 | 2026-12-27 |
| 24 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 181-175 (-2.5%) | 3-1 (+43.2%) | 1-0 (+90.9%) | 2026-12-27 |
| 25 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 2-1 (+29.0%) | +0.9u | 224-226 (-4.8%) | 4-1 (+55.9%) | 2-1 (+28.4%) | 2026-12-27 |
| 26 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 2-1 (+28.7%) | +0.9u | 218-193 (+1.7%) | 2-1 (+28.7%) | 2-1 (+28.7%) | 2026-12-27 |
| 27 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 1-0 (+87.0%) | +0.9u | 138-133 (+4.1%) | 2-0 (+56.5%) | 1-0 (+87.0%) | 2026-12-27 |
| 28 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 1-0 (+87.0%) | +0.9u | 32-33 (-8.7%) | 1-0 (+87.0%) | 1-0 (+87.0%) | 2026-12-27 |
| 29 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 5-4 (+7.0%) | +0.6u | 501-457 (-0.1%) | 4-4 (-4.0%) | 4-4 (-2.9%) | 2026-12-27 |
| 30 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 3-2 (+13.4%) | +0.7u | 365-372 (-5.7%) | 3-3 (-5.8%) | 3-2 (+13.0%) | 2026-12-27 |
| 31 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 6-5 (+4.4%) | +0.5u | 390-395 (-5.0%) | 9-4 (+32.1%) | 7-5 (+12.1%) | 2026-12-27 |
| 32 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 9-1 (-1.2%) | -0.1u | 1104-316 (-3.9%) | 9-1 (-1.5%) | 9-1 (-2.0%) | 2026-12-27 |
| 33 | moneyline | `public_75` | 75%+ of tickets on this side | 9-1 (-1.2%) | -0.1u | 1203-396 (-4.0%) | 10-1 (+5.5%) | 9-1 (-2.0%) | 2026-12-27 |
| 34 | moneyline | `public_65` | 65%+ of tickets on this side | 9-1 (-1.2%) | -0.1u | 1238-434 (-4.4%) | 10-1 (+5.5%) | 9-1 (-2.0%) | 2026-12-27 |
| 35 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 4-4 (-4.0%) | -0.3u | 392-339 (+2.2%) | 4-4 (-4.0%) | 3-4 (-17.0%) | 2026-12-27 |
| 36 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-0 | +0.0u | 26-81 (+33.0%) | 0-0 | 0-0 | 2026-12-27 |
| 37 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 44-94 (+30.4%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-0 | +0.0u | 44-109 (+28.0%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 39 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 0-0 | +0.0u | 73-39 (+24.7%) | 1-0 (+90.9%) | 0-0 | 2026-12-28 |
| 40 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 0-0 | +0.0u | 98-54 (+22.8%) | 0-0 | 0-0 | 2026-12-28 |
| 41 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 173-137 (+6.6%) | 1-0 (+90.9%) | 0-0 | 2026-12-27 |
| 42 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 96-76 (+7.1%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 20-13 (+11.8%) | 1-0 (+76.9%) | 0-0 | 2026-12-27 |
| 44 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 36-30 (+5.3%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 38-35 (+5.0%) | 0-0 | 0-0 | 2026-12-27 |
| 46 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 80-99 (+0.3%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 50 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 99-80 (-4.6%) | 1-0 (+75.8%) | 0-0 | 2026-12-27 |
| 51 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 66-73 (-8.9%) | 0-0 | 0-0 | 2026-12-27 |
| 52 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 35-38 (-12.4%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 13-20 (-21.0%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 54 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 76-96 (-16.4%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | total | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 137-173 (-15.7%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 56 | total | `with_public_85_100` | 85-100% of tickets on this side | 3-3 (-5.2%) | -0.3u | 375-365 (-4.0%) | 6-4 (+14.1%) | 4-3 (+8.0%) | 2026-12-27 |
| 57 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 3-3 (-5.2%) | -0.3u | 365-375 (-5.2%) | 4-6 (-24.0%) | 3-4 (-18.2%) | 2026-12-27 |
| 58 | spread | `with_public_50_59` | 50-59% of tickets on this side | 5-6 (-14.8%) | -1.6u | 395-390 (-4.2%) | 4-9 (-41.0%) | 5-7 (-21.3%) | 2026-12-27 |
| 59 | spread | `with_public_65_74` | 65-74% of tickets on this side | 1-2 (-36.4%) | -1.1u | 226-224 (-4.6%) | 1-4 (-61.8%) | 1-2 (-36.4%) | 2026-12-27 |
| 60 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 170-148 (+1.6%) | 1-4 (-63.3%) | 0-0 | 2026-12-27 |
| 61 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 33-32 (+0.0%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 62 | total | `with_public_65_74` | 65-74% of tickets on this side | 0-1 (-100.0%) | -1.0u | 175-181 (-6.3%) | 1-3 (-53.2%) | 0-1 (-100.0%) | 2026-12-27 |
| 63 | total | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 79-92 (-12.0%) | 0-3 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 64 | spread | `public_75` | 75%+ of tickets on this side | 0-1 (-100.0%) | -1.0u | 90-131 (-22.8%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 65 | spread | `with_public_85_100` | 85-100% of tickets on this side | 0-1 (-100.0%) | -1.0u | 14-35 (-45.3%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 66 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-4 (-35.0%) | -1.8u | 149-344 (-8.4%) | 1-5 (-46.7%) | 1-3 (-18.8%) | 2026-12-27 |
| 67 | total | `public_75` | 75%+ of tickets on this side | 6-8 (-18.7%) | -2.6u | 582-574 (-4.5%) | 7-7 (-4.9%) | 6-8 (-19.0%) | 2026-12-27 |
| 68 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 3-3 (-31.8%) | -1.9u | 266-297 (+2.8%) | 4-1 (+48.6%) | 2-1 (-2.7%) | 2026-12-27 |
| 69 | total | `with_public_75_84` | 75-84% of tickets on this side | 3-5 (-28.8%) | -2.3u | 207-209 (-5.5%) | 2-5 (-45.9%) | 2-5 (-45.9%) | 2026-12-27 |
| 70 | spread | `public_65` | 65%+ of tickets on this side | 1-3 (-52.3%) | -2.1u | 316-355 (-10.6%) | 1-4 (-61.8%) | 1-3 (-52.3%) | 2026-12-27 |
| 71 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 0-2 (-100.0%) | -2.0u | 84-50 (+18.6%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-28 |
| 72 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-2 (-100.0%) | -2.0u | 82-140 (+15.9%) | 1-1 (+62.5%) | 0-1 (-100.0%) | 2026-12-27 |
| 73 | total | `public_65` | 65%+ of tickets on this side | 6-9 (-24.1%) | -3.6u | 757-755 (-4.9%) | 7-9 (-17.0%) | 6-9 (-24.4%) | 2026-12-27 |
| 74 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-5 (-45.8%) | -2.8u | 193-473 (-8.8%) | 1-5 (-46.7%) | 1-4 (-35.0%) | 2026-12-27 |
| 75 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-3 (-100.0%) | -3.0u | 99-157 (+21.0%) | 1-1 (+62.5%) | 0-1 (-100.0%) | 2026-12-27 |
| 76 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-3 (-100.0%) | -3.0u | 70-128 (+13.5%) | 1-1 (+62.5%) | 0-1 (-100.0%) | 2026-12-27 |
| 77 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 1-9 (-67.5%) | -6.8u | 316-1104 (-19.3%) | 1-9 (-64.5%) | 1-9 (-67.5%) | 2026-12-27 |

## BENCH (28)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 78 | total | `pin_move` | Pinnacle moved this way | 406-371 (-0.2%) | +2.9u | 202-195 (-2.7%) | 5-4 (+6.5%) | 5-4 (+7.5%) | 2026-11-21 |
| 79 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 314-279 (-1.0%) | +0.6u | 163-150 (-2.5%) | 5-4 (+4.4%) | 4-3 (+8.0%) | 2026-11-21 |
| 80 | spread | `money_level` | majority of the money | 615-572 (-1.5%) | +2.9u | 320-335 (-7.1%) | 7-9 (-17.0%) | 7-9 (-16.7%) | 2026-11-21 |
| 81 | total | `follow_move` | FanDuel moved this way | 582-550 (-1.7%) | +3.0u | 301-305 (-5.0%) | 10-6 (+19.2%) | 8-6 (+9.7%) | 2026-11-21 |
| 82 | spread | `follow_move` | FanDuel moved this way | 472-453 (-2.1%) | +1.1u | 250-266 (-7.5%) | 10-3 (+46.2%) | 7-3 (+34.1%) | 2026-11-21 |
| 83 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 246-237 (-2.0%) | +1.1u | 88-108 (-14.0%) | 8-4 (+27.4%) | 6-3 (+28.7%) | 2026-11-21 |
| 84 | spread | `pin_move` | Pinnacle moved this way | 380-365 (-2.5%) | +1.0u | 195-216 (-9.3%) | 3-3 (-5.8%) | 3-3 (-5.8%) | 2026-11-21 |
| 85 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 122-120 (-2.7%) | +3.1u | 47-47 (-3.7%) | 2-0 (+93.5%) | 2-0 (+93.5%) | 2026-11-21 |
| 86 | spread | `consensus_gap` | FanDuel better than the other books | 110-102 (-3.4%) | -3.4u | 86-75 (-1.0%) | 1-2 (-38.9%) | 0-0 | 2026-11-21 |
| 87 | spread | `old_strong` | 3 of the 5 original signals | 49-48 (-3.2%) | +1.0u | 77-78 (-4.3%) | 0-0 | 0-0 | 2026-12-03 |
| 88 | total | `fade_public_65` | 65%+ of tickets on the other side | 177-179 (-4.6%) | +3.0u | 587-584 (-3.8%) | 9-7 (+7.4%) | 9-6 (+15.4%) | 2026-12-13 |
| 89 | total | `sharp_gap` | money % above ticket % | 624-632 (-5.0%) | -0.8u | 328-345 (-6.8%) | 6-10 (-28.9%) | 8-8 (-3.7%) | 2026-11-21 |
| 90 | spread | `money_moving` | money shifting this way | 581-584 (-5.1%) | +4.9u | 326-321 (-4.2%) | 10-6 (+19.2%) | 10-6 (+19.4%) | 2026-11-21 |
| 91 | moneyline | `money_level` | majority of the money | 841-358 (-5.3%) | +0.1u | 423-160 (-4.2%) | 9-2 (-10.5%) | 9-2 (-10.9%) | 2026-11-21 |
| 92 | spread | `money_delta` | big money swing this way | 188-192 (-5.6%) | +2.9u | 125-128 (-5.6%) | 5-4 (+6.6%) | 5-4 (+6.6%) | 2026-11-21 |
| 93 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 62-64 (-5.9%) | -4.8u | 42-44 (-6.8%) | 0-0 | 0-0 | 2026-11-21 |
| 94 | spread | `sharp_gap` | money % above ticket % | 576-589 (-5.9%) | +2.9u | 329-318 (-3.3%) | 8-8 (-4.6%) | 8-8 (-4.8%) | 2026-11-21 |
| 95 | total | `money_moving` | money shifting this way | 620-643 (-6.2%) | -2.8u | 323-353 (-8.6%) | 8-8 (-5.0%) | 5-11 (-40.3%) | 2026-11-21 |
| 96 | total | `money_level` | majority of the money | 645-672 (-7.0%) | -3.0u | 358-329 (-0.6%) | 8-8 (-5.1%) | 6-10 (-29.1%) | 2026-11-21 |
| 97 | moneyline | `money_delta` | big money swing this way | 126-285 (-7.9%) | -12.9u | 50-169 (-20.4%) | 1-3 (-20.0%) | 1-2 (+8.3%) | 2026-11-21 |
| 98 | moneyline | `follow_move` | FanDuel moved this way | 551-561 (-7.9%) | -6.9u | 321-205 (-3.8%) | 4-5 (-29.0%) | 4-5 (-28.7%) | 2026-11-21 |
| 99 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 74-198 (-10.0%) | -2.0u | 39-77 (+17.1%) | 1-3 (-18.8%) | 0-2 (-100.0%) | 2026-11-21 |
| 100 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 150-379 (-11.1%) | -11.8u | 54-110 (-1.5%) | 1-5 (-46.7%) | 1-4 (-35.0%) | 2026-11-21 |
| 101 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 97-249 (-11.8%) | -10.2u | 39-80 (+1.9%) | 1-5 (-46.7%) | 1-3 (-18.8%) | 2026-11-21 |
| 102 | moneyline | `consensus_gap` | FanDuel better than the other books | 326-267 (-11.9%) | -6.8u | 141-279 (-20.0%) | 5-4 (-31.7%) | 1-2 (-37.7%) | 2026-11-21 |
| 103 | moneyline | `money_moving` | money shifting this way | 485-621 (-11.8%) | -4.3u | 214-321 (-8.3%) | 2-9 (-81.5%) | 7-4 (-11.2%) | 2026-11-21 |
| 104 | moneyline | `sharp_gap` | money % above ticket % | 481-629 (-12.0%) | -5.7u | 206-331 (-10.0%) | 2-9 (-81.0%) | 4-5 (-30.0%) | 2026-11-21 |
| 105 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 74-277 (-28.8%) | -14.5u | 361-970 (-13.2%) | 1-10 (-67.7%) | 1-9 (-67.5%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 0-0 | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 0-1 (-100.0%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 0-1 (-100.0%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 3-5 (-28.8%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 3-3 (-5.2%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 5-6 (-14.8%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 0-1 (-100.0%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 1-2 (-36.4%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 0-0 | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 0-1 (-100.0%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 1-0 (+87.0%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-0 | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 0-0 | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 0-0 | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 9-1 (-1.2%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-30T00:00 | DRKE@INST | Indiana State Sycamores ML +142 | `old_strong` 52-88 (+22.8%) | pin_move, justin_quiet_money, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, fade_public_85_100, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | IONA@MRMK | Iona Gaels ML +138 | `old_strong` 52-88 (+22.8%) | pin_move, justin_quiet_money, pin_holding, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, fade_public_85_100, money_delta, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | SIE@FAIR | Fairfield Stags ML +140 | `old_strong` 52-88 (+22.8%) | pin_move, auto_consensus_gap+fade60+fd_ok, fade_public_75_84, justin_fade+line, justin_fade+line+pin, follow_move, rlm_quiet, consensus_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T01:00 | DEN@COLO | Denver Pioneers ML +760 | `old_strong` 52-88 (+22.8%) | pin_move, justin_quiet_money, pin_holding, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, fade_public_85_100, money_delta, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T03:00 | SDSU@UCLA | San Diego State Aztecs ML +385 | `old_strong` 52-88 (+22.8%) | justin_quiet_money, justin_fade+line, fade_public_85_100, follow_move, pin_rlm, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T03:00 | YALE@SF | Yale Bulldogs ML +198 | `old_strong` 52-88 (+22.8%) | pin_move, justin_quiet_money, pin_holding, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, justin_fade+line+pin+limit, fade_public_85_100, money_delta, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | IONA@MRMK | Under 126.5 (-106) | `old_strong` 83-58 (+13.1%) | justin_fade+line+pin, justin_fade+line, pin_holding, pin_holding+good_number, justin_fade+line+pin+limit, fade_public_85_100, pin_move, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | QUIN@RID | Under 141.5 (-110) | `old_strong` 83-58 (+13.1%) | pin_rlm, money_delta, rlm_ratio, justin_quiet_money, justin_quiet_money+pin, fade_public_85_100, pin_move, follow_move, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T00:00 | SIE@FAIR | Over 168.5 (-110) | `old_strong` 83-58 (+13.1%) | justin_fade+line+pin, justin_fade+line, fade_public_65_74, pin_holding, justin_fade+line+pin+limit, pin_move, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | NORF@TENN | Under 139.5 (-110) | `old_strong` 83-58 (+13.1%) | pin_rlm, rlm_ratio, justin_fade+line+pin, justin_fade+line, justin_quiet_money, fade_public_75_84, justin_quiet_money+pin, pin_holding, pin_holding+good_number, pin_move, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:00 | MVSU@BAY | Under 143.5 (-105) | `old_strong` 83-58 (+13.1%) | pin_rlm, rlm_ratio, justin_quiet_money, fade_public_75_84, justin_quiet_money+pin, pin_holding, pin_move, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | PV@TXAM | Over 163.5 (-110) | `old_strong` 83-58 (+13.1%) | pin_rlm, pin_value, money_delta, rlm_ratio, justin_quiet_money, fade_public_60_64, justin_quiet_money+pin, pin_holding, pin_holding+good_number, mined_swing_quiet_game, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T01:30 | SDAK@IOWA | Under 133.5 (-110) | `old_strong` 83-58 (+13.1%) | pin_rlm, money_delta, rlm_ratio, justin_quiet_money, justin_quiet_money+pin, pin_holding, fade_public_85_100, pin_move, follow_move, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T03:00 | SDSU@UCLA | Under 147.5 (-110) | `old_strong` 83-58 (+13.1%) | consensus_gap, justin_fade+line+pin, justin_fade+line, fade_public_75_84, pin_move, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2026-12-30T00:00 | UNF@UGA | Over 168.5 (-115) | `pin_rlm` 132-103 (+7.9%) | consensus_gap, fade_public_60_64, pin_holding, pin_move, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T03:00 | AFA@UTAH | Over 162.5 (-110) | `pin_rlm` 132-103 (+7.9%) | pin_value, money_delta, fade_public_65_74, pin_holding, pin_holding+good_number, pin_move, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T00:00 | DRKE@INST | Indiana State Sycamores +4.5 (-120) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, justin_quiet_money+pin, justin_quiet_money, pin_holding, fade_public_65_74, pin_holding+good_number, pin_value, follow_move, pin_move, consensus_gap, old_strong, money_moving, money_delta, rlm_ratio, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | UNF@UGA | Georgia Bulldogs -25.5 (-108) | `pin_rlm` 51-38 (+9.2%) | pin_holding, fade_public_60_64, pin_holding+good_number, pin_value, money_level, pin_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | FDU@VILL | Villanova Wildcats -27.5 (-110) | `pin_rlm` 51-38 (+9.2%) | justin_quiet_money+pin, justin_quiet_money, fade_public_60_64, money_level, follow_move, pin_move, old_strong, money_moving, rlm_ratio, sharp_gap | yes |
| COOLING | 2026-12-30T01:00 | DEN@COLO | Denver Pioneers +13.5 (-102) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, justin_quiet_money+pin, justin_quiet_money, fade_public_75_84, money_level, follow_move, pin_move, old_strong, money_moving, money_delta, rlm_ratio, sharp_gap | yes |
| COOLING | 2026-12-30T01:00 | PENN@MSU | Michigan State Spartans -24.5 (-110) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, justin_quiet_money+pin, justin_quiet_money, pin_holding, fade_public_85_100, pin_holding+good_number, pin_value, money_level, follow_move, pin_move, old_strong, money_moving, rlm_ratio, sharp_gap | yes |
| COOLING | 2026-12-30T01:00 | ETAM@TEX | Texas Longhorns -36.5 (-114) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, pin_holding, fade_public_85_100, pin_holding+good_number, money_level, pin_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T01:30 | MORG@AUB | Auburn Tigers -41.5 (-108) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, justin_quiet_money+pin, justin_quiet_money, pin_holding, fade_public_85_100, money_level, follow_move, pin_move, old_strong, money_moving, money_delta, rlm_ratio, sharp_gap | yes |
| COOLING | 2026-12-30T02:00 | SIU@ASU | Arizona State Sun Devils -17.5 (-120) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, justin_quiet_money+pin, justin_fade+line, justin_quiet_money, pin_holding, fade_public_85_100, justin_fade+line+pin, pin_holding+good_number, justin_fade+line+pin+limit, pin_value, follow_move, pin_move, rlm_quiet, consensus_gap, old_strong, money_moving, rlm_ratio, sharp_gap | yes |
| COOLING | 2026-12-30T02:00 | LAM@BSU | Boise State Broncos -19.5 (-110) | `pin_rlm` 51-38 (+9.2%) | fade_public_65, justin_quiet_money+pin, justin_fade+line, justin_quiet_money, pin_holding, fade_public_85_100, justin_fade+line+pin, pin_holding+good_number, follow_move, pin_move, rlm_quiet, old_strong, money_moving, rlm_ratio, sharp_gap | yes |
| COOLING | 2026-12-30T03:00 | SDST@NEV | South Dakota State Jackrabbits +17.5 (-110) | `pin_rlm` 51-38 (+9.2%) | pin_holding, fade_public_60_64, pin_holding+good_number, money_level, pin_move, money_moving, money_delta, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | UNI@BEL | Belmont Bruins ML -275 | `pin_move` 244-260 (+5.6%) | pin_holding+good_number, with_public_85_100, public_75, public_65, pin_holding, money_level, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | QUIN@RID | Quinnipiac Bobcats ML -285 | `pin_move` 244-260 (+5.6%) | pin_holding+good_number, with_public_85_100, public_75, public_65, pin_holding, money_level, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | MRST@MSM | Marist Red Foxes ML -134 | `pin_move` 244-260 (+5.6%) | pin_holding+good_number, public_65, with_public_65_74, pin_holding, money_level, follow_move | yes |
| COOLING | 2026-12-30T00:30 | NWST@SFA | Stephen F. Austin Lumberjacks ML -335 | `pin_move` 244-260 (+5.6%) | with_public_85_100, public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T01:00 | ILST@EVAN | Evansville Purple Aces ML +215 | `pin_move` 244-260 (+5.6%) | pin_holding, fade_public_85_100, money_delta, pin_rlm, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T02:00 | VALP@BRAD | Valparaiso Beacons ML -250 | `pin_move` 244-260 (+5.6%) | pin_holding+good_number, with_public_85_100, public_75, public_65, pin_holding, money_level, follow_move, consensus_gap | yes |
| COOLING | 2026-12-30T03:00 | AFA@UTAH | Air Force Falcons ML +500 | `pin_move` 244-260 (+5.6%) | pin_holding, fade_public_85_100, money_delta, pin_rlm, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T03:00 | PEPP@LMU | Pepperdine Waves ML -150 | `pin_move` 244-260 (+5.6%) | public_75, public_65, with_public_75_84, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T00:00 | DRKE@INST | Under 142.5 (-114) | `consensus_gap` 164-130 (+5.5%) | pin_value, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2026-12-30T01:00 | NCST@MIA | Over 150.5 (-115) | `consensus_gap` 164-130 (+5.5%) | with_public_65_74, public_65, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | UTSA@MINN | Over 146.5 (-115) | `consensus_gap` 164-130 (+5.5%) | public_75, with_public_75_84, public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | ILST@EVAN | Over 146.5 (-110) | `consensus_gap` 164-130 (+5.5%) | pin_value, with_public_85_100, public_75, public_65, pin_move, money_level | yes |
| LEAD | 2026-12-30T01:00 | LSUNO@KU | Under 154.5 (-110) | `consensus_gap` 164-130 (+5.5%) | rlm_ratio, justin_quiet_money, justin_quiet_money+pin, pin_holding, fade_public_50_59, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T02:00 | LAM@BSU | Over 168.5 (-115) | `consensus_gap` 164-130 (+5.5%) | pin_value, fade_public_75_84, fade_public_65 | yes |
| LEAD | 2026-12-30T03:00 | PEPP@LMU | Over 147.5 (-115) | `consensus_gap` 164-130 (+5.5%) | pin_value, pin_holding, pin_holding+good_number, public_75, with_public_75_84, public_65, pin_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T17:00 | TOL@MICH | Over 165.5 (-110) | `consensus_gap` 164-130 (+5.5%) | follow_move |  |
| LEAD | 2026-12-30T19:00 | TEM@RICE | Over 151.5 (-115) | `consensus_gap` 164-130 (+5.5%) | follow_move |  |
| LEAD | 2026-12-30T21:00 | LAF@NAVY | Over 133.5 (-110) | `consensus_gap` 164-130 (+5.5%) | follow_move |  |
| LEAD | 2026-12-30T21:30 | AMER@LEH | Over 141.5 (-110) | `consensus_gap` 164-130 (+5.5%) | follow_move |  |
| LEAD | 2026-12-30T23:00 | FUR@VMI | Over 152.5 (-115) | `consensus_gap` 164-130 (+5.5%) | - |  |
| LEAD | 2026-12-30T23:00 | TNTC@WOF | Under 174.5 (-110) | `consensus_gap` 164-130 (+5.5%) | - |  |
| LEAD | 2026-12-31T00:00 | URI@JOES | Over 142.5 (-110) | `consensus_gap` 164-130 (+5.5%) | - | yes |
| LEAD | 2026-12-31T00:00 | LAS@DAY | Over 141.5 (-110) | `consensus_gap` 164-130 (+5.5%) | - |  |
| LEAD | 2026-12-31T00:00 | CIT@UNCG | Under 141.5 (-110) | `consensus_gap` 164-130 (+5.5%) | - | yes |
| LEAD | 2026-12-31T00:00 | GB@OAK | Over 149.5 (-110) | `consensus_gap` 164-130 (+5.5%) | - |  |
| LEAD | 2026-12-31T01:00 | STET@UALR | Under 158.5 (-110) | `consensus_gap` 164-130 (+5.5%) | - | yes |
| LEAD | 2026-12-31T02:00 | LINW@SIUE | Over 138.5 (-115) | `consensus_gap` 164-130 (+5.5%) | - | yes |
| LEAD | 2026-12-30T00:00 | UNI@BEL | Over 144.5 (-115) | `pin_value` 369-309 (+3.2%) | with_public_65_74, public_65 | yes |
| LEAD | 2026-12-30T00:00 | SIE@FAIR | Under 168.5 (-110) | `pin_value` 369-309 (+3.2%) | with_public_65_74, public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T00:00 | UNF@UGA | Under 168.5 (-105) | `pin_value` 369-309 (+3.2%) | with_public_60_64 | yes |
| LEAD | 2026-12-30T00:00 | MVSU@BAY | Over 143.5 (-115) | `pin_value` 369-309 (+3.2%) | public_75, with_public_75_84, public_65, money_level | yes |
| LEAD | 2026-12-30T00:00 | FDU@VILL | Over 146.5 (-110) | `pin_value` 369-309 (+3.2%) | pin_holding, pin_holding+good_number, public_75, with_public_75_84, public_65, pin_move, follow_move, money_level | yes |
| LEAD | 2026-12-30T01:00 | DEN@COLO | Under 145.5 (-105) | `pin_value` 369-309 (+3.2%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-30T01:00 | PENN@MSU | Under 153.5 (-110) | `pin_value` 369-309 (+3.2%) | mined_quiet_side_full_limit, fade_public_50_59 | yes |
| LEAD | 2026-12-30T01:00 | ETAM@TEX | Over 155.5 (-115) | `pin_value` 369-309 (+3.2%) | pin_holding, pin_holding+good_number, with_public_60_64, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | ALCN@VAN | Over 166.5 (-115) | `pin_value` 369-309 (+3.2%) | money_delta, rlm_ratio, justin_quiet_money, fade_public_65_74, mined_swing_quiet_game, follow_move, fade_public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T01:00 | CHS@NW | Over 134.5 (-110) | `pin_value` 369-309 (+3.2%) | pin_holding, pin_holding+good_number, with_public_85_100, public_75, public_65, pin_move, money_level | yes |
| LEAD | 2026-12-30T01:00 | UNH@ISU | Over 135.5 (-110) | `pin_value` 369-309 (+3.2%) | with_public_85_100, public_75, public_65, follow_move | yes |
| LEAD | 2026-12-30T01:00 | LSUNO@KU | Over 154.5 (-110) | `pin_value` 369-309 (+3.2%) | with_public_50_59 | yes |
| LEAD | 2026-12-30T01:30 | SDAK@IOWA | Over 133.5 (-110) | `pin_value` 369-309 (+3.2%) | with_public_85_100, public_75, public_65 | yes |
| LEAD | 2026-12-30T02:00 | SIU@ASU | Under 147.5 (-105) | `pin_value` 369-309 (+3.2%) | fade_public_75_84, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-30T02:00 | PAC@USU | Over 155.5 (-110) | `pin_value` 369-309 (+3.2%) | rlm_ratio, justin_quiet_money, justin_quiet_money+pin, pin_holding, pin_holding+good_number, mined_quiet_side_full_limit, fade_public_50_59, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T02:00 | VALP@BRAD | Over 138.5 (-110) | `pin_value` 369-309 (+3.2%) | with_public_85_100, public_75, public_65, money_level | yes |
| LEAD | 2026-12-30T03:00 | SDST@NEV | Over 148.5 (-115) | `pin_value` 369-309 (+3.2%) | with_public_50_59, follow_move, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-30T03:00 | SAM@ALA | Under 169.5 (-110) | `pin_value` 369-309 (+3.2%) | with_public_65_74, public_65, follow_move | yes |
| COOLING | 2026-12-30T01:00 | CHS@NW | Chicago State Cougars ML +1060 | `pin_value` 27-64 (+4.7%) | auto_pin_value+fade60+pin_hold, auto_consensus_gap+fade60+fd_ok, auto_consensus_gap+fade60+pin_hold, fade_public_85_100, pin_rlm, consensus_gap, money_moving, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T02:00 | SIU@ASU | Southern Illinois Salukis ML +1280 | `pin_value` 27-64 (+4.7%) | auto_consensus_gap+fade60+fd_ok, fade_public_85_100, consensus_gap, money_moving, sharp_gap, fade_public_65 | yes |
| LEAD | 2026-12-30T01:00 | NCST@MIA | North Carolina State Wolfpack +8.5 (-102) | `fade_public_65` 74-63 (+3.7%) | justin_fade+line, fade_public_65_74, follow_move, rlm_quiet, money_moving | yes |
| LEAD | 2026-12-30T01:00 | NEOM@KSU | Omaha Mavericks +18.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_65_74, money_moving, money_delta, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | ORU@TCU | TCU Horned Frogs -23.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | UTSA@MINN | Minnesota Golden Gophers -21.5 (-120) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, consensus_gap, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | UIC@MURR | UIC Flames +11.5 (-102) | `fade_public_65` 74-63 (+3.7%) | justin_fade+line, fade_public_65_74, follow_move, rlm_quiet | yes |
| LEAD | 2026-12-30T01:00 | ILST@EVAN | Illinois State Redbirds -6.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_65_74 | yes |
| LEAD | 2026-12-30T01:00 | CHS@NW | Chicago State Cougars +15.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_65_74, mined_sharp_steady_low_total, money_moving, money_delta, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | UTRGV@ARK | Arkansas Razorbacks -23.5 (-120) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, money_level, money_moving, money_delta, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | PV@TXAM | Texas A&M Aggies -36.5 (-105) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | UNH@ISU | Iowa State Cyclones -36.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, money_moving, money_delta, sharp_gap | yes |
| LEAD | 2026-12-30T01:00 | LSUNO@KU | Kansas Jayhawks -37.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T01:30 | SDAK@IOWA | Iowa Hawkeyes -21.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, mined_sharp_steady_low_total, pin_value, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T02:00 | PAC@USU | Utah State Aggies -21.5 (-120) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T02:00 | FRES@UCI | Fresno State Bulldogs +10.5 (-102) | `fade_public_65` 74-63 (+3.7%) | justin_quiet_money, fade_public_65_74, money_level, follow_move, money_moving, money_delta, rlm_ratio, sharp_gap | yes |
| LEAD | 2026-12-30T03:00 | SDSU@UCLA | San Diego State Aztecs +9.5 (-105) | `fade_public_65` 74-63 (+3.7%) | fade_public_65_74, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T03:00 | PRIN@SMC | Princeton Tigers +14.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_75_84 | yes |
| LEAD | 2026-12-30T03:00 | SAM@ALA | Alabama Crimson Tide -25.5 (-110) | `fade_public_65` 74-63 (+3.7%) | fade_public_85_100, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T00:00 | SEA@ILL | Over 168.5 (-115) | `money_delta` 250-222 (+1.5%) | fade_public_60_64, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T00:00 | UNI@BEL | Under 144.5 (-105) | `money_delta` 250-222 (+1.5%) | fade_public_65_74, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T00:00 | FDU@VILL | Under 146.5 (-110) | `money_delta` 250-222 (+1.5%) | fade_public_75_84, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | NEOM@KSU | Under 147.5 (-105) | `money_delta` 250-222 (+1.5%) | justin_fade+line, justin_quiet_money, fade_public_75_84, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | ETAM@TEX | Under 155.5 (-105) | `money_delta` 250-222 (+1.5%) | fade_public_60_64 | yes |
| COOLING | 2026-12-30T01:00 | CHS@NW | Under 134.5 (-110) | `money_delta` 250-222 (+1.5%) | rlm_ratio, justin_fade+line, justin_quiet_money, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | UNH@ISU | Under 135.5 (-110) | `money_delta` 250-222 (+1.5%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T03:00 | PRIN@SMC | Over 153.5 (-110) | `money_delta` 250-222 (+1.5%) | fade_public_50_59, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T03:00 | SAM@ALA | Over 169.5 (-110) | `money_delta` 250-222 (+1.5%) | fade_public_65_74, fade_public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T00:30 | NWST@SFA | Under 138.5 (-110) | `rlm_ratio` 201-179 (+1.5%) | justin_fade+line, justin_quiet_money, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T01:00 | ILST@EVAN | Under 146.5 (-110) | `rlm_ratio` 201-179 (+1.5%) | justin_fade+line, justin_quiet_money, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T02:00 | VALP@BRAD | Under 138.5 (-110) | `rlm_ratio` 201-179 (+1.5%) | justin_fade+line, justin_quiet_money, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T02:00 | FRES@UCI | Under 147.5 (-105) | `rlm_ratio` 201-179 (+1.5%) | justin_fade+line, justin_quiet_money, fade_public_75_84, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Under 128.5 (-110) | `justin_fade+line` 5-2 (+38.2%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Under 150.5 (-105) | `justin_fade+line` 5-2 (+38.2%) | justin_quiet_money, fade_public_65_74, follow_move, rlm_quiet, fade_public_65, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | Under 148.5 (-110) | `justin_fade+line` 5-2 (+38.2%) | justin_quiet_money, fade_public_65_74, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | Under 146.5 (-105) | `fade_public_75_84` 5-3 (+20.9%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | PEPP@LMU | Under 147.5 (-105) | `fade_public_75_84` 5-3 (+20.9%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | UNI@BEL | Belmont Bruins -6.5 (-110) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, with_public_50_59, money_level, pin_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | IONA@MRMK | Iona Gaels +3.5 (-106) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, with_public_50_59, follow_move, pin_move | yes |
| TRIAL | 2026-12-30T00:00 | QUIN@RID | Quinnipiac Bobcats -6.5 (-114) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, with_public_50_59, pin_value, money_level, follow_move, pin_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Marist Red Foxes -2.5 (-108) | `pin_holding` 4-2 (+26.3%) | fade_public_50_59, follow_move, pin_move | yes |
| TRIAL | 2026-12-30T00:00 | SIE@FAIR | Fairfield Stags +3.5 (-108) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, fade_public_50_59, pin_move | yes |
| TRIAL | 2026-12-30T00:00 | NORF@TENN | Norfolk State Spartans +29.5 (-105) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, fade_public_50_59, follow_move, pin_move, money_delta | yes |
| TRIAL | 2026-12-30T00:00 | MVSU@BAY | Mississippi Valley State Delta Devils +36.5 (-110) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, with_public_50_59, pin_value, follow_move, pin_move, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | ILST@EVAN | Evansville Purple Aces +6.5 (-110) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, with_public_65_74, public_65, money_level, pin_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | ALCN@VAN | Alcorn State Braves +49.5 (-110) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, fade_public_50_59, pin_value, follow_move, pin_move, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | LSUNO@KU | New Orleans Privateers +37.5 (-110) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, public_75, with_public_85_100, public_65, pin_value, money_level, pin_move | yes |
| TRIAL | 2026-12-30T01:30 | SDAK@IOWA | South Dakota Coyotes +21.5 (-110) | `pin_holding` 4-2 (+26.3%) | public_75, with_public_85_100, public_65, money_level, follow_move, pin_move | yes |
| TRIAL | 2026-12-30T02:00 | PAC@USU | Pacific Tigers +21.5 (-102) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, public_75, with_public_85_100, public_65, pin_move | yes |
| TRIAL | 2026-12-30T02:00 | VALP@BRAD | Valparaiso Beacons -6.5 (-104) | `pin_holding` 4-2 (+26.3%) | follow_move, pin_move | yes |
| TRIAL | 2026-12-30T03:00 | AFA@UTAH | Air Force Falcons +11.5 (-114) | `pin_holding` 4-2 (+26.3%) | pin_holding+good_number, with_public_50_59, money_level, pin_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | DRKE@INST | Over 142.5 (-106) | `pin_holding` 5-4 (+7.0%) | with_public_85_100, public_75, public_65, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Over 128.5 (-110) | `pin_holding` 5-4 (+7.0%) | pin_holding+good_number, with_public_85_100, public_75, public_65, pin_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Over 153.5 (-110) | `pin_holding` 5-4 (+7.0%) | with_public_50_59, pin_move, follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T03:00 | YALE@SF | Over 135.5 (-110) | `pin_holding` 5-4 (+7.0%) | pin_holding+good_number, with_public_85_100, public_75, public_65, pin_move, follow_move, money_level | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Seattle Redhawks +27.5 (-110) | `fade_public_50_59` 6-5 (+4.4%) | money_delta | yes |
| TRIAL | 2026-12-30T00:00 | UNI@BEL | Northern Iowa Panthers +6.5 (-110) | `fade_public_50_59` 6-5 (+4.4%) | money_delta | yes |
| TRIAL | 2026-12-30T00:00 | IONA@MRMK | Merrimack Warriors -3.5 (-114) | `fade_public_50_59` 6-5 (+4.4%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | QUIN@RID | Rider Broncs +6.5 (-106) | `fade_public_50_59` 6-5 (+4.4%) | money_delta | yes |
| TRIAL | 2026-12-30T00:00 | MVSU@BAY | Baylor Bears -36.5 (-110) | `fade_public_50_59` 6-5 (+4.4%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:30 | NWST@SFA | Northwestern State Demons +7.5 (-102) | `fade_public_50_59` 6-5 (+4.4%) | money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | AFA@UTAH | Utah Utes -11.5 (-106) | `fade_public_50_59` 6-5 (+4.4%) | follow_move | yes |
| TRIAL | 2026-12-30T03:00 | PEPP@LMU | Loyola Marymount Lions +2.5 (-105) | `fade_public_50_59` 6-5 (+4.4%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Illinois Fighting Illini ML -20000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | DRKE@INST | Drake Bulldogs ML -176 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T00:00 | IONA@MRMK | Merrimack Warriors ML -166 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T00:00 | UNF@UGA | Georgia Bulldogs ML -20000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | FDU@VILL | Villanova Wildcats ML -20000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Miami (FL) Hurricanes ML -450 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, money_moving | yes |
| TRIAL | 2026-12-30T01:00 | NEOM@KSU | Kansas State Wildcats ML -3000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | TCU Horned Frogs ML -8000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | Minnesota Golden Gophers ML -7000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | DEN@COLO | Colorado Buffaloes ML -1250 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | Murray State Racers ML -780 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | ILST@EVAN | Illinois State Redbirds ML -265 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move, consensus_gap | yes |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Michigan State Spartans ML -10000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | CHS@NW | Northwestern Wildcats ML -2000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Arkansas Razorbacks ML -10000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:30 | SDAK@IOWA | Iowa Hawkeyes ML -7000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T02:00 | SIU@ASU | Arizona State Sun Devils ML -3000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T02:00 | PAC@USU | Utah State Aggies ML -8000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | UC Irvine Anteaters ML -650 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Boise State Broncos ML -4000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move, consensus_gap | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | UCLA Bruins ML -500 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, money_moving | yes |
| TRIAL | 2026-12-30T03:00 | SDST@NEV | Nevada Wolf Pack ML -2800 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | AFA@UTAH | Utah Utes ML -690 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T03:00 | PRIN@SMC | Saint Mary's Gaels ML -1400 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T03:00 | SAM@ALA | Alabama Crimson Tide ML -20000 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T03:00 | YALE@SF | San Francisco Dons ML -240 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2026-12-30T18:00 | CHAT@WCU | Western Carolina Catamounts ML -150 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, follow_move, consensus_gap, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T19:00 | BU@L-MD | Boston University Terriers ML -650 | `with_public_85_100` 9-1 (-1.2%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | SIE@FAIR | Siena Saints ML -166 | `public_75` 9-1 (-1.2%) | public_65, with_public_75_84, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | PEPP@LMU | Loyola Marymount Lions ML +125 | `auto_consensus_gap+fade60+fd_ok` 0-0 | fade_public_75_84, consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | QUIN@RID | Rider Broncs ML +230 | `auto_consensus_gap+fade60+pin_hold` 0-0 | fade_public_85_100, consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | Under 152.5 (-105) | `fade_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-30T01:30 | MORG@AUB | Over 155.5 (-106) | `fade_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-30T03:00 | SDST@NEV | Under 148.5 (-105) | `fade_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Mount St. Mary's Mountaineers ML +114 | `fade_public_65_74` 0-0 | money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | DEN@COLO | Colorado Buffaloes -13.5 (-120) | `with_public_75_84` 0-0 | public_75, public_65, pin_value, consensus_gap | yes |
| TRIAL | 2026-12-30T03:00 | PRIN@SMC | Saint Mary's Gaels -14.5 (-110) | `with_public_75_84` 0-0 | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | Over 152.5 (-115) | `with_public_50_59` 0-0 | sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T01:30 | MORG@AUB | Under 155.5 (-114) | `with_public_50_59` 0-0 | sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T02:00 | PAC@USU | Under 155.5 (-110) | `with_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-30T03:00 | PRIN@SMC | Under 153.5 (-110) | `with_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-30T00:00 | IONA@MRMK | Over 126.5 (-114) | `with_public_85_100` 3-3 (-5.2%) | public_75, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T00:00 | QUIN@RID | Over 141.5 (-110) | `with_public_85_100` 3-3 (-5.2%) | public_75, public_65 | yes |
| TRIAL | 2026-12-30T00:30 | NWST@SFA | Over 138.5 (-110) | `with_public_85_100` 3-3 (-5.2%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | DEN@COLO | Over 145.5 (-115) | `with_public_85_100` 3-3 (-5.2%) | public_75, public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Over 144.5 (-110) | `with_public_85_100` 3-3 (-5.2%) | public_75, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Under 144.5 (-110) | `fade_public_85_100` 3-3 (-5.2%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | YALE@SF | Under 135.5 (-110) | `fade_public_85_100` 3-3 (-5.2%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Illinois Fighting Illini -27.5 (-110) | `with_public_50_59` 5-6 (-14.8%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | MRST@MSM | Mount St. Mary's Mountaineers +2.5 (-112) | `with_public_50_59` 5-6 (-14.8%) | mined_sharp_steady_low_total, pin_value, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | SIE@FAIR | Siena Saints -3.5 (-112) | `with_public_50_59` 5-6 (-14.8%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:00 | NORF@TENN | Tennessee Volunteers -29.5 (-115) | `with_public_50_59` 5-6 (-14.8%) | mined_sharp_steady_low_total, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T00:30 | NWST@SFA | Stephen F. Austin Lumberjacks -7.5 (-120) | `with_public_50_59` 5-6 (-14.8%) | pin_value, follow_move, pin_move | yes |
| TRIAL | 2026-12-30T01:00 | ALCN@VAN | Vanderbilt Commodores -49.5 (-110) | `with_public_50_59` 5-6 (-14.8%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T03:00 | PEPP@LMU | Pepperdine Waves -2.5 (-115) | `with_public_50_59` 5-6 (-14.8%) | follow_move, pin_move | yes |
| TRIAL | 2026-12-30T00:00 | DRKE@INST | Drake Bulldogs -4.5 (-102) | `with_public_65_74` 1-2 (-36.4%) | public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | Miami (FL) Hurricanes -8.5 (-120) | `with_public_65_74` 1-2 (-36.4%) | public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | NEOM@KSU | Kansas State Wildcats -18.5 (-110) | `with_public_65_74` 1-2 (-36.4%) | public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | Murray State Racers -11.5 (-120) | `with_public_65_74` 1-2 (-36.4%) | public_65, money_level, consensus_gap, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T01:00 | CHS@NW | Northwestern Wildcats -15.5 (-110) | `with_public_65_74` 1-2 (-36.4%) | public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | UC Irvine Anteaters -10.5 (-120) | `with_public_65_74` 1-2 (-36.4%) | public_65, consensus_gap | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | UCLA Bruins -9.5 (-115) | `with_public_65_74` 1-2 (-36.4%) | public_65 | yes |
| TRIAL | 2026-12-30T00:00 | UNF@UGA | North Florida Ospreys +25.5 (-112) | `with_public_60_64` 0-1 (-100.0%) | - | yes |
| TRIAL | 2026-12-30T00:00 | FDU@VILL | Fairleigh Dickinson Knights +27.5 (-110) | `with_public_60_64` 0-1 (-100.0%) | pin_value | yes |
| TRIAL | 2026-12-30T03:00 | SDST@NEV | Nevada Wolf Pack -17.5 (-110) | `with_public_60_64` 0-1 (-100.0%) | follow_move | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | Over 148.5 (-110) | `with_public_65_74` 0-1 (-100.0%) | public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | ALCN@VAN | Under 166.5 (-105) | `with_public_65_74` 0-1 (-100.0%) | public_65 | yes |
| TRIAL | 2026-12-30T03:00 | AFA@UTAH | Under 162.5 (-110) | `with_public_65_74` 0-1 (-100.0%) | public_65, follow_move, money_level | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Under 168.5 (-105) | `with_public_60_64` 0-1 (-100.0%) | follow_move | yes |
| TRIAL | 2026-12-30T01:00 | PV@TXAM | Under 163.5 (-110) | `with_public_60_64` 0-1 (-100.0%) | - | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | Oral Roberts Golden Eagles +23.5 (-110) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | UTSA Roadrunners +21.5 (-102) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Pennsylvania Quakers +24.5 (-110) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65 | yes |
| TRIAL | 2026-12-30T01:00 | ETAM@TEX | East Texas A&M Lions +36.5 (-106) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Texas Rio Grande Valley Vaqueros +23.5 (-102) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | PV@TXAM | Prairie View A&M Panthers +36.5 (-115) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UNH@ISU | New Hampshire Wildcats +36.5 (-110) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:30 | MORG@AUB | Morgan State Bears +41.5 (-112) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, pin_value, consensus_gap | yes |
| TRIAL | 2026-12-30T02:00 | SIU@ASU | Southern Illinois Salukis +17.5 (-102) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, money_level | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Lamar Cardinals +19.5 (-110) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, money_level | yes |
| TRIAL | 2026-12-30T03:00 | SAM@ALA | Samford Bulldogs +25.5 (-110) | `public_75` 0-1 (-100.0%) | with_public_85_100, public_65, money_level, follow_move | yes |
| TRIAL | 2026-12-30T01:00 | NCST@MIA | North Carolina State Wolfpack ML +340 | `justin_quiet_money` 1-4 (-35.0%) | justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, rlm_ratio, consensus_gap, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:30 | SDAK@IOWA | South Dakota Coyotes ML +2000 | `justin_quiet_money` 1-4 (-35.0%) | justin_fade+line, fade_public_85_100, money_delta, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | Fresno State Bulldogs ML +480 | `justin_quiet_money` 1-4 (-35.0%) | justin_fade+line, fade_public_85_100, money_delta, follow_move, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | NORF@TENN | Over 139.5 (-110) | `public_75` 6-8 (-18.7%) | with_public_75_84, public_65, money_level | yes |
| TRIAL | 2026-12-30T01:00 | NEOM@KSU | Over 147.5 (-115) | `public_75` 6-8 (-18.7%) | with_public_75_84, public_65, money_level | yes |
| TRIAL | 2026-12-30T02:00 | SIU@ASU | Over 147.5 (-115) | `public_75` 6-8 (-18.7%) | with_public_75_84, public_65, money_level | yes |
| TRIAL | 2026-12-30T02:00 | FRES@UCI | Over 147.5 (-115) | `public_75` 6-8 (-18.7%) | with_public_75_84, public_65, money_level | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Under 168.5 (-105) | `public_75` 6-8 (-18.7%) | with_public_75_84, public_65, follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T03:00 | SDSU@UCLA | Over 147.5 (-110) | `public_75` 6-8 (-18.7%) | with_public_75_84, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T00:00 | UNI@BEL | Northern Iowa Panthers ML +220 | `justin_fade+line` 1-5 (-45.8%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | ORU@TCU | Oral Roberts Golden Eagles ML +2200 | `justin_fade+line` 1-5 (-45.8%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UTSA@MINN | UTSA Roadrunners ML +2000 | `justin_fade+line` 1-5 (-45.8%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UIC@MURR | UIC Flames ML +550 | `justin_fade+line` 1-5 (-45.8%) | fade_public_85_100, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | PRIN@SMC | Princeton Tigers ML +810 | `justin_fade+line` 1-5 (-45.8%) | fade_public_85_100, follow_move, rlm_quiet, consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | SEA@ILL | Seattle Redhawks ML +3500 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | UNF@UGA | North Florida Ospreys ML +2400 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:00 | FDU@VILL | Fairleigh Dickinson Knights ML +3500 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T00:30 | NWST@SFA | Northwestern State Demons ML +270 | `fade_public_85_100` 1-9 (-67.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | NEOM@KSU | Omaha Mavericks ML +1280 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | PENN@MSU | Pennsylvania Quakers ML +2400 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T01:00 | UTRGV@ARK | Texas Rio Grande Valley Vaqueros ML +2200 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | PAC@USU | Pacific Tigers ML +2000 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | VALP@BRAD | Bradley Braves ML +205 | `fade_public_85_100` 1-9 (-67.5%) | money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T02:00 | LAM@BSU | Lamar Cardinals ML +1400 | `fade_public_85_100` 1-9 (-67.5%) | money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | SDST@NEV | South Dakota State Jackrabbits ML +1160 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T03:00 | SAM@ALA | Samford Bulldogs ML +2400 | `fade_public_85_100` 1-9 (-67.5%) | consensus_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T18:00 | CHAT@WCU | Chattanooga Mocs ML +126 | `fade_public_85_100` 1-9 (-67.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T19:00 | BU@L-MD | Loyola (MD) Greyhounds ML +470 | `fade_public_85_100` 1-9 (-67.5%) | fade_public_65 | yes |
| BENCH | 2026-12-30T02:00 | VALP@BRAD | Bradley Braves +6.5 (-118) | `pin_value` 314-279 (-1.0%) | - | yes |
| BENCH | 2026-12-30T03:00 | YALE@SF | San Francisco Dons -5.5 (-120) | `pin_value` 314-279 (-1.0%) | - | yes |
| BENCH | 2026-12-30T19:00 | STAN@ND | Under 140.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-30T19:00 | ARMY@HC | Over 142.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-30T19:00 | NHC@NEB | Over 139.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-30T21:00 | HALL@DEP | Over 130.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-30T21:00 | ORE@OSU | Over 158.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-30T23:00 | SJU@PROV | Under 152.5 (-105) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-30T23:00 | NIU@YSU | Over 143.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-31T00:00 | URI@JOES | Under 142.5 (-110) | `follow_move` 582-550 (-1.7%) | - | yes |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | Under 160.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-31T00:00 | COLG@BUCK | Over 138.5 (-115) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | Over 141.5 (-110) | `follow_move` 582-550 (-1.7%) | - | yes |
| BENCH | 2026-12-31T01:00 | XAV@GTWN | Under 158.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-31T01:00 | VCU@SBON | Over 145.5 (-110) | `follow_move` 582-550 (-1.7%) | - |  |
| BENCH | 2026-12-31T01:00 | STET@UALR | Over 158.5 (-110) | `follow_move` 582-550 (-1.7%) | - | yes |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | Under 138.5 (-105) | `follow_move` 582-550 (-1.7%) | - | yes |
| BENCH | 2026-12-30T03:00 | YALE@SF | Yale Bulldogs +5.5 (-102) | `follow_move` 472-453 (-2.1%) | - | yes |
| BENCH | 2026-12-30T17:00 | TOL@MICH | Michigan Wolverines -23.5 (-110) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-30T19:00 | ARMY@HC | Army Black Knights -3.5 (-110) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-30T21:00 | CAL@UNC | North Carolina Tar Heels -5.5 (-105) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-30T21:00 | HALL@DEP | DePaul Blue Demons -4.5 (-110) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-30T21:00 | ORE@OSU | Oregon Ducks +9.5 (-110) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-30T23:00 | SJU@PROV | St. John's Red Storm -4.5 (-102) | `follow_move` 472-453 (-2.1%) | - | yes |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Saint Louis Billikens -6.5 (-102) | `follow_move` 472-453 (-2.1%) | - | yes |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | IU Indianapolis Jaguars +1.5 (-102) | `follow_move` 472-453 (-2.1%) | - | yes |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Duke Blue Devils -20.5 (-102) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave +4.5 (-102) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies +6.5 (-105) | `follow_move` 472-453 (-2.1%) | - |  |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | Lindenwood Lions +5.5 (-102) | `follow_move` 472-453 (-2.1%) | - | yes |
| BENCH | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles +10.5 (-102) | `follow_move` 472-453 (-2.1%) | - | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates +18.5 (-102) | `follow_move` 472-453 (-2.1%) | - | yes |
| BENCH | 2026-12-30T18:00 | CHAT@WCU | Western Carolina Catamounts -2.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-30T19:00 | BU@L-MD | Loyola (MD) Greyhounds +11.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-30T19:00 | NHC@NEB | Nebraska Cornhuskers -37.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-30T21:00 | LAF@NAVY | Lafayette Leopards +1.5 (-122) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-30T23:00 | SJU@PROV | Providence Friars +4.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - | yes |
| BENCH | 2026-12-30T23:00 | USC@PUR | Purdue Boilermakers -1.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-30T23:00 | FUR@VMI | VMI Keydets +7.5 (-110) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-31T00:00 | URI@JOES | Saint Joseph's (PA) Hawks -5.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Fordham Rams +6.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - | yes |
| BENCH | 2026-12-31T00:00 | RMU@PFW | Robert Morris Colonials +2.5 (-110) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | Northern Kentucky Norse -1.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - | yes |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | UNC Greensboro Spartans -6.5 (-110) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-31T01:00 | USF@TLSA | Tulsa Golden Hurricane -3.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - |  |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars -5.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - | yes |
| BENCH | 2026-12-31T02:00 | MORE@UTM | Tennessee-Martin Skyhawks -10.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers -18.5 (-120) | `consensus_gap` 110-102 (-3.4%) | - | yes |
| BENCH | 2026-12-30T17:00 | TOL@MICH | Michigan Wolverines ML -10000 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-30T19:00 | ARMY@HC | Army Black Knights ML -160 | `follow_move` 551-561 (-7.9%) | consensus_gap |  |
| BENCH | 2026-12-30T21:00 | HALL@DEP | DePaul Blue Demons ML -188 | `follow_move` 551-561 (-7.9%) | - |  |
| BENCH | 2026-12-30T21:00 | LAF@NAVY | Lafayette Leopards ML -108 | `follow_move` 551-561 (-7.9%) | consensus_gap |  |
| BENCH | 2026-12-30T21:30 | AMER@LEH | Lehigh Mountain Hawks ML +125 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-30T23:00 | USC@PUR | Purdue Boilermakers ML -132 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-30T23:00 | TNTC@WOF | Wofford Terriers ML +340 | `follow_move` 551-561 (-7.9%) | consensus_gap |  |
| BENCH | 2026-12-30T23:00 | NIU@YSU | Youngstown State Penguins ML -106 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | URI@JOES | Rhode Island Rams ML +198 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | RMU@PFW | Purdue Fort Wayne Mastodons ML -137 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | IU Indianapolis Jaguars ML +108 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | COLG@BUCK | Bucknell Bison ML +126 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | The Citadel Bulldogs ML +215 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | GB@OAK | Oakland Golden Grizzlies ML -142 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | RICH@GMU | George Mason Patriots ML -385 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave ML +172 | `follow_move` 551-561 (-7.9%) | - | yes |
| BENCH | 2026-12-31T01:00 | XAV@GTWN | Xavier Musketeers ML -138 | `follow_move` 551-561 (-7.9%) | consensus_gap |  |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars ML -240 | `follow_move` 551-561 (-7.9%) | consensus_gap |  |
| BENCH | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles ML +470 | `follow_move` 551-561 (-7.9%) | - |  |
| BENCH | 2026-12-30T17:00 | TOL@MICH | Toledo Rockets ML +2400 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-30T19:00 | STAN@ND | Notre Dame Fighting Irish ML -220 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-30T19:00 | TEM@RICE | Temple Owls ML -122 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-30T21:00 | CAL@UNC | North Carolina Tar Heels ML -215 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-30T21:30 | AMER@LEH | American Eagles ML -150 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-30T23:00 | SJU@PROV | Providence Friars ML +146 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-30T23:00 | USC@PUR | USC Trojans ML +110 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-30T23:00 | NIU@YSU | Northern Illinois Huskies ML -113 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | URI@JOES | Saint Joseph's (PA) Hawks ML -240 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | DAV@DUQ | Davidson Wildcats ML -150 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Fordham Rams ML +205 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T00:00 | MILW@DET | Milwaukee Panthers ML -166 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T00:00 | RMU@PFW | Robert Morris Colonials ML +114 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | Northern Kentucky Norse ML -130 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | COLG@BUCK | Colgate Raiders ML -150 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | UNC Greensboro Spartans ML -265 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | GB@OAK | Green Bay Phoenix ML +120 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:00 | RICH@GMU | Richmond Spiders ML +290 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T00:30 | TULN@UAB | UAB Blazers ML -210 | `consensus_gap` 326-267 (-11.9%) | - | yes |
| BENCH | 2026-12-31T01:00 | LOU@VT | Louisville Cardinals ML -118 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T01:00 | CSU@WIS | Colorado State Rams ML +360 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies ML +240 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T01:00 | GW@L-IL | George Washington Colonials ML -160 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T01:00 | USF@TLSA | South Florida Bulls ML +146 | `consensus_gap` 326-267 (-11.9%) | - |  |
| BENCH | 2026-12-31T01:00 | STET@UALR | Little Rock Trojans ML -300 | `consensus_gap` 326-267 (-11.9%) | - |  |

## What the search added this run

No search this run (trial slots or weekly quota full).
