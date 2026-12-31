# CBB methods, ranked

Generated 2026-12-31 23:54 UTC by `methods.py` from 2147 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (24)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 61-102 (+19.8%) | +1.0u | 81-143 (-2.0%) | 11-22 (-3.7%) | 10-18 (-2.5%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 94-65 (+13.6%) | +5.1u | 158-159 (-4.3%) | 13-10 (+8.7%) | 13-8 (+19.4%) | 2026-12-03 |
| 3 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 61-41 (+14.0%) | +6.6u | 25-24 (-2.5%) | 9-8 (+0.5%) | 9-5 (+22.3%) | 2026-11-21 |
| 4 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 21-12 (+21.3%) | +3.0u | 193-178 (-0.5%) | 22-15 (+14.1%) | 18-11 (+18.9%) | 2026-12-27 |
| 5 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 29-18 (+17.0%) | +4.6u | 365-372 (-5.7%) | 31-27 (+1.4%) | 27-19 (+11.2%) | 2026-12-27 |
| 6 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 143-108 (+9.4%) | +6.8u | 77-66 (+3.2%) | 9-8 (+1.3%) | 8-5 (+17.8%) | 2026-11-21 |
| 7 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 34-24 (+11.6%) | +1.0u | 456-476 (-6.4%) | 36-31 (+2.6%) | 31-25 (+5.3%) | 2026-12-27 |
| 8 | moneyline | `pin_move` | Pinnacle moved this way | 268-279 (+6.5%) | +6.8u | 104-106 (+1.8%) | 29-26 (+15.6%) | 25-23 (+11.8%) | 2026-11-21 |
| 9 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 23-16 (+13.2%) | +5.0u | 386-360 (-0.9%) | 31-28 (+0.6%) | 23-20 (+2.8%) | 2026-12-27 |
| 10 | spread | `fade_public_65` | 65%+ of tickets on the other side | 105-87 (+4.6%) | -0.7u COOLING | 284-254 (+1.0%) | 43-39 (+0.3%) | 35-25 (+11.6%) | 2026-12-13 |
| 11 | total | `consensus_gap` | FanDuel better than the other books | 175-143 (+4.1%) | -1.2u COOLING | 107-102 (-3.3%) | 42-43 (-6.4%) | 15-14 (-2.5%) | 2026-11-21 |
| 12 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 18-13 (+10.8%) | -0.7u COOLING | 224-226 (-4.8%) | 30-30 (-3.9%) | 18-14 (+8.2%) | 2026-12-27 |
| 13 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 35-28 (+6.2%) | +6.6u | 501-457 (-0.1%) | 36-30 (+4.1%) | 34-26 (+8.4%) | 2026-12-27 |
| 14 | total | `pin_value` | FanDuel's number better than Pinnacle's | 400-338 (+2.8%) | -1.2u COOLING | 181-161 (+0.5%) | 39-45 (-12.0%) | 42-28 (+13.9%) | 2026-11-21 |
| 15 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 216-187 (+2.8%) | +4.9u | 122-104 (+3.4%) | 21-24 (-10.9%) | 16-13 (+5.6%) | 2026-11-21 |
| 16 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 20-16 (+7.2%) | +1.2u | 292-307 (-6.3%) | 35-29 (+4.8%) | 24-20 (+5.5%) | 2026-12-27 |
| 17 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 27-22 (+5.0%) | +0.8u | 392-339 (+2.2%) | 36-24 (+14.3%) | 28-18 (+16.2%) | 2026-12-27 |
| 18 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 23-20 (+4.8%) | +6.2u | 266-297 (+2.8%) | 29-26 (+15.6%) | 21-18 (+8.2%) | 2026-12-27 |
| 19 | total | `money_delta` | big money swing this way | 279-251 (+0.9%) | -0.9u COOLING | 147-135 (-0.2%) | 39-38 (-2.9%) | 26-24 (-0.3%) | 2026-11-21 |
| 20 | spread | `old_strong` | 3 of the 5 original signals | 60-53 (+1.7%) | +6.7u | 77-78 (-4.3%) | 9-7 (+7.7%) | 9-4 (+33.1%) | 2026-12-03 |
| 21 | total | `pin_move` | Pinnacle moved this way | 445-403 (+0.2%) | +6.6u | 202-195 (-2.7%) | 39-33 (+3.4%) | 40-30 (+9.2%) | 2026-11-21 |
| 22 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 21-18 (+3.2%) | +3.0u | 365-375 (-5.2%) | 32-40 (-14.6%) | 24-23 (-1.9%) | 2026-12-27 |
| 23 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 342-297 (+0.0%) | -3.2u COOLING | 163-150 (-2.5%) | 39-36 (-2.9%) | 33-19 (+18.8%) | 2026-11-21 |
| 24 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 10-21 (+3.3%) | +8.8u | 149-344 (-8.4%) | 14-29 (+9.6%) | 10-19 (+20.3%) | 2026-12-27 |

## TRIAL (38)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 25 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 13-4 (+45.6%) | +7.7u | 123-100 (+5.6%) | 12-5 (+35.5%) | 12-4 (+44.4%) | 2026-12-27 |
| 26 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 13-8 (+25.0%) | +4.4u | 138-133 (+4.1%) | 22-18 (+14.0%) | 14-10 (+5.2%) | 2026-12-27 |
| 27 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 13-7 (+24.8%) | +5.0u | 218-193 (+1.7%) | 11-10 (+0.4%) | 10-7 (+12.8%) | 2026-12-27 |
| 28 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 4-0 (+86.9%) | +3.5u | 32-33 (-8.7%) | 4-2 (+25.1%) | 3-1 (+40.4%) | 2026-12-27 |
| 29 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 11-7 (+18.9%) | +3.4u | 128-113 (+2.3%) | 17-15 (+2.7%) | 12-9 (+9.7%) | 2026-12-27 |
| 30 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 7-2 (+31.2%) | +2.8u | 99-80 (-4.6%) | 8-4 (+12.9%) | 6-2 (+29.8%) | 2026-12-27 |
| 31 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 5-2 (+35.8%) | +2.5u | 74-40 (+24.2%) | 12-10 (+3.6%) | 4-2 (+26.0%) | 2026-12-28 |
| 32 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 9-12 (+11.7%) | +3.5u | 99-157 (+21.0%) | 11-15 (+20.8%) | 10-13 (+18.7%) | 2026-12-27 |
| 33 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-6 (+12.4%) | +1.9u | 35-14 (+36.7%) | 16-14 (+0.5%) | 9-8 (+0.3%) | 2026-12-27 |
| 34 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 4-2 (+29.3%) | +1.8u | 66-73 (-8.9%) | 5-2 (+38.7%) | 5-2 (+38.7%) | 2026-12-27 |
| 35 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 8-6 (+10.9%) | +1.5u | 142-146 (-5.3%) | 11-9 (+5.9%) | 9-6 (+16.5%) | 2026-12-27 |
| 36 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 7-5 (+11.4%) | +1.4u | 92-79 (+2.9%) | 14-16 (-10.4%) | 5-6 (-12.8%) | 2026-12-27 |
| 37 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 7-5 (+10.7%) | +1.3u | 98-54 (+22.8%) | 2-6 (-52.2%) | 2-4 (-36.3%) | 2026-12-28 |
| 38 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 4-3 (+16.9%) | +1.2u | 38-35 (+5.0%) | 7-3 (+41.8%) | 5-1 (+71.7%) | 2026-12-27 |
| 39 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 6-9 (+6.4%) | +1.0u | 82-140 (+15.9%) | 7-12 (+11.4%) | 6-6 (+43.8%) | 2026-12-27 |
| 40 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 13-11 (+3.4%) | -0.9u | 173-137 (+6.6%) | 17-17 (-4.4%) | 11-8 (+10.9%) | 2026-12-27 |
| 41 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+98.0%) | +1.0u | 13-20 (-21.0%) | 4-4 (-1.6%) | 0-2 (-100.0%) | 2026-12-27 |
| 42 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 9-8 (+2.5%) | +0.4u | 148-170 (-10.9%) | 22-19 (+3.0%) | 6-9 (-23.3%) | 2026-12-27 |
| 43 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 7-6 (+3.5%) | +0.5u | 96-76 (+7.1%) | 17-13 (+7.7%) | 8-3 (+39.0%) | 2026-12-27 |
| 44 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 4-4 (-3.1%) | -0.2u | 71-55 (+8.5%) | 5-6 (-12.2%) | 4-3 (+9.6%) | 2026-12-27 |
| 45 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 11-11 (-4.2%) | -0.8u | 181-175 (-2.5%) | 25-33 (-17.2%) | 11-13 (-11.8%) | 2026-12-27 |
| 49 | total | `with_public_65_74` | 65-74% of tickets on this side | 11-11 (-5.8%) | -1.1u | 175-181 (-6.3%) | 33-25 (+8.1%) | 13-11 (+2.9%) | 2026-12-27 |
| 50 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 2-3 (-11.0%) | -0.6u | 44-94 (+30.4%) | 10-10 (+53.2%) | 3-6 (-4.7%) | 2026-12-27 |
| 51 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 2-3 (-11.0%) | -0.6u | 44-109 (+28.0%) | 10-11 (+42.4%) | 1-5 (-52.0%) | 2026-12-27 |
| 52 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 6-12 (-11.3%) | -2.0u | 70-128 (+13.5%) | 10-14 (+22.2%) | 6-11 (-6.9%) | 2026-12-27 |
| 53 | spread | `with_public_60_64` | 60-64% of tickets on this side | 8-9 (-12.1%) | -2.1u | 170-148 (+1.6%) | 19-22 (-12.0%) | 9-6 (+13.8%) | 2026-12-27 |
| 54 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 1-2 (-34.9%) | -1.1u | 36-30 (+5.3%) | 2-4 (-36.9%) | 2-2 (-5.4%) | 2026-12-27 |
| 55 | spread | `with_public_75_84` | 75-84% of tickets on this side | 6-7 (-14.2%) | -1.9u | 76-96 (-16.4%) | 13-17 (-17.8%) | 3-8 (-48.9%) | 2026-12-27 |
| 56 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 20-13 (+11.8%) | 4-4 (-8.5%) | 2-0 (+72.7%) | 2026-12-27 |
| 57 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 2-4 (-24.7%) | -1.5u | 26-81 (+33.0%) | 1-6 (+5.7%) | 0-4 (-100.0%) | 2026-12-27 |
| 58 | total | `with_public_50_59` | 50-59% of tickets on this side | 11-13 (-12.8%) | -1.0u | 137-173 (-15.7%) | 17-17 (-4.4%) | 8-11 (-19.8%) | 2026-12-27 |
| 59 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 3-4 (-24.3%) | -1.7u | 35-38 (-12.4%) | 3-7 (-44.0%) | 1-5 (-69.2%) | 2026-12-27 |
| 60 | total | `with_public_60_64` | 60-64% of tickets on this side | 5-7 (-20.4%) | -2.5u | 79-92 (-12.0%) | 16-14 (+1.7%) | 6-5 (+3.1%) | 2026-12-27 |
| 61 | spread | `with_public_85_100` | 85-100% of tickets on this side | 6-9 (-22.9%) | -3.4u | 14-35 (-45.3%) | 14-16 (-11.3%) | 8-9 (-9.7%) | 2026-12-27 |
| 62 | spread | `public_75` | 75%+ of tickets on this side | 12-16 (-18.8%) | -3.0u | 90-131 (-22.8%) | 21-24 (-11.6%) | 11-17 (-25.1%) | 2026-12-27 |
| 63 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 4-7 (-32.1%) | -3.5u | 84-50 (+18.6%) | 3-7 (-43.6%) | 4-5 (-15.7%) | 2026-12-28 |
| 64 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 2-7 (-52.8%) | -4.8u | 80-99 (+0.3%) | 4-8 (-29.7%) | 2-6 (-46.9%) | 2026-12-27 |
| 65 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-4 (-100.0%) | -4.0u | 33-32 (+0.0%) | 2-4 (-37.6%) | 1-3 (-52.9%) | 2026-12-27 |

## BENCH (40)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 66 | total | `follow_move` | FanDuel moved this way | 638-591 (-0.8%) | +4.8u | 301-305 (-5.0%) | 67-57 (+3.3%) | 63-47 (+9.7%) | 2026-11-21 |
| 67 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 77-71 (-0.6%) | +4.9u | 42-44 (-6.8%) | 13-12 (-0.6%) | 12-7 (+20.4%) | 2026-11-21 |
| 68 | spread | `follow_move` | FanDuel moved this way | 519-491 (-1.4%) | +8.9u | 250-266 (-7.5%) | 59-50 (+4.6%) | 51-43 (+4.4%) | 2026-11-21 |
| 69 | spread | `money_level` | majority of the money | 674-628 (-1.6%) | -4.7u | 320-335 (-7.1%) | 63-60 (-3.2%) | 62-61 (-4.1%) | 2026-11-21 |
| 70 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 263-251 (-1.6%) | +3.2u | 88-108 (-14.0%) | 37-30 (+5.8%) | 25-21 (+5.1%) | 2026-11-21 |
| 71 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 134-129 (-1.6%) | +3.3u | 47-47 (-3.7%) | 21-16 (+9.8%) | 15-9 (+20.1%) | 2026-11-21 |
| 72 | spread | `pin_move` | Pinnacle moved this way | 418-396 (-1.8%) | +1.1u | 195-216 (-9.3%) | 38-33 (+2.3%) | 38-32 (+3.7%) | 2026-11-21 |
| 73 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 29-72 (-1.2%) | -6.6u | 18-55 (+13.5%) | 4-9 (-4.1%) | 1-6 (-74.0%) | 2026-11-21 |
| 74 | total | `with_public_75_84` | 75-84% of tickets on this side | 19-17 (-0.1%) | +4.6u | 207-209 (-5.5%) | 31-31 (-5.1%) | 17-13 (+7.2%) | 2026-12-27 |
| 75 | spread | `consensus_gap` | FanDuel better than the other books | 119-108 (-2.5%) | +0.3u | 86-75 (-1.0%) | 37-35 (-5.0%) | 16-8 (+24.1%) | 2026-11-21 |
| 76 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 16-33 (-1.6%) | +10.2u | 193-473 (-8.8%) | 19-43 (-13.7%) | 16-33 (-11.0%) | 2026-12-27 |
| 77 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 27-26 (-2.2%) | -2.6u | 390-395 (-5.0%) | 35-25 (+12.3%) | 31-19 (+19.3%) | 2026-12-27 |
| 78 | moneyline | `public_75` | 75%+ of tickets on this side | 81-24 (-3.2%) | -3.1u | 1203-396 (-4.0%) | 82-25 (-3.6%) | 81-24 (-3.0%) | 2026-12-27 |
| 79 | moneyline | `public_65` | 65%+ of tickets on this side | 84-28 (-4.5%) | -3.1u | 1238-434 (-4.4%) | 85-29 (-4.6%) | 82-29 (-6.6%) | 2026-12-27 |
| 80 | spread | `money_moving` | money shifting this way | 641-640 (-4.8%) | +1.2u | 326-321 (-4.2%) | 61-63 (-6.7%) | 67-56 (+3.8%) | 2026-11-21 |
| 81 | spread | `money_delta` | big money swing this way | 213-214 (-4.9%) | -4.5u | 125-128 (-5.6%) | 31-31 (-4.4%) | 30-20 (+15.0%) | 2026-11-21 |
| 82 | total | `fade_public_65` | 65%+ of tickets on the other side | 217-221 (-4.9%) | +1.2u | 587-584 (-3.8%) | 58-67 (-11.0%) | 48-53 (-8.6%) | 2026-12-13 |
| 83 | total | `sharp_gap` | money % above ticket % | 679-690 (-5.2%) | -3.0u | 328-345 (-6.8%) | 61-71 (-11.9%) | 66-63 (-2.2%) | 2026-11-21 |
| 84 | spread | `sharp_gap` | money % above ticket % | 637-644 (-5.4%) | +1.2u | 329-318 (-3.3%) | 58-66 (-11.3%) | 66-56 (+3.0%) | 2026-11-21 |
| 85 | moneyline | `money_delta` | big money swing this way | 140-308 (-5.5%) | +11.1u | 50-169 (-20.4%) | 19-32 (+19.3%) | 12-21 (+21.4%) | 2026-11-21 |
| 86 | moneyline | `money_level` | majority of the money | 913-391 (-5.8%) | -1.9u | 423-160 (-4.2%) | 82-35 (-7.3%) | 82-35 (-10.7%) | 2026-11-21 |
| 87 | total | `public_75` | 75%+ of tickets on this side | 37-38 (-6.2%) | -1.0u | 582-574 (-4.5%) | 54-48 (+0.6%) | 40-37 (-1.4%) | 2026-12-27 |
| 88 | total | `public_65` | 65%+ of tickets on this side | 48-49 (-6.1%) | -3.0u | 757-755 (-4.9%) | 67-58 (+1.9%) | 53-48 (-0.4%) | 2026-12-27 |
| 89 | spread | `with_public_50_59` | 50-59% of tickets on this side | 26-27 (-6.6%) | +1.0u | 395-390 (-4.2%) | 25-35 (-20.7%) | 19-31 (-28.0%) | 2026-12-27 |
| 90 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 74-22 (-6.5%) | -5.3u | 1104-316 (-3.9%) | 81-22 (-1.6%) | 75-22 (-5.7%) | 2026-12-27 |
| 91 | total | `money_moving` | money shifting this way | 676-701 (-6.2%) | -3.0u | 323-353 (-8.6%) | 64-68 (-7.6%) | 64-65 (-5.3%) | 2026-11-21 |
| 92 | total | `money_level` | majority of the money | 704-729 (-6.8%) | -4.9u | 358-329 (-0.6%) | 65-68 (-7.0%) | 72-60 (+3.5%) | 2026-11-21 |
| 93 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 17-19 (-9.0%) | -6.5u | 209-207 (-3.6%) | 31-31 (-3.8%) | 13-17 (-16.5%) | 2026-12-27 |
| 94 | moneyline | `follow_move` | FanDuel moved this way | 605-604 (-7.3%) | +9.1u | 321-205 (-3.8%) | 62-51 (+1.9%) | 57-52 (-5.1%) | 2026-11-21 |
| 95 | total | `with_public_85_100` | 85-100% of tickets on this side | 18-21 (-12.0%) | -4.7u | 375-365 (-4.0%) | 40-32 (+5.8%) | 23-24 (-7.0%) | 2026-12-27 |
| 96 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 80-213 (-9.6%) | -0.1u | 39-77 (+17.1%) | 7-24 (-13.3%) | 6-15 (+1.0%) | 2026-11-21 |
| 97 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 165-408 (-10.1%) | +10.2u | 54-110 (-1.5%) | 20-43 (-0.3%) | 17-38 (-3.2%) | 2026-11-21 |
| 98 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 105-265 (-10.3%) | +6.8u | 39-80 (+1.9%) | 12-29 (+5.4%) | 9-19 (+17.3%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 535-673 (-11.1%) | +15.5u | 214-321 (-8.3%) | 59-56 (-14.1%) | 57-50 (+2.1%) | 2026-11-21 |
| 100 | moneyline | `sharp_gap` | money % above ticket % | 530-683 (-11.5%) | +15.5u | 206-331 (-10.0%) | 58-58 (-16.7%) | 52-54 (-3.5%) | 2026-11-21 |
| 101 | moneyline | `consensus_gap` | FanDuel better than the other books | 351-286 (-12.2%) | +1.9u | 141-279 (-20.0%) | 60-55 (-4.4%) | 41-35 (-6.6%) | 2026-11-21 |
| 102 | spread | `with_public_65_74` | 65-74% of tickets on this side | 13-18 (-21.5%) | -1.2u | 226-224 (-4.6%) | 30-30 (-4.9%) | 14-18 (-17.5%) | 2026-12-27 |
| 103 | spread | `public_65` | 65%+ of tickets on this side | 25-34 (-20.2%) | -1.1u | 316-355 (-10.6%) | 39-43 (-9.9%) | 25-35 (-21.1%) | 2026-12-27 |
| 104 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 22-74 (-22.9%) | +13.8u | 316-1104 (-19.3%) | 22-81 (-23.7%) | 22-75 (-23.4%) | 2026-12-27 |
| 105 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 101-352 (-26.4%) | +9.9u | 361-970 (-13.2%) | 29-85 (-18.6%) | 29-82 (-20.0%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 11-13 (-12.8%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 5-7 (-20.4%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 11-11 (-5.8%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 19-17 (-0.1%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 18-21 (-12.0%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 26-27 (-6.6%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 8-9 (-12.1%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 13-18 (-21.5%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 6-7 (-14.2%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 6-9 (-22.9%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 4-0 (+86.9%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-1 (-100.0%) | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 3-4 (-24.3%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 7-2 (+31.2%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 74-22 (-6.5%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2027-01-01T01:00 | UNT@WICH | North Texas Mean Green ML +375 | `old_strong` 61-102 (+19.8%) | pin_move, pin_holding, justin_quiet_money, pin_holding+good_number, justin_fade+line+pin, justin_quiet_money+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-01T02:00 | UTU@IDHO | Utah Tech Trailblazers ML +202 | `old_strong` 61-102 (+19.8%) | justin_quiet_money, justin_fade+line, follow_move, pin_rlm, rlm_quiet, rlm_ratio, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-01T00:00 | CONN@BUT | Under 142.5 (-105) | `old_strong` 94-65 (+13.6%) | pin_rlm, justin_quiet_money, rlm_ratio, money_delta, pin_move, justin_quiet_money+pin, follow_move, fade_public_65, sharp_gap, money_moving, fade_public_75_84 | yes |
| LEAD | 2027-01-01T01:00 | UNT@WICH | North Texas Mean Green +9.5 (-110) | `pin_rlm` 61-41 (+14.0%) | pin_holding+good_number, pin_holding, fade_public_65, fade_public_65_74, pin_value, pin_move, money_moving, money_delta, sharp_gap | yes |
| LEAD | 2027-01-01T01:30 | TNST@USI | Tennessee State Tigers -9.5 (-102) | `justin_quiet_money` 21-12 (+21.3%) | justin_quiet_money+pin, rlm_ratio, follow_move, money_level, pin_move, fade_public_50_59, money_moving, money_delta, sharp_gap | yes |
| LEAD | 2027-01-01T02:00 | UTU@IDHO | Utah Tech Trailblazers +5.5 (-102) | `justin_quiet_money` 21-12 (+21.3%) | fade_public_65, fade_public_65_74, justin_fade+line, follow_move, rlm_quiet, money_moving, money_delta, sharp_gap | yes |
| LEAD | 2027-01-01T02:00 | UTU@IDHO | Idaho Vandals -5.5 (-120) | `pin_holding+good_number` 29-18 (+17.0%) | pin_holding, pin_value, money_level, pin_move, consensus_gap, with_public_65_74, public_65 | yes |
| LEAD | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos -9.5 (-110) | `pin_holding+good_number` 29-18 (+17.0%) | pin_holding, follow_move, money_level, pin_move, money_moving, sharp_gap, with_public_65_74, public_65 | yes |
| LEAD | 2027-01-01T00:00 | CONN@BUT | Connecticut Huskies -10.5 (-102) | `pin_holding` 34-24 (+11.6%) | follow_move, money_level, pin_move, with_public_65_74, public_65 | yes |
| LEAD | 2027-01-01T00:00 | CONN@BUT | Connecticut Huskies ML -520 | `pin_move` 268-279 (+6.5%) | pin_holding, public_75, public_65, money_level, with_public_85_100, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T01:30 | TNST@USI | Tennessee State Tigers ML -430 | `pin_move` 268-279 (+6.5%) | pin_holding, public_75, public_65, money_level, with_public_85_100, follow_move, consensus_gap | yes |
| LEAD | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos ML -465 | `pin_move` 268-279 (+6.5%) | pin_holding, pin_holding+good_number, public_75, public_65, money_level, with_public_85_100, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T02:00 | UCSB@CBU | Under 139.5 (-105) | `justin_quiet_money` 23-16 (+13.2%) | rlm_ratio, justin_fade+line, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2027-01-01T00:00 | CONN@BUT | Butler Bulldogs +10.5 (-120) | `fade_public_65` 105-87 (+4.6%) | fade_public_65_74, pin_value, money_delta | yes |
| COOLING | 2027-01-01T02:00 | UCSB@CBU | California Baptist Lancers +9.5 (-110) | `fade_public_65` 105-87 (+4.6%) | fade_public_65_74, money_delta | yes |
| COOLING | 2027-01-01T00:00 | CONN@BUT | Over 142.5 (-115) | `consensus_gap` 175-143 (+4.1%) | pin_value, with_public_75_84, public_75, public_65, money_level | yes |
| COOLING | 2027-01-01T02:00 | UTU@IDHO | Over 154.5 (-110) | `consensus_gap` 175-143 (+4.1%) | pin_value, with_public_65_74, sharp_gap, public_65, money_moving, money_level | yes |
| COOLING | 2027-01-01T21:00 | DRKE@MURR | Over 152.5 (-115) | `consensus_gap` 175-143 (+4.1%) | follow_move |  |
| COOLING | 2027-01-02T00:00 | FAIR@RID | Under 140.5 (-110) | `consensus_gap` 175-143 (+4.1%) | - |  |
| LEAD | 2027-01-01T01:00 | UNT@WICH | Over 147.5 (-110) | `pin_holding` 35-28 (+6.2%) | pin_holding+good_number, pin_move, with_public_65_74, follow_move, public_65, money_level | yes |
| LEAD | 2027-01-01T01:00 | COR@GONZ | Under 165.5 (-105) | `pin_holding` 35-28 (+6.2%) | pin_holding+good_number, pin_move, with_public_65_74, follow_move, sharp_gap, public_65, money_moving, money_level | yes |
| LEAD | 2027-01-01T01:30 | TNST@USI | Under 149.5 (-110) | `pin_holding` 35-28 (+6.2%) | pin_holding+good_number, pin_move, with_public_50_59, follow_move, sharp_gap, money_moving, money_level | yes |
| COOLING | 2027-01-01T02:00 | UCSB@CBU | Over 139.5 (-115) | `pin_value` 400-338 (+2.8%) | public_75, public_65, money_level, with_public_85_100 | yes |
| LEAD | 2027-01-01T02:00 | UTU@IDHO | Under 154.5 (-110) | `justin_fade+line` 20-16 (+7.2%) | fade_public_65_74, follow_move, rlm_quiet, fade_public_65 | yes |
| COOLING | 2027-01-01T01:00 | COR@GONZ | Over 165.5 (-115) | `money_delta` 279-251 (+0.9%) | fade_public_65_74, fade_public_65 | yes |
| COOLING | 2027-01-01T01:30 | TNST@USI | Over 149.5 (-110) | `money_delta` 279-251 (+0.9%) | mined_swing_quiet_game, mined_quiet_side_full_limit, fade_public_50_59 | yes |
| COOLING | 2027-01-01T01:00 | COR@GONZ | Gonzaga Bulldogs -32.5 (-110) | `pin_value` 342-297 (+0.0%) | pin_move, fade_public_50_59, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T01:30 | TNST@USI | Southern Indiana Screaming Eagles +9.5 (-120) | `pin_value` 342-297 (+0.0%) | with_public_50_59 | yes |
| TRIAL | 2027-01-01T01:00 | UNT@WICH | Under 147.5 (-110) | `fade_public_65_74` 11-11 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-01T19:00 | CAN@MRST | Under 131.5 (-105) | `follow_move` 638-591 (-0.8%) | - |  |
| BENCH | 2027-01-01T19:00 | SPC@QUIN | Under 131.5 (-105) | `follow_move` 638-591 (-0.8%) | - |  |
| BENCH | 2027-01-01T01:00 | COR@GONZ | Cornell Big Red +32.5 (-110) | `follow_move` 519-491 (-1.4%) | money_level, with_public_50_59 | yes |
| BENCH | 2027-01-01T19:00 | NIAG@SHU | Sacred Heart Pioneers -4.5 (-110) | `follow_move` 519-491 (-1.4%) | - |  |
| BENCH | 2027-01-01T19:00 | CAN@MRST | Marist Red Foxes -11.5 (-110) | `follow_move` 519-491 (-1.4%) | - |  |
| BENCH | 2027-01-01T19:00 | SPC@QUIN | St. Peter's Peacocks +3.5 (-110) | `follow_move` 519-491 (-1.4%) | - |  |
| BENCH | 2027-01-01T21:00 | DRKE@MURR | Murray State Racers -16.5 (-106) | `follow_move` 519-491 (-1.4%) | - |  |
| BENCH | 2027-01-01T01:00 | UNT@WICH | Wichita State Shockers -9.5 (-110) | `money_level` 674-628 (-1.6%) | with_public_65_74, public_65 | yes |
| BENCH | 2027-01-01T20:00 | IONA@SIE | Siena Saints -7.5 (-120) | `consensus_gap` 119-108 (-2.5%) | - |  |
| BENCH | 2027-01-01T01:00 | UNT@WICH | Wichita State Shockers ML -490 | `public_75` 81-24 (-3.2%) | public_65, money_level, with_public_85_100 | yes |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Idaho Vandals ML -245 | `public_75` 81-24 (-3.2%) | public_65, money_level, with_public_85_100, consensus_gap | yes |
| BENCH | 2027-01-01T20:00 | IONA@SIE | Siena Saints ML -345 | `public_75` 81-24 (-3.2%) | public_65, money_level, with_public_85_100, money_moving, sharp_gap | yes |
| BENCH | 2027-01-01T21:00 | DRKE@MURR | Murray State Racers ML -2300 | `public_75` 81-24 (-3.2%) | public_65, money_level, with_public_85_100, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-01T19:00 | NIAG@SHU | Sacred Heart Pioneers ML -192 | `follow_move` 605-604 (-7.3%) | consensus_gap |  |
| BENCH | 2027-01-01T19:00 | CAN@MRST | Marist Red Foxes ML -720 | `follow_move` 605-604 (-7.3%) | consensus_gap |  |
| BENCH | 2027-01-01T19:00 | SPC@QUIN | St. Peter's Peacocks ML +132 | `follow_move` 605-604 (-7.3%) | - | yes |
| BENCH | 2027-01-01T19:00 | MRMK@MAN | Merrimack Warriors ML -160 | `consensus_gap` 351-286 (-12.2%) | - |  |
| BENCH | 2027-01-01T19:00 | SPC@QUIN | Quinnipiac Bobcats ML -160 | `consensus_gap` 351-286 (-12.2%) | - | yes |
| BENCH | 2027-01-01T21:00 | DRKE@MURR | Drake Bulldogs ML +1100 | `consensus_gap` 351-286 (-12.2%) | fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-01T22:00 | UIC@BEL | UIC Flames ML -111 | `consensus_gap` 351-286 (-12.2%) | - |  |
| BENCH | 2027-01-02T00:00 | FAIR@RID | Rider Broncs ML +340 | `consensus_gap` 351-286 (-12.2%) | - |  |
| BENCH | 2027-01-01T00:00 | CONN@BUT | Butler Bulldogs ML +390 | `fade_public_85_100` 22-74 (-22.9%) | fade_public_65 | yes |
| BENCH | 2027-01-01T01:30 | TNST@USI | Southern Indiana Screaming Eagles ML +330 | `fade_public_85_100` 22-74 (-22.9%) | fade_public_65 | yes |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | California Baptist Lancers ML +360 | `fade_public_85_100` 22-74 (-22.9%) | fade_public_65 | yes |
| BENCH | 2027-01-01T20:00 | IONA@SIE | Iona Gaels ML +275 | `fade_public_85_100` 22-74 (-22.9%) | fade_public_65 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
