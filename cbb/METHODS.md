# CBB methods, ranked

Generated 2027-01-01 17:47 UTC by `methods.py` from 2164 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (22)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 62-105 (+18.1%) | +2.9u | 81-143 (-2.0%) | 12-26 (-11.4%) | 11-21 (-8.8%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 96-65 (+14.6%) | +5.1u | 158-159 (-4.3%) | 14-10 (+12.1%) | 14-8 (+22.8%) | 2026-12-03 |
| 3 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 62-42 (+13.7%) | +8.6u | 25-24 (-2.5%) | 10-9 (-0.0%) | 10-6 (+19.0%) | 2026-11-21 |
| 4 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 145-109 (+9.6%) | +6.8u | 77-66 (+3.2%) | 10-8 (+6.3%) | 9-5 (+23.4%) | 2026-11-21 |
| 5 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 27-18 (+15.2%) | +7.0u | 386-360 (-0.9%) | 34-31 (+0.2%) | 26-21 (+6.4%) | 2026-12-27 |
| 6 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 23-15 (+15.2%) | +1.1u | 224-226 (-4.8%) | 35-32 (+0.1%) | 23-16 (+13.0%) | 2026-12-27 |
| 7 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 22-15 (+13.6%) | +1.2u | 193-178 (-0.5%) | 24-17 (+12.5%) | 20-13 (+16.4%) | 2026-12-27 |
| 8 | moneyline | `pin_move` | Pinnacle moved this way | 272-283 (+5.9%) | +1.6u | 104-106 (+1.8%) | 36-28 (+17.5%) | 31-26 (+9.2%) | 2026-11-21 |
| 9 | spread | `fade_public_65` | 65%+ of tickets on the other side | 111-89 (+6.2%) | +6.8u | 284-254 (+1.0%) | 49-42 (+2.9%) | 41-28 (+13.4%) | 2026-12-13 |
| 10 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 22-16 (+11.8%) | +5.1u | 292-307 (-6.3%) | 40-32 (+6.6%) | 27-21 (+8.8%) | 2026-12-27 |
| 11 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 30-22 (+9.5%) | -2.8u COOLING | 365-372 (-5.7%) | 37-29 (+6.4%) | 32-21 (+14.4%) | 2026-12-27 |
| 12 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 32-24 (+8.9%) | +4.8u | 392-339 (+2.2%) | 40-28 (+12.1%) | 32-21 (+15.2%) | 2026-12-27 |
| 13 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 40-31 (+7.7%) | +6.7u | 501-457 (-0.1%) | 40-34 (+3.2%) | 38-29 (+8.4%) | 2026-12-27 |
| 14 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 36-28 (+7.2%) | -2.7u COOLING | 456-476 (-6.4%) | 43-33 (+8.0%) | 37-27 (+10.0%) | 2026-12-27 |
| 15 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 220-188 (+3.5%) | +8.9u | 122-104 (+3.4%) | 24-26 (-8.2%) | 19-14 (+10.5%) | 2026-11-21 |
| 16 | total | `pin_value` | FanDuel's number better than Pinnacle's | 405-340 (+3.1%) | +0.8u | 181-161 (+0.5%) | 45-50 (-10.3%) | 44-31 (+11.3%) | 2026-11-21 |
| 17 | total | `consensus_gap` | FanDuel better than the other books | 175-145 (+3.4%) | -1.2u COOLING | 107-102 (-3.3%) | 48-52 (-9.1%) | 19-18 (-3.2%) | 2026-11-21 |
| 18 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 23-19 (+4.9%) | +3.1u | 365-375 (-5.2%) | 37-44 (-12.1%) | 26-24 (-0.1%) | 2026-12-27 |
| 19 | total | `money_delta` | big money swing this way | 283-256 (+0.6%) | -2.8u COOLING | 147-135 (-0.2%) | 44-44 (-4.2%) | 29-29 (-4.2%) | 2026-11-21 |
| 20 | total | `pin_move` | Pinnacle moved this way | 451-407 (+0.3%) | +4.8u | 202-195 (-2.7%) | 43-38 (+1.4%) | 45-34 (+8.9%) | 2026-11-21 |
| 21 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 26-22 (+1.9%) | +2.4u | 266-297 (+2.8%) | 36-28 (+17.5%) | 27-20 (+8.0%) | 2026-12-27 |
| 22 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 31-28 (+0.9%) | -0.6u COOLING | 390-395 (-5.0%) | 39-25 (+17.4%) | 34-19 (+23.5%) | 2026-12-27 |

## TRIAL (38)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 23 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 14-6 (+33.6%) | +6.7u | 123-100 (+5.6%) | 14-6 (+34.8%) | 14-5 (+42.2%) | 2026-12-27 |
| 24 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 15-8 (+25.7%) | +5.7u | 138-133 (+4.1%) | 27-20 (+12.8%) | 18-12 (+4.7%) | 2026-12-27 |
| 25 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 15-8 (+25.3%) | +5.0u | 218-193 (+1.7%) | 12-10 (+4.5%) | 11-7 (+17.4%) | 2026-12-27 |
| 26 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 5-0 (+85.9%) | +4.3u | 32-33 (-8.7%) | 4-3 (+7.3%) | 3-2 (+12.3%) | 2026-12-27 |
| 27 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 9-6 (+16.2%) | +2.4u | 142-146 (-5.3%) | 12-9 (+9.9%) | 9-6 (+16.5%) | 2026-12-27 |
| 28 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 11-8 (+12.7%) | +2.4u | 128-113 (+2.3%) | 17-17 (-3.4%) | 12-11 (+0.2%) | 2026-12-27 |
| 29 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 8-5 (+17.2%) | +2.2u | 92-79 (+2.9%) | 17-18 (-7.1%) | 5-6 (-12.8%) | 2026-12-27 |
| 30 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-6 (+12.4%) | +1.9u | 35-14 (+36.7%) | 19-17 (-0.1%) | 9-8 (+0.3%) | 2026-12-27 |
| 31 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 4-2 (+29.3%) | +1.8u | 66-73 (-8.9%) | 6-2 (+45.2%) | 5-2 (+38.7%) | 2026-12-27 |
| 32 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 8-4 (+13.4%) | +1.6u | 99-80 (-4.6%) | 10-6 (+7.6%) | 7-4 (+10.1%) | 2026-12-27 |
| 33 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 5-3 (+18.8%) | +1.5u | 74-40 (+24.2%) | 14-12 (+2.4%) | 4-4 (-5.5%) | 2026-12-28 |
| 34 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 8-6 (+10.3%) | +1.4u | 96-76 (+7.1%) | 21-16 (+7.7%) | 9-4 (+32.1%) | 2026-12-27 |
| 35 | total | `with_public_65_74` | 65-74% of tickets on this side | 16-13 (+4.3%) | +0.8u | 175-181 (-6.3%) | 40-28 (+11.7%) | 18-12 (+13.9%) | 2026-12-27 |
| 36 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 11-9 (+6.1%) | +1.2u | 148-170 (-10.9%) | 23-19 (+5.0%) | 7-9 (-16.2%) | 2026-12-27 |
| 37 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 4-3 (+16.9%) | +1.2u | 38-35 (+5.0%) | 7-3 (+41.8%) | 5-1 (+71.7%) | 2026-12-27 |
| 38 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+98.0%) | +1.0u | 13-20 (-21.0%) | 4-4 (-1.6%) | 0-2 (-100.0%) | 2026-12-27 |
| 39 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 3-4 (+12.9%) | +0.9u | 44-94 (+30.4%) | 10-12 (+39.3%) | 3-6 (-4.7%) | 2026-12-27 |
| 40 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 3-4 (+12.9%) | +0.9u | 44-109 (+28.0%) | 10-13 (+30.0%) | 1-5 (-52.0%) | 2026-12-27 |
| 41 | total | `with_public_50_59` | 50-59% of tickets on this side | 15-13 (+2.2%) | +2.8u | 137-173 (-15.7%) | 20-20 (-4.2%) | 10-13 (-17.0%) | 2026-12-27 |
| 42 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 7-6 (+2.2%) | +0.3u | 98-54 (+22.8%) | 3-7 (-43.1%) | 2-5 (-45.4%) | 2026-12-28 |
| 43 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 9-15 (-2.2%) | +1.0u | 99-157 (+21.0%) | 11-17 (+12.2%) | 10-15 (+9.2%) | 2026-12-27 |
| 47 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 6-11 (-6.1%) | -1.0u | 82-140 (+15.9%) | 7-14 (+0.8%) | 6-7 (+32.8%) | 2026-12-27 |
| 48 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 4-5 (-13.9%) | -1.2u | 71-55 (+8.5%) | 5-7 (-19.6%) | 4-4 (-4.1%) | 2026-12-27 |
| 49 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 20-13 (+11.8%) | 4-4 (-8.5%) | 2-0 (+72.7%) | 2026-12-27 |
| 50 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 13-15 (-11.4%) | -4.7u | 173-137 (+6.6%) | 20-20 (-4.4%) | 13-10 (+7.9%) | 2026-12-27 |
| 51 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 2-4 (-24.7%) | -1.5u | 26-81 (+33.0%) | 1-6 (+5.7%) | 0-4 (-100.0%) | 2026-12-27 |
| 52 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 3-4 (-24.3%) | -1.7u | 35-38 (-12.4%) | 3-7 (-44.0%) | 1-5 (-69.2%) | 2026-12-27 |
| 53 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 6-13 (-16.0%) | -3.0u | 70-128 (+13.5%) | 10-16 (+12.8%) | 6-12 (-12.1%) | 2026-12-27 |
| 54 | spread | `with_public_60_64` | 60-64% of tickets on this side | 9-11 (-15.8%) | -3.1u | 170-148 (+1.6%) | 19-23 (-14.1%) | 9-7 (+6.7%) | 2026-12-27 |
| 55 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 13-16 (-14.2%) | -2.7u | 181-175 (-2.5%) | 28-40 (-21.0%) | 12-18 (-23.2%) | 2026-12-27 |
| 56 | spread | `with_public_75_84` | 75-84% of tickets on this side | 6-8 (-20.3%) | -2.9u | 76-96 (-16.4%) | 16-21 (-18.1%) | 4-9 (-42.1%) | 2026-12-27 |
| 57 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 1-3 (-51.2%) | -2.0u | 36-30 (+5.3%) | 2-4 (-36.9%) | 2-2 (-5.4%) | 2026-12-27 |
| 58 | spread | `with_public_85_100` | 85-100% of tickets on this side | 6-9 (-22.9%) | -3.4u | 14-35 (-45.3%) | 17-19 (-10.3%) | 8-9 (-9.7%) | 2026-12-27 |
| 59 | total | `with_public_60_64` | 60-64% of tickets on this side | 5-8 (-26.5%) | -3.5u | 79-92 (-12.0%) | 18-17 (-1.8%) | 6-5 (+3.1%) | 2026-12-27 |
| 60 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 4-8 (-28.2%) | -3.4u | 80-99 (+0.3%) | 6-10 (-22.0%) | 4-7 (-23.7%) | 2026-12-27 |
| 61 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 4-7 (-32.1%) | -3.5u | 84-50 (+18.6%) | 3-7 (-43.6%) | 4-5 (-15.7%) | 2026-12-28 |
| 62 | spread | `public_75` | 75%+ of tickets on this side | 12-17 (-21.6%) | -4.9u | 90-131 (-22.8%) | 24-28 (-12.5%) | 12-18 (-23.8%) | 2026-12-27 |
| 63 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-5 (-100.0%) | -5.0u | 33-32 (+0.0%) | 3-4 (-19.3%) | 2-3 (-27.1%) | 2026-12-27 |

## BENCH (42)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 64 | total | `follow_move` | FanDuel moved this way | 646-594 (-0.4%) | +8.7u | 301-305 (-5.0%) | 79-62 (+7.2%) | 74-52 (+12.5%) | 2026-11-21 |
| 65 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 343-302 (-0.6%) | -5.2u | 163-150 (-2.5%) | 43-41 (-4.4%) | 38-22 (+18.5%) | 2026-11-21 |
| 66 | spread | `old_strong` | 3 of the 5 original signals | 60-55 (-0.1%) | +4.9u | 77-78 (-4.3%) | 9-8 (+1.4%) | 9-5 (+23.6%) | 2026-12-03 |
| 67 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 265-251 (-1.2%) | +5.1u | 88-108 (-14.0%) | 42-33 (+7.4%) | 29-22 (+10.0%) | 2026-11-21 |
| 68 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 77-72 (-1.3%) | +4.9u | 42-44 (-6.8%) | 14-14 (-4.2%) | 13-8 (+18.3%) | 2026-11-21 |
| 69 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 29-72 (-1.2%) | -6.6u | 18-55 (+13.5%) | 5-9 (+1.6%) | 1-6 (-74.0%) | 2026-11-21 |
| 70 | spread | `follow_move` | FanDuel moved this way | 522-500 (-2.0%) | -2.6u | 250-266 (-7.5%) | 63-59 (-0.1%) | 54-51 (-1.0%) | 2026-11-21 |
| 71 | spread | `pin_move` | Pinnacle moved this way | 421-401 (-2.1%) | -0.7u | 195-216 (-9.3%) | 46-36 (+7.2%) | 46-35 (+8.6%) | 2026-11-21 |
| 72 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 134-130 (-2.0%) | +3.3u | 47-47 (-3.7%) | 21-18 (+4.1%) | 15-11 (+10.9%) | 2026-11-21 |
| 73 | spread | `money_level` | majority of the money | 677-640 (-2.3%) | -12.2u | 320-335 (-7.1%) | 67-69 (-6.8%) | 66-70 (-7.6%) | 2026-11-21 |
| 74 | spread | `consensus_gap` | FanDuel better than the other books | 119-108 (-2.5%) | +0.3u | 86-75 (-1.0%) | 42-38 (-3.1%) | 20-9 (+27.9%) | 2026-11-21 |
| 75 | moneyline | `public_75` | 75%+ of tickets on this side | 92-28 (-2.5%) | -0.3u | 1203-396 (-4.0%) | 93-29 (-2.6%) | 92-28 (-2.3%) | 2026-12-27 |
| 76 | total | `with_public_75_84` | 75-84% of tickets on this side | 19-18 (-2.8%) | +4.6u | 207-209 (-5.5%) | 35-38 (-9.0%) | 18-16 (+0.2%) | 2026-12-27 |
| 77 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 11-24 (-3.1%) | +7.9u | 149-344 (-8.4%) | 17-34 (+4.1%) | 12-22 (+13.8%) | 2026-12-27 |
| 78 | moneyline | `public_65` | 65%+ of tickets on this side | 95-32 (-3.7%) | -0.3u | 1238-434 (-4.4%) | 96-33 (-3.6%) | 93-33 (-5.5%) | 2026-12-27 |
| 79 | spread | `money_delta` | big money swing this way | 220-218 (-4.2%) | -0.6u | 125-128 (-5.6%) | 35-34 (-2.9%) | 34-23 (+14.5%) | 2026-11-21 |
| 80 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 84-24 (-4.2%) | -2.3u | 1104-316 (-3.9%) | 91-24 (+0.1%) | 85-24 (-3.6%) | 2026-12-27 |
| 81 | total | `public_65` | 65%+ of tickets on this side | 54-54 (-5.1%) | -1.0u | 757-755 (-4.9%) | 73-67 (-0.8%) | 60-54 (-0.1%) | 2026-12-27 |
| 82 | spread | `money_moving` | money shifting this way | 647-650 (-5.1%) | -6.5u | 326-321 (-4.2%) | 67-70 (-7.1%) | 72-63 (+1.7%) | 2026-11-21 |
| 83 | total | `fade_public_65` | 65%+ of tickets on the other side | 222-227 (-5.1%) | -0.8u | 587-584 (-3.8%) | 67-73 (-8.2%) | 54-60 (-8.9%) | 2026-12-13 |
| 84 | total | `sharp_gap` | money % above ticket % | 686-699 (-5.4%) | -2.8u | 328-345 (-6.8%) | 70-79 (-10.5%) | 73-71 (-3.1%) | 2026-11-21 |
| 85 | moneyline | `money_level` | majority of the money | 926-394 (-5.4%) | +2.7u | 423-160 (-4.2%) | 93-40 (-6.7%) | 94-39 (-8.6%) | 2026-11-21 |
| 86 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 18-19 (-6.2%) | -6.5u | 209-207 (-3.6%) | 38-35 (+0.1%) | 16-18 (-9.3%) | 2026-12-27 |
| 87 | moneyline | `money_delta` | big money swing this way | 143-312 (-5.6%) | +8.5u | 50-169 (-20.4%) | 23-36 (+16.1%) | 15-23 (+20.1%) | 2026-11-21 |
| 88 | spread | `sharp_gap` | money % above ticket % | 643-654 (-5.7%) | -6.5u | 329-318 (-3.3%) | 64-73 (-11.2%) | 71-63 (+1.0%) | 2026-11-21 |
| 89 | total | `money_moving` | money shifting this way | 683-710 (-6.3%) | -2.8u | 323-353 (-8.6%) | 73-76 (-6.7%) | 71-73 (-5.9%) | 2026-11-21 |
| 90 | total | `money_level` | majority of the money | 713-737 (-6.7%) | -0.9u | 358-329 (-0.6%) | 73-77 (-7.4%) | 80-69 (+1.9%) | 2026-11-21 |
| 91 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 17-38 (-8.9%) | +4.5u | 193-473 (-8.8%) | 22-49 (-16.3%) | 17-38 (-17.2%) | 2026-12-27 |
| 92 | total | `public_75` | 75%+ of tickets on this side | 38-41 (-8.6%) | -2.9u | 582-574 (-4.5%) | 59-57 (-3.3%) | 42-42 (-5.1%) | 2026-12-27 |
| 93 | moneyline | `follow_move` | FanDuel moved this way | 612-613 (-7.6%) | -4.4u | 321-205 (-3.8%) | 72-57 (+2.8%) | 65-60 (-7.5%) | 2026-11-21 |
| 94 | spread | `with_public_50_59` | 50-59% of tickets on this side | 28-31 (-9.5%) | -0.8u | 395-390 (-4.2%) | 25-39 (-25.7%) | 19-34 (-32.0%) | 2026-12-27 |
| 95 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 81-215 (-9.9%) | +1.8u | 39-77 (+17.1%) | 8-28 (-20.1%) | 7-17 (-3.7%) | 2026-11-21 |
| 96 | total | `with_public_85_100` | 85-100% of tickets on this side | 19-23 (-13.7%) | -4.7u | 375-365 (-4.0%) | 44-37 (+3.5%) | 24-26 (-8.7%) | 2026-12-27 |
| 97 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 106-268 (-10.7%) | +8.6u | 39-80 (+1.9%) | 15-34 (+0.3%) | 11-22 (+11.1%) | 2026-11-21 |
| 98 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 166-414 (-10.8%) | +0.6u | 54-110 (-1.5%) | 23-49 (-4.5%) | 18-43 (-9.6%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 543-679 (-11.0%) | +2.2u | 214-321 (-8.3%) | 70-61 (-11.0%) | 66-54 (+2.6%) | 2026-11-21 |
| 100 | moneyline | `sharp_gap` | money % above ticket % | 538-689 (-11.5%) | +2.2u | 206-331 (-10.0%) | 69-63 (-13.3%) | 61-58 (-2.4%) | 2026-11-21 |
| 101 | moneyline | `consensus_gap` | FanDuel better than the other books | 354-290 (-12.3%) | +2.1u | 141-279 (-20.0%) | 66-65 (-9.5%) | 48-40 (-7.0%) | 2026-11-21 |
| 102 | spread | `with_public_65_74` | 65-74% of tickets on this side | 15-23 (-25.7%) | -2.9u | 226-224 (-4.6%) | 32-35 (-9.1%) | 16-23 (-22.6%) | 2026-12-27 |
| 103 | spread | `public_65` | 65%+ of tickets on this side | 27-40 (-24.0%) | -8.6u | 316-355 (-10.6%) | 42-49 (-12.5%) | 28-41 (-23.1%) | 2026-12-27 |
| 104 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 24-84 (-26.5%) | +6.0u | 316-1104 (-19.3%) | 24-91 (-27.5%) | 24-85 (-27.3%) | 2026-12-27 |
| 105 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 105-363 (-26.7%) | -4.7u | 361-970 (-13.2%) | 33-96 (-21.2%) | 33-93 (-22.2%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 15-13 (+2.2%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 5-8 (-26.5%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 16-13 (+4.3%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 19-18 (-2.8%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 19-23 (-13.7%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 28-31 (-9.5%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 9-11 (-15.8%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 15-23 (-25.7%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 6-8 (-20.3%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 6-9 (-22.9%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 5-0 (+85.9%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-1 (-100.0%) | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 3-4 (-24.3%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 8-4 (+13.4%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 84-24 (-4.2%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2027-01-01T19:00 | SPC@QUIN | St. Peter's Peacocks ML +134 | `old_strong` 62-105 (+18.1%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-01T20:00 | IONA@SIE | Iona Gaels ML +270 | `old_strong` 62-105 (+18.1%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-01T19:00 | MRMK@MAN | Under 133.5 (-110) | `old_strong` 96-65 (+14.6%) | pin_rlm, justin_quiet_money, justin_fade+line, rlm_ratio, money_delta, pin_move, justin_quiet_money+pin, justin_fade+line+pin, follow_move, rlm_quiet, fade_public_65, sharp_gap, fade_public_75_84, money_moving | yes |
| LEAD | 2027-01-01T19:00 | WEBB@WIN | Under 154.5 (-110) | `old_strong` 96-65 (+14.6%) | justin_fade+line, pin_holding+good_number, pin_holding, pin_value, pin_move, justin_fade+line+pin, follow_move, rlm_quiet, fade_public_65, fade_public_75_84, money_moving | yes |
| LEAD | 2027-01-02T00:00 | FAIR@RID | Under 137.5 (-105) | `old_strong` 96-65 (+14.6%) | justin_fade+line, pin_holding, pin_move, justin_fade+line+pin, fade_public_65_74, follow_move, rlm_quiet, fade_public_65 | yes |
| LEAD | 2027-01-01T21:00 | DRKE@MURR | Drake Bulldogs +16.5 (-105) | `pin_rlm` 62-42 (+13.7%) | pin_holding+good_number, pin_holding, fade_public_60_64, pin_value, pin_move, money_level, consensus_gap, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T19:00 | CAN@MRST | Under 130.5 (-105) | `justin_quiet_money` 27-18 (+15.2%) | justin_fade+line, rlm_ratio, fade_public_85_100, money_delta, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2027-01-01T19:00 | SPC@QUIN | Under 130.5 (-110) | `justin_quiet_money` 27-18 (+15.2%) | justin_fade+line, rlm_ratio, fade_public_85_100, money_delta, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2027-01-01T19:00 | UNCA@SCUS | Under 143.5 (-105) | `justin_quiet_money` 27-18 (+15.2%) | justin_fade+line, rlm_ratio, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap | yes |
| LEAD | 2027-01-01T22:00 | UIC@BEL | Under 134.5 (-105) | `justin_quiet_money` 27-18 (+15.2%) | justin_fade+line, rlm_ratio, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T20:45 | MSU@NEB | Under 149.5 (-110) | `justin_quiet_money` 27-18 (+15.2%) | justin_fade+line, rlm_ratio, fade_public_85_100, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2027-01-01T19:00 | WEBB@WIN | Gardner-Webb Runnin' Bulldogs +5.5 (-110) | `fade_public_65_74` 23-15 (+15.2%) | fade_public_65, pin_holding+good_number, pin_holding, pin_move | yes |
| LEAD | 2027-01-01T19:00 | NIAG@SHU | Sacred Heart Pioneers -5.5 (-114) | `justin_quiet_money` 22-15 (+13.6%) | fade_public_50_59, justin_quiet_money+pin, pin_value, follow_move, pin_move, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T19:00 | SPC@QUIN | St. Peter's Peacocks +3.5 (-110) | `justin_quiet_money` 22-15 (+13.6%) | fade_public_50_59, follow_move, rlm_quiet, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T19:00 | MRMK@MAN | Merrimack Warriors ML -172 | `pin_move` 272-283 (+5.9%) | with_public_75_84, public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T19:00 | NIAG@SHU | Sacred Heart Pioneers ML -240 | `pin_move` 272-283 (+5.9%) | public_75, public_65, with_public_85_100, money_level, follow_move | yes |
| LEAD | 2027-01-01T19:00 | CAN@MRST | Marist Red Foxes ML -1050 | `pin_move` 272-283 (+5.9%) | pin_holding, public_75, public_65, with_public_85_100, money_level, follow_move | yes |
| LEAD | 2027-01-01T22:00 | CHSO@LONG | Longwood Lancers ML -178 | `pin_move` 272-283 (+5.9%) | public_75, public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T22:00 | CHSO@LONG | Under 161.5 (-105) | `justin_fade+line` 22-16 (+11.8%) | follow_move, rlm_quiet, fade_public_65, fade_public_75_84 | yes |
| COOLING | 2027-01-01T19:00 | MRMK@MAN | Merrimack Warriors -3.5 (-115) | `pin_holding+good_number` 30-22 (+9.5%) | pin_holding, fade_public_60_64, pin_value, pin_move, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T19:00 | CAN@MRST | Marist Red Foxes -12.5 (-120) | `pin_holding+good_number` 30-22 (+9.5%) | pin_holding, mined_sharp_steady_low_total, pin_value, follow_move, pin_move, money_level, money_moving, sharp_gap, with_public_50_59 | yes |
| COOLING | 2027-01-01T21:00 | PRE@RAD | Radford Highlanders -1.5 (-120) | `pin_holding+good_number` 30-22 (+9.5%) | pin_holding, pin_value, pin_move, money_level, with_public_50_59 | yes |
| COOLING | 2027-01-01T22:00 | CHSO@LONG | Longwood Lancers -3.5 (-120) | `pin_holding+good_number` 30-22 (+9.5%) | pin_holding, pin_value, pin_move, money_level, money_moving, sharp_gap, with_public_50_59 | yes |
| LEAD | 2027-01-01T21:00 | DRKE@MURR | Over 155.5 (-110) | `pin_holding+good_number` 32-24 (+8.9%) | pin_holding, pin_value, pin_move, follow_move, with_public_75_84, public_65, sharp_gap, money_moving, money_level, public_75 | yes |
| LEAD | 2027-01-01T19:00 | NIAG@SHU | Under 155.5 (-105) | `pin_value` 405-340 (+3.1%) | fade_public_65, sharp_gap, fade_public_75_84, money_moving | yes |
| LEAD | 2027-01-01T19:00 | CAN@MRST | Over 130.5 (-115) | `pin_value` 405-340 (+3.1%) | pin_move, public_65, money_level, public_75, with_public_85_100 | yes |
| LEAD | 2027-01-01T19:00 | SPC@QUIN | Over 130.5 (-110) | `pin_value` 405-340 (+3.1%) | pin_move, public_65, money_level, public_75, with_public_85_100 | yes |
| LEAD | 2027-01-01T21:00 | PRE@RAD | Under 139.5 (-110) | `pin_value` 405-340 (+3.1%) | fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-01T22:00 | CHSO@LONG | Over 161.5 (-115) | `pin_value` 405-340 (+3.1%) | consensus_gap, with_public_75_84, public_65, money_moving, money_level, public_75 | yes |
| LEAD | 2027-01-02T00:00 | FAIR@RID | Over 137.5 (-115) | `pin_value` 405-340 (+3.1%) | with_public_65_74, public_65, sharp_gap, money_moving, money_level | yes |
| COOLING | 2027-01-01T22:00 | UIC@BEL | Over 134.5 (-115) | `consensus_gap` 175-145 (+3.4%) | public_65, money_level, public_75, with_public_85_100 | yes |
| COOLING | 2027-01-02T18:30 | WVU@KU | Under 148.5 (-106) | `consensus_gap` 175-145 (+3.4%) | - | yes |
| COOLING | 2027-01-02T20:30 | SCAR@LSU | Under 150.5 (-106) | `consensus_gap` 175-145 (+3.4%) | - | yes |
| LEAD | 2027-01-02T17:00 | ARIZ@ISU | Under 150.5 (-105) | `fade_public_85_100` 23-19 (+4.9%) | fade_public_65 | yes |
| LEAD | 2027-01-03T01:00 | VAN@TENN | Under 145.5 (-110) | `fade_public_85_100` 23-19 (+4.9%) | fade_public_65 | yes |
| LEAD | 2027-01-01T19:00 | NIAG@SHU | Over 155.5 (-115) | `pin_move` 451-407 (+0.3%) | follow_move, with_public_75_84, public_65, money_level, public_75 | yes |
| LEAD | 2027-01-01T20:00 | IONA@SIE | Over 164.5 (-115) | `pin_move` 451-407 (+0.3%) | with_public_60_64, follow_move, sharp_gap, money_moving, money_level | yes |
| COOLING | 2027-01-01T19:00 | CAN@MRST | Canisius Golden Griffins +12.5 (-102) | `fade_public_50_59` 31-28 (+0.9%) | money_delta | yes |
| COOLING | 2027-01-01T19:00 | UNCA@SCUS | USC Upstate Spartans -1.5 (-102) | `fade_public_50_59` 31-28 (+0.9%) | money_level, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T20:00 | IONA@SIE | Iona Gaels +7.5 (-104) | `fade_public_50_59` 31-28 (+0.9%) | - | yes |
| COOLING | 2027-01-01T21:00 | PRE@RAD | Presbyterian Blue Hose +1.5 (-102) | `fade_public_50_59` 31-28 (+0.9%) | mined_sharp_steady_low_total, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T22:00 | UIC@BEL | UIC Flames -1.5 (-108) | `fade_public_50_59` 31-28 (+0.9%) | money_level, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2027-01-01T22:00 | CHSO@LONG | Charleston Southern Buccaneers +3.5 (-102) | `fade_public_50_59` 31-28 (+0.9%) | follow_move, rlm_quiet | yes |
| COOLING | 2027-01-02T00:00 | FAIR@RID | Rider Broncs +9.5 (-120) | `fade_public_50_59` 31-28 (+0.9%) | pin_value, pin_move | yes |
| TRIAL | 2027-01-01T22:00 | UIC@BEL | Belmont Bruins ML -102 | `with_public_50_59` 5-0 (+85.9%) | - | yes |
| TRIAL | 2027-01-01T20:00 | IONA@SIE | Under 164.5 (-105) | `fade_public_60_64` 8-5 (+17.2%) | - | yes |
| TRIAL | 2027-01-01T21:00 | PRE@RAD | Radford Highlanders ML -128 | `with_public_75_84` 8-4 (+13.4%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-01T19:00 | UNCA@SCUS | UNC Asheville Bulldogs ML -108 | `fade_public_60_64` 1-0 (+98.0%) | justin_quiet_money, money_level, money_delta, follow_move, rlm_ratio, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-01T21:00 | DRKE@MURR | Drake Bulldogs ML +1100 | `auto_consensus_gap+fade60+fd_ok` 3-4 (+12.9%) | auto_consensus_gap+fade60+pin_hold, auto_pin_value+fade60+pin_hold, pin_value, consensus_gap, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2027-01-01T19:00 | UNCA@SCUS | USC Upstate Spartans ML -111 | `with_public_60_64` 0-1 (-100.0%) | - | yes |
| TRIAL | 2027-01-01T19:00 | CAN@MRST | Canisius Golden Griffins ML +720 | `auto_pin_value+fade60+pin_hold` 2-4 (-24.7%) | pin_value, money_delta, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2027-01-01T19:00 | MRMK@MAN | Manhattan Jaspers +3.5 (-105) | `with_public_60_64` 9-11 (-15.8%) | money_level | yes |
| TRIAL | 2027-01-01T21:00 | DRKE@MURR | Murray State Racers -16.5 (-115) | `with_public_60_64` 9-11 (-15.8%) | follow_move | yes |
| TRIAL | 2027-01-01T19:00 | MRMK@MAN | Manhattan Jaspers ML +142 | `fade_public_75_84` 4-8 (-28.2%) | money_delta, fade_public_65 | yes |
| TRIAL | 2027-01-01T21:00 | PRE@RAD | Presbyterian Blue Hose ML +106 | `fade_public_75_84` 4-8 (-28.2%) | fade_public_65 | yes |
| TRIAL | 2027-01-01T22:00 | UIC@BEL | UIC Flames ML -118 | `fade_public_50_59` 0-5 (-100.0%) | justin_quiet_money, money_level, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T17:00 | TTU@CIN | Over 138.5 (-114) | `follow_move` 646-594 (-0.4%) | - |  |
| BENCH | 2027-01-02T17:00 | ARIZ@ISU | Over 150.5 (-115) | `follow_move` 646-594 (-0.4%) | public_65, sharp_gap, money_moving, money_level, public_75, with_public_85_100 | yes |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Over 148.5 (-114) | `follow_move` 646-594 (-0.4%) | - |  |
| BENCH | 2027-01-02T18:30 | WVU@KU | Over 148.5 (-114) | `follow_move` 646-594 (-0.4%) | - | yes |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | Over 150.5 (-114) | `follow_move` 646-594 (-0.4%) | - | yes |
| BENCH | 2027-01-02T21:00 | UK@OKLA | Over 142.5 (-110) | `follow_move` 646-594 (-0.4%) | - |  |
| BENCH | 2027-01-02T23:00 | ALA@MSST | Over 165.5 (-110) | `follow_move` 646-594 (-0.4%) | - |  |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Under 143.5 (-108) | `follow_move` 646-594 (-0.4%) | - |  |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Over 143.5 (-110) | `follow_move` 646-594 (-0.4%) | - |  |
| BENCH | 2027-01-01T20:00 | IONA@SIE | Siena Saints -7.5 (-118) | `pin_value` 343-302 (-0.6%) | money_level, money_moving, sharp_gap, with_public_50_59 | yes |
| BENCH | 2027-01-02T17:00 | TTU@CIN | Texas Tech Red Raiders +1.5 (-110) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-02T17:00 | ARIZ@ISU | Iowa State Cyclones -2.5 (-105) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Georgia Bulldogs +8.5 (-102) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-02T18:30 | WVU@KU | West Virginia Mountaineers +7.5 (-118) | `follow_move` 522-500 (-2.0%) | - | yes |
| BENCH | 2027-01-02T20:45 | MSU@NEB | Nebraska Cornhuskers -3.5 (-110) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-02T21:00 | UTAH@UCF | Utah Utes +12.5 (-105) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-02T21:00 | MIZZ@ARK | Arkansas Razorbacks -7.5 (-104) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-02T23:00 | FLA@TEX | Florida Gators +1.5 (-102) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Vanderbilt Commodores -3.5 (-110) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Houston Cougars -13.5 (-104) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-03T01:30 | AUB@TXAM | Auburn Tigers +3.5 (-104) | `follow_move` 522-500 (-2.0%) | - |  |
| BENCH | 2027-01-01T19:00 | SPC@QUIN | Quinnipiac Bobcats -3.5 (-110) | `money_level` 677-640 (-2.3%) | with_public_50_59 | yes |
| BENCH | 2027-01-01T19:00 | WEBB@WIN | Winthrop Eagles -5.5 (-110) | `money_level` 677-640 (-2.3%) | money_moving, sharp_gap, with_public_65_74, public_65 | yes |
| BENCH | 2027-01-02T00:00 | FAIR@RID | Fairfield Stags -9.5 (-102) | `money_level` 677-640 (-2.3%) | money_moving, sharp_gap, with_public_50_59 | yes |
| BENCH | 2027-01-02T18:30 | WVU@KU | Kansas Jayhawks -7.5 (-104) | `consensus_gap` 119-108 (-2.5%) | - | yes |
| BENCH | 2027-01-01T19:00 | SPC@QUIN | Quinnipiac Bobcats ML -160 | `public_75` 92-28 (-2.5%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-01T19:00 | WEBB@WIN | Winthrop Eagles ML -230 | `public_75` 92-28 (-2.5%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-01T20:00 | IONA@SIE | Siena Saints ML -335 | `public_75` 92-28 (-2.5%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-01T21:00 | DRKE@MURR | Murray State Racers ML -2500 | `public_75` 92-28 (-2.5%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T00:00 | FAIR@RID | Fairfield Stags ML -410 | `public_75` 92-28 (-2.5%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-01T19:00 | MRMK@MAN | Over 133.5 (-110) | `with_public_75_84` 19-18 (-2.8%) | public_65, money_level, public_75 | yes |
| BENCH | 2027-01-01T19:00 | WEBB@WIN | Over 154.5 (-110) | `with_public_75_84` 19-18 (-2.8%) | public_65, sharp_gap, money_level, public_75 | yes |
| BENCH | 2027-01-01T19:00 | UNCA@SCUS | Over 143.5 (-115) | `public_65` 54-54 (-5.1%) | money_moving, money_level, public_75, with_public_85_100 | yes |
| BENCH | 2027-01-01T21:00 | PRE@RAD | Over 139.5 (-110) | `public_65` 54-54 (-5.1%) | sharp_gap, money_moving, money_level, public_75, with_public_85_100 | yes |
| BENCH | 2027-01-02T20:45 | MSU@NEB | Over 149.5 (-110) | `public_65` 54-54 (-5.1%) | money_level, public_75, with_public_85_100 | yes |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Over 145.5 (-110) | `public_65` 54-54 (-5.1%) | sharp_gap, money_moving, money_level, public_75, with_public_85_100 | yes |
| BENCH | 2027-01-01T21:00 | DRKE@MURR | Under 155.5 (-110) | `fade_public_65` 222-227 (-5.1%) | fade_public_75_84 | yes |
| BENCH | 2027-01-01T19:00 | NIAG@SHU | Niagara Purple Eagles ML +202 | `money_delta` 143-312 (-5.6%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-01T22:00 | CHSO@LONG | Charleston Southern Buccaneers ML +150 | `justin_fade+line` 17-38 (-8.9%) | follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T00:00 | FAIR@RID | Rider Broncs ML +320 | `justin_fade+line` 17-38 (-8.9%) | follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | TTU@CIN | Texas Tech Red Raiders ML -100 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-02T17:00 | ARIZ@ISU | Iowa State Cyclones ML -134 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Georgia Bulldogs ML +320 | `follow_move` 612-613 (-7.6%) | - | yes |
| BENCH | 2027-01-02T18:30 | WVU@KU | West Virginia Mountaineers ML +240 | `follow_move` 612-613 (-7.6%) | - | yes |
| BENCH | 2027-01-02T19:00 | USC@IND | Indiana Hoosiers ML -295 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | South Carolina Gamecocks ML +610 | `follow_move` 612-613 (-7.6%) | - | yes |
| BENCH | 2027-01-02T20:45 | MSU@NEB | Nebraska Cornhuskers ML -160 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-02T21:00 | UK@OKLA | Kentucky Wildcats ML -118 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-02T23:00 | FLA@TEX | Florida Gators ML +110 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-02T23:00 | ALA@MSST | Mississippi State Bulldogs ML +102 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Vanderbilt Commodores ML -160 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-03T01:30 | AUB@TXAM | Auburn Tigers ML +146 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Loyola Marymount Lions ML +570 | `follow_move` 612-613 (-7.6%) | - |  |
| BENCH | 2027-01-01T19:00 | NIAG@SHU | Niagara Purple Eagles +5.5 (-106) | `with_public_50_59` 28-31 (-9.5%) | - | yes |
| BENCH | 2027-01-01T19:00 | UNCA@SCUS | UNC Asheville Bulldogs +1.5 (-120) | `with_public_50_59` 28-31 (-9.5%) | - | yes |
| BENCH | 2027-01-01T22:00 | UIC@BEL | Belmont Bruins +1.5 (-112) | `with_public_50_59` 28-31 (-9.5%) | - | yes |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Ole Miss Rebels ML -410 | `consensus_gap` 354-290 (-12.3%) | - | yes |
| BENCH | 2027-01-02T18:30 | WVU@KU | Kansas Jayhawks ML -300 | `consensus_gap` 354-290 (-12.3%) | - | yes |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | LSU Tigers ML -900 | `consensus_gap` 354-290 (-12.3%) | - | yes |
| BENCH | 2027-01-02T21:00 | UTAH@UCF | UCF Knights ML -1000 | `consensus_gap` 354-290 (-12.3%) | - |  |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Houston Cougars ML -1000 | `consensus_gap` 354-290 (-12.3%) | - |  |
| BENCH | 2027-01-01T19:00 | WEBB@WIN | Gardner-Webb Runnin' Bulldogs ML +190 | `fade_public_85_100` 24-84 (-26.5%) | fade_public_65 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
