# CBB methods, ranked

Generated 2026-12-31 02:27 UTC by `methods.py` from 2108 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (18)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 55-95 (+19.2%) | -8.1u COOLING | 81-143 (-2.0%) | 4-14 (-43.7%) | 3-11 (-51.0%) | 2026-12-03 |
| 2 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 23-11 (+28.3%) | +6.5u | 365-372 (-5.7%) | 24-19 (+5.4%) | 23-11 (+27.9%) | 2026-12-27 |
| 3 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 27-15 (+22.3%) | +4.7u | 456-476 (-6.4%) | 25-22 (+0.7%) | 25-16 (+15.6%) | 2026-12-27 |
| 4 | total | `old_strong` | 3 of the 5 original signals | 90-64 (+12.3%) | +3.1u | 158-159 (-4.3%) | 8-6 (+9.8%) | 8-5 (+18.7%) | 2026-12-03 |
| 5 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 59-41 (+12.4%) | +6.5u | 25-24 (-2.5%) | 7-4 (+20.0%) | 7-4 (+20.4%) | 2026-11-21 |
| 6 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 137-108 (+7.4%) | -0.8u COOLING | 77-66 (+3.2%) | 7-6 (+3.1%) | 7-4 (+22.3%) | 2026-11-21 |
| 7 | moneyline | `pin_move` | Pinnacle moved this way | 255-273 (+5.3%) | +1.3u | 104-106 (+1.8%) | 15-18 (-4.0%) | 12-16 (-9.5%) | 2026-11-21 |
| 8 | spread | `fade_public_65` | 65%+ of tickets on the other side | 95-78 (+5.0%) | +0.9u | 284-254 (+1.0%) | 30-22 (+9.7%) | 24-15 (+17.1%) | 2026-12-13 |
| 9 | total | `consensus_gap` | FanDuel better than the other books | 171-142 (+3.3%) | -4.9u COOLING | 107-102 (-3.3%) | 29-29 (-5.2%) | 11-11 (-5.5%) | 2026-11-21 |
| 10 | total | `pin_value` | FanDuel's number better than Pinnacle's | 388-328 (+2.8%) | -3.0u COOLING | 181-161 (+0.5%) | 24-34 (-21.5%) | 29-22 (+8.0%) | 2026-11-21 |
| 11 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 209-185 (+1.8%) | +3.0u | 122-104 (+3.4%) | 16-15 (-1.4%) | 12-10 (+4.5%) | 2026-11-21 |
| 12 | total | `money_delta` | big money swing this way | 270-241 (+1.3%) | -4.7u COOLING | 147-135 (-0.2%) | 29-24 (+5.0%) | 18-14 (+8.1%) | 2026-11-21 |
| 13 | moneyline | `public_75` | 75%+ of tickets on this side | 59-11 (+3.3%) | +4.7u | 1203-396 (-4.0%) | 60-11 (+4.1%) | 59-11 (+3.6%) | 2026-12-27 |
| 14 | spread | `old_strong` | 3 of the 5 original signals | 57-50 (+1.9%) | +6.6u | 77-78 (-4.3%) | 6-3 (+26.6%) | 6-2 (+43.3%) | 2026-12-03 |
| 15 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 333-288 (+0.2%) | +6.0u | 163-150 (-2.5%) | 30-21 (+10.0%) | 27-9 (+40.6%) | 2026-11-21 |
| 16 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 54-9 (+1.5%) | +4.1u | 1104-316 (-3.9%) | 59-9 (+6.1%) | 54-9 (+1.7%) | 2026-12-27 |
| 17 | moneyline | `public_65` | 65%+ of tickets on this side | 61-14 (+1.0%) | +3.8u | 1238-434 (-4.4%) | 62-15 (+0.9%) | 59-15 (-2.0%) | 2026-12-27 |
| 18 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 16-14 (+2.0%) | +1.1u | 365-375 (-5.2%) | 23-28 (-13.4%) | 18-18 (-4.0%) | 2026-12-27 |

## TRIAL (48)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 19 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 11-2 (+60.4%) | +7.8u | 123-100 (+5.6%) | 8-2 (+52.1%) | 8-2 (+52.8%) | 2026-12-27 |
| 20 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 15-7 (+29.5%) | +4.7u | 193-178 (-0.5%) | 13-9 (+12.6%) | 11-6 (+23.5%) | 2026-12-27 |
| 21 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 7-5 (+38.9%) | +4.7u | 138-133 (+4.1%) | 10-11 (+3.1%) | 6-5 (-6.4%) | 2026-12-27 |
| 22 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 6-2 (+43.8%) | +3.5u | 92-79 (+2.9%) | 13-9 (+13.6%) | 5-3 (+19.9%) | 2026-12-27 |
| 23 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 12-8 (+13.7%) | +2.7u | 224-226 (-4.8%) | 18-17 (-1.7%) | 10-8 (+5.8%) | 2026-12-27 |
| 24 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 16-12 (+9.6%) | +1.1u | 386-360 (-0.9%) | 21-16 (+8.5%) | 17-12 (+12.8%) | 2026-12-27 |
| 25 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 9-6 (+15.1%) | +2.3u | 218-193 (+1.7%) | 7-6 (+3.1%) | 7-4 (+22.3%) | 2026-12-27 |
| 26 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 2-0 (+89.8%) | +1.8u | 32-33 (-8.7%) | 2-2 (-5.5%) | 2-0 (+89.8%) | 2026-12-27 |
| 27 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-6 (+12.4%) | +1.9u | 35-14 (+36.7%) | 16-8 (+25.6%) | 9-7 (+6.5%) | 2026-12-27 |
| 28 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 5-3 (+18.8%) | +1.5u | 98-54 (+22.8%) | 0-3 (-100.0%) | 1-2 (-34.9%) | 2026-12-28 |
| 29 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 5-2 (+19.4%) | +1.4u | 99-80 (-4.6%) | 7-3 (+16.8%) | 5-2 (+20.9%) | 2026-12-27 |
| 30 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 3-2 (+23.2%) | +1.2u | 38-35 (+5.0%) | 6-2 (+51.8%) | 4-0 (+106.5%) | 2026-12-27 |
| 31 | total | `with_public_65_74` | 65-74% of tickets on this side | 8-6 (+7.7%) | +1.1u | 175-181 (-6.3%) | 20-18 (+0.2%) | 9-7 (+6.9%) | 2026-12-27 |
| 32 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+98.0%) | +1.0u | 13-20 (-21.0%) | 4-3 (+12.4%) | 0-2 (-100.0%) | 2026-12-27 |
| 33 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 2-1 (+29.9%) | +0.9u | 66-73 (-8.9%) | 1-1 (-2.9%) | 1-1 (-2.9%) | 2026-12-27 |
| 34 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 2-1 (+29.6%) | +0.9u | 71-55 (+8.5%) | 2-2 (-4.7%) | 2-1 (+27.1%) | 2026-12-27 |
| 35 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 5-4 (+8.2%) | +0.7u | 128-113 (+2.3%) | 8-8 (-3.9%) | 5-6 (-13.7%) | 2026-12-27 |
| 36 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 2-1 (+27.3%) | +0.8u | 73-39 (+24.7%) | 8-5 (+17.5%) | 2-0 (+88.9%) | 2026-12-28 |
| 37 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 3-2 (+15.2%) | +0.8u | 96-76 (+7.1%) | 13-8 (+17.5%) | 5-0 (+91.5%) | 2026-12-27 |
| 38 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 6-5 (+6.0%) | +0.7u | 142-146 (-5.3%) | 6-5 (+5.0%) | 5-4 (+7.9%) | 2026-12-27 |
| 39 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 5-4 (+7.2%) | +0.7u | 148-170 (-10.9%) | 14-9 (+16.4%) | 3-5 (-28.2%) | 2026-12-27 |
| 40 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 14-13 (+0.3%) | -2.6u | 292-307 (-6.3%) | 24-18 (+9.4%) | 16-14 (+3.2%) | 2026-12-27 |
| 41 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 1-1 (+12.5%) | +0.2u | 44-109 (+28.0%) | 4-6 (+41.5%) | 0-2 (-100.0%) | 2026-12-27 |
| 42 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 13-13 (-3.5%) | -0.7u | 209-207 (-3.6%) | 19-21 (-8.8%) | 10-12 (-12.4%) | 2026-12-27 |
| 43 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 36-30 (+5.3%) | 1-1 (-8.4%) | 1-0 (+83.3%) | 2026-12-27 |
| 47 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 8-8 (-4.6%) | -0.7u | 173-137 (+6.6%) | 10-10 (-4.3%) | 6-5 (+5.2%) | 2026-12-27 |
| 48 | total | `with_public_50_59` | 50-59% of tickets on this side | 8-8 (-4.7%) | -0.8u | 137-173 (-15.7%) | 10-10 (-4.3%) | 5-6 (-13.5%) | 2026-12-27 |
| 49 | total | `with_public_75_84` | 75-84% of tickets on this side | 13-13 (-5.3%) | -1.1u | 207-209 (-5.5%) | 21-19 (-0.2%) | 12-10 (+3.3%) | 2026-12-27 |
| 50 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 12-14 (-8.3%) | -0.3u | 266-297 (+2.8%) | 15-18 (-4.0%) | 10-11 (-0.9%) | 2026-12-27 |
| 51 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 1-2 (-25.0%) | -0.8u | 44-94 (+30.4%) | 4-6 (+41.5%) | 1-3 (-43.8%) | 2026-12-27 |
| 52 | spread | `with_public_75_84` | 75-84% of tickets on this side | 2-3 (-24.5%) | -1.2u | 76-96 (-16.4%) | 8-13 (-28.1%) | 0-5 (-100.0%) | 2026-12-27 |
| 53 | spread | `with_public_60_64` | 60-64% of tickets on this side | 4-5 (-17.1%) | -1.5u | 170-148 (+1.6%) | 9-14 (-26.2%) | 5-3 (+18.5%) | 2026-12-27 |
| 54 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 20-13 (+11.8%) | 3-4 (-21.5%) | 2-0 (+72.7%) | 2026-12-27 |
| 55 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 2-3 (-30.9%) | -1.6u | 35-38 (-12.4%) | 2-6 (-52.8%) | 0-4 (-100.0%) | 2026-12-27 |
| 56 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 6-8 (-18.1%) | -2.5u | 181-175 (-2.5%) | 18-20 (-9.1%) | 7-9 (-15.9%) | 2026-12-27 |
| 57 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 1-3 (-42.0%) | -1.7u | 26-81 (+33.0%) | 1-4 (+48.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 58 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 4-6 (-25.3%) | -2.5u | 84-50 (+18.6%) | 3-5 (-29.6%) | 3-5 (-29.6%) | 2026-12-28 |
| 59 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-2 (-100.0%) | -2.0u | 33-32 (+0.0%) | 2-2 (-6.4%) | 0-2 (-100.0%) | 2026-12-27 |
| 60 | spread | `with_public_85_100` | 85-100% of tickets on this side | 6-9 (-22.9%) | -3.4u | 14-35 (-45.3%) | 8-16 (-36.1%) | 7-9 (-15.6%) | 2026-12-27 |
| 61 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 2-5 (-39.3%) | -2.8u | 80-99 (+0.3%) | 3-7 (-36.4%) | 2-5 (-39.3%) | 2026-12-27 |
| 62 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 3-7 (-31.2%) | -3.1u | 99-157 (+21.0%) | 4-10 (-27.6%) | 3-8 (-37.6%) | 2026-12-27 |
| 63 | spread | `public_75` | 75%+ of tickets on this side | 8-12 (-23.3%) | -4.7u | 90-131 (-22.8%) | 13-20 (-25.2%) | 7-14 (-35.7%) | 2026-12-27 |
| 64 | spread | `with_public_65_74` | 65-74% of tickets on this side | 8-12 (-25.5%) | -5.1u | 226-224 (-4.6%) | 17-18 (-8.2%) | 8-10 (-16.7%) | 2026-12-27 |
| 65 | total | `with_public_60_64` | 60-64% of tickets on this side | 2-6 (-51.2%) | -4.1u | 79-92 (-12.0%) | 9-13 (-21.9%) | 3-5 (-28.4%) | 2026-12-27 |
| 66 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 2-7 (-50.9%) | -4.6u | 70-128 (+13.5%) | 3-9 (-33.1%) | 1-6 (-66.6%) | 2026-12-27 |
| 67 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-6 (-70.0%) | -4.9u | 82-140 (+15.9%) | 3-8 (-29.4%) | 2-5 (-35.4%) | 2026-12-27 |
| 68 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 3-14 (-56.8%) | -9.7u | 149-344 (-8.4%) | 3-20 (-66.4%) | 3-15 (-56.8%) | 2026-12-27 |
| 69 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 6-22 (-45.3%) | -7.9u | 193-473 (-8.8%) | 8-29 (-46.7%) | 6-24 (-49.0%) | 2026-12-27 |

## BENCH (36)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 70 | total | `pin_move` | Pinnacle moved this way | 428-396 (-0.8%) | -4.8u | 202-195 (-2.7%) | 24-23 (-2.5%) | 26-21 (+5.9%) | 2026-11-21 |
| 71 | spread | `money_level` | majority of the money | 657-607 (-1.2%) | +4.6u | 320-335 (-7.1%) | 43-42 (-4.5%) | 45-40 (+0.6%) | 2026-11-21 |
| 72 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 28-70 (-0.4%) | -8.8u | 18-55 (+13.5%) | 3-6 (+20.5%) | 1-4 (-63.6%) | 2026-11-21 |
| 73 | total | `follow_move` | FanDuel moved this way | 619-580 (-1.3%) | +6.7u | 301-305 (-5.0%) | 50-39 (+7.3%) | 46-32 (+12.9%) | 2026-11-21 |
| 74 | spread | `pin_move` | Pinnacle moved this way | 407-385 (-1.8%) | +4.8u | 195-216 (-9.3%) | 26-22 (+2.9%) | 27-21 (+7.0%) | 2026-11-21 |
| 75 | spread | `consensus_gap` | FanDuel better than the other books | 118-105 (-1.6%) | -1.5u | 86-75 (-1.0%) | 29-21 (+7.0%) | 14-4 (+44.2%) | 2026-11-21 |
| 76 | spread | `follow_move` | FanDuel moved this way | 500-480 (-2.1%) | +3.1u | 250-266 (-7.5%) | 40-36 (+1.1%) | 32-32 (-4.1%) | 2026-11-21 |
| 77 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 72-68 (-1.8%) | +4.6u | 42-44 (-6.8%) | 8-7 (+1.4%) | 8-4 (+26.7%) | 2026-11-21 |
| 78 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 256-248 (-2.3%) | -2.6u | 88-108 (-14.0%) | 26-19 (+10.6%) | 17-15 (+2.9%) | 2026-11-21 |
| 79 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 22-21 (-1.8%) | +1.0u | 501-457 (-0.1%) | 21-21 (-4.7%) | 22-18 (+5.2%) | 2026-12-27 |
| 80 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 21-20 (-2.2%) | +2.8u | 390-395 (-5.0%) | 26-15 (+21.3%) | 25-14 (+22.8%) | 2026-12-27 |
| 81 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 126-125 (-3.1%) | +1.2u | 47-47 (-3.7%) | 11-9 (+5.8%) | 8-6 (+9.1%) | 2026-11-21 |
| 82 | spread | `money_delta` | big money swing this way | 208-204 (-3.8%) | +4.5u | 125-128 (-5.6%) | 24-17 (+11.3%) | 24-11 (+31.1%) | 2026-11-21 |
| 83 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 17-17 (-4.4%) | -2.9u | 392-339 (+2.2%) | 21-18 (+2.6%) | 17-13 (+8.4%) | 2026-12-27 |
| 84 | spread | `money_moving` | money shifting this way | 622-621 (-4.8%) | +2.8u | 326-321 (-4.2%) | 48-37 (+7.0%) | 48-37 (+7.4%) | 2026-11-21 |
| 85 | total | `public_65` | 65%+ of tickets on this side | 35-35 (-5.1%) | +0.9u | 757-755 (-4.9%) | 47-42 (+0.5%) | 39-35 (+0.1%) | 2026-12-27 |
| 86 | total | `fade_public_65` | 65%+ of tickets on the other side | 203-208 (-5.2%) | -2.7u | 587-584 (-3.8%) | 42-47 (-9.5%) | 35-39 (-9.1%) | 2026-12-13 |
| 87 | spread | `sharp_gap` | money % above ticket % | 618-625 (-5.4%) | +2.8u | 329-318 (-3.3%) | 45-40 (+0.4%) | 47-37 (+6.2%) | 2026-11-21 |
| 88 | moneyline | `money_level` | majority of the money | 889-376 (-5.5%) | -1.7u | 423-160 (-4.2%) | 59-19 (-6.5%) | 59-19 (-6.0%) | 2026-11-21 |
| 89 | total | `sharp_gap` | money % above ticket % | 658-673 (-5.5%) | +1.0u | 328-345 (-6.8%) | 46-47 (-5.9%) | 49-42 (+3.0%) | 2026-11-21 |
| 90 | spread | `with_public_50_59` | 50-59% of tickets on this side | 20-21 (-7.3%) | -4.8u | 395-390 (-4.2%) | 15-26 (-30.8%) | 14-25 (-32.3%) | 2026-12-27 |
| 91 | total | `money_moving` | money shifting this way | 655-684 (-6.5%) | +1.0u | 323-353 (-8.6%) | 49-44 (+0.2%) | 47-44 (-1.4%) | 2026-11-21 |
| 92 | total | `money_level` | majority of the money | 686-709 (-6.7%) | +2.9u | 358-329 (-0.6%) | 46-48 (-6.9%) | 52-42 (+5.1%) | 2026-11-21 |
| 93 | total | `public_75` | 75%+ of tickets on this side | 27-29 (-8.3%) | +0.9u | 582-574 (-4.5%) | 37-33 (+0.5%) | 30-28 (-1.8%) | 2026-12-27 |
| 94 | total | `with_public_85_100` | 85-100% of tickets on this side | 14-16 (-10.9%) | -2.8u | 375-365 (-4.0%) | 28-23 (+4.4%) | 18-18 (-4.9%) | 2026-12-27 |
| 95 | moneyline | `money_delta` | big money swing this way | 133-300 (-8.0%) | -3.7u | 50-169 (-20.4%) | 9-22 (-21.5%) | 6-14 (-13.2%) | 2026-11-21 |
| 96 | moneyline | `follow_move` | FanDuel moved this way | 582-591 (-8.8%) | -0.4u | 321-205 (-3.8%) | 37-37 (-25.6%) | 35-38 (-30.0%) | 2026-11-21 |
| 97 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 76-206 (-10.3%) | +0.5u | 39-77 (+17.1%) | 4-16 (-24.1%) | 3-11 (-24.9%) | 2026-11-21 |
| 98 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 155-397 (-12.6%) | -10.4u | 54-110 (-1.5%) | 8-29 (-46.7%) | 6-26 (-52.2%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 515-655 (-12.5%) | -6.3u | 214-321 (-8.3%) | 40-36 (-18.9%) | 38-34 (-14.5%) | 2026-11-21 |
| 100 | moneyline | `consensus_gap` | FanDuel better than the other books | 344-283 (-12.7%) | -2.6u | 141-279 (-20.0%) | 39-37 (-23.2%) | 27-27 (-26.1%) | 2026-11-21 |
| 101 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 99-258 (-13.3%) | -12.7u | 39-80 (+1.9%) | 3-20 (-66.4%) | 3-15 (-56.8%) | 2026-11-21 |
| 102 | moneyline | `sharp_gap` | money % above ticket % | 510-665 (-13.0%) | -6.3u | 206-331 (-10.0%) | 39-38 (-22.7%) | 33-38 (-23.1%) | 2026-11-21 |
| 103 | spread | `public_65` | 65%+ of tickets on this side | 16-24 (-24.4%) | -3.0u | 316-355 (-10.6%) | 22-30 (-20.1%) | 15-24 (-26.9%) | 2026-12-27 |
| 104 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 87-329 (-31.1%) | -11.6u | 361-970 (-13.2%) | 15-62 (-45.5%) | 15-59 (-44.0%) | 2026-12-13 |
| 105 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 9-54 (-53.4%) | -15.6u | 316-1104 (-19.3%) | 9-59 (-56.2%) | 9-54 (-54.0%) | 2026-12-27 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 8-8 (-4.7%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 2-6 (-51.2%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 8-6 (+7.7%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 13-13 (-5.3%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 14-16 (-10.9%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 20-21 (-7.3%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 4-5 (-17.1%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 8-12 (-25.5%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 2-3 (-24.5%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 6-9 (-22.9%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 2-0 (+89.8%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-1 (-100.0%) | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 2-3 (-30.9%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 5-2 (+19.4%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 54-9 (+1.5%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates ML +1100 | `old_strong` 55-95 (+19.2%) | auto_consensus_gap+fade60+pin_hold, auto_consensus_gap+fade60+fd_ok, auto_pin_value+fade60+pin_hold, justin_quiet_money, justin_fade+line, pin_value, follow_move, pin_rlm, rlm_quiet, money_moving, consensus_gap, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T02:30 | ECU@MEM | Over 156.5 (-115) | `consensus_gap` 171-142 (+3.3%) | pin_value, with_public_60_64, money_level | yes |
| COOLING | 2026-12-31T18:00 | MONM@STON | Over 135.5 (-115) | `consensus_gap` 171-142 (+3.3%) | public_65, sharp_gap, money_moving, money_level, public_75, with_public_85_100 | yes |
| COOLING | 2026-12-31T19:00 | NCAT@ELON | Over 146.5 (-110) | `consensus_gap` 171-142 (+3.3%) | - |  |
| COOLING | 2026-12-31T20:00 | UWG@LIP | Over 163.5 (-115) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2026-12-31T21:00 | NE@COFC | Over 162.5 (-115) | `consensus_gap` 171-142 (+3.3%) | - |  |
| COOLING | 2026-12-31T21:00 | CSN@SAC | Over 167.5 (-115) | `consensus_gap` 171-142 (+3.3%) | follow_move |  |
| COOLING | 2026-12-31T22:00 | UCSD@CSF | Over 164.5 (-115) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2026-12-31T22:00 | SUU@EWU | Over 151.5 (-110) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2026-12-31T23:00 | UNCO@MONT | Under 144.5 (-110) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2026-12-31T23:00 | WKU@KENN | Over 160.5 (-115) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2027-01-01T00:00 | CONN@BUT | Over 145.5 (-115) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2027-01-01T01:00 | COR@GONZ | Over 166.5 (-115) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2027-01-01T02:00 | UTU@IDHO | Over 154.5 (-110) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2027-01-01T02:00 | UCSB@CBU | Over 140.5 (-115) | `consensus_gap` 171-142 (+3.3%) | - | yes |
| COOLING | 2026-12-31T02:30 | ECU@MEM | Under 156.5 (-105) | `money_delta` 270-241 (+1.3%) | fade_public_60_64, justin_quiet_money, justin_quiet_money+pin, pin_move, follow_move, pin_holding, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers ML -2500 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level | yes |
| LEAD | 2026-12-31T18:00 | TROY@APP | Appalachian State Mountaineers ML -480 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T18:00 | MONM@STON | Stony Brook Seawolves ML -385 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T18:00 | USM@GAST | Georgia State Panthers ML -320 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65 | yes |
| LEAD | 2026-12-31T19:00 | ULM@ODU | Old Dominion Monarchs ML -2000 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, follow_move | yes |
| LEAD | 2026-12-31T19:00 | CAMP@UNCW | UNC Wilmington Seahawks ML -350 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| LEAD | 2026-12-31T19:00 | NCAT@ELON | Elon Phoenix ML -335 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level | yes |
| LEAD | 2026-12-31T19:00 | DREX@WM | William & Mary Tribe ML -450 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, follow_move, consensus_gap | yes |
| LEAD | 2026-12-31T19:00 | ARST@JMU | James Madison Dukes ML -162 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, consensus_gap | yes |
| LEAD | 2026-12-31T20:30 | MOSU@SHSU | Sam Houston Bearkats ML -2000 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | NE@COFC | Charleston Cougars ML -320 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| LEAD | 2026-12-31T21:00 | USA@MRSH | Marshall Thundering Herd ML -410 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, consensus_gap | yes |
| LEAD | 2026-12-31T21:00 | NAU@WEB | Northern Arizona Lumberjacks ML -152 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | CSB@UVU | Utah Valley Wolverines ML -240 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | PRST@MTST | Montana State Bobcats ML -285 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T21:00 | FIU@NMSU | New Mexico State Aggies ML -162 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level | yes |
| LEAD | 2026-12-31T21:30 | SEMO@EIU | Southeast Missouri State Redhawks ML -188 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, sharp_gap | yes |
| LEAD | 2026-12-31T22:00 | SUU@EWU | Eastern Washington Eagles ML -265 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, money_moving, consensus_gap, sharp_gap | yes |
| LEAD | 2026-12-31T23:00 | UCI@LBSU | UC Irvine Anteaters ML -500 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level, follow_move | yes |
| LEAD | 2027-01-01T00:00 | CONN@BUT | Connecticut Huskies ML -375 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level | yes |
| LEAD | 2027-01-01T01:00 | UNT@WICH | Wichita State Shockers ML -520 | `public_75` 59-11 (+3.3%) | with_public_85_100, public_65, money_level | yes |
| LEAD | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers -16.5 (-120) | `pin_value` 333-288 (+0.2%) | money_level, fade_public_50_59, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T18:00 | TROY@APP | Under 136.5 (-110) | `fade_public_85_100` 16-14 (+2.0%) | fade_public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T18:00 | MONM@STON | Under 135.5 (-105) | `fade_public_85_100` 16-14 (+2.0%) | fade_public_65 | yes |
| LEAD | 2026-12-31T20:00 | LT@CCAR | Under 135.5 (-112) | `fade_public_85_100` 16-14 (+2.0%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T18:00 | USM@GAST | Over 149.5 (-115) | `with_public_65_74` 8-6 (+7.7%) | follow_move, public_65, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-31T20:00 | UL@GASO | Under 139.5 (-108) | `justin_fade+line` 14-13 (+0.3%) | fade_public_75_84, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-31T19:00 | ULM@ODU | Under 140.5 (-105) | `fade_public_75_84` 13-13 (-3.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T19:00 | ULM@ODU | Over 140.5 (-115) | `with_public_75_84` 13-13 (-5.3%) | follow_move, public_65, sharp_gap, money_moving, money_level, public_75 | yes |
| TRIAL | 2026-12-31T20:00 | UL@GASO | Over 139.5 (-112) | `with_public_75_84` 13-13 (-5.3%) | public_65, sharp_gap, money_moving, money_level, public_75 | yes |
| TRIAL | 2026-12-31T18:00 | USM@GAST | Under 149.5 (-105) | `fade_public_65_74` 6-8 (-18.1%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T18:00 | USM@GAST | Southern Miss Golden Eagles ML +255 | `justin_quiet_money` 3-14 (-56.8%) | money_level, money_delta, follow_move, money_moving, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2027-01-01T00:00 | CONN@BUT | Butler Bulldogs ML +290 | `justin_quiet_money` 3-14 (-56.8%) | justin_fade+line, money_delta, follow_move, rlm_quiet, money_moving, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T18:00 | TROY@APP | Troy Trojans ML +365 | `justin_fade+line` 6-22 (-45.3%) | follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T19:00 | CAMP@UNCW | Campbell Fighting Camels ML +280 | `justin_fade+line` 6-22 (-45.3%) | follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T21:00 | NE@COFC | Northeastern Huskies ML +255 | `justin_fade+line` 6-22 (-45.3%) | follow_move, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T21:00 | USA@MRSH | South Alabama Jaguars ML +320 | `justin_fade+line` 6-22 (-45.3%) | follow_move, money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T21:00 | FIU@NMSU | Florida International Golden Panthers ML +136 | `justin_fade+line` 6-22 (-45.3%) | follow_move, rlm_quiet, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T21:30 | SEMO@EIU | Eastern Illinois Panthers ML +158 | `justin_fade+line` 6-22 (-45.3%) | follow_move, rlm_quiet, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T22:00 | SUU@EWU | Southern Utah Thunderbirds ML +215 | `justin_fade+line` 6-22 (-45.3%) | follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T20:00 | UWG@LIP | Under 163.5 (-105) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2026-12-31T21:00 | USA@MRSH | Under 145.5 (-110) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2026-12-31T21:00 | NAU@WEB | Under 154.5 (-110) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2026-12-31T21:00 | PRST@MTST | Over 149.5 (-115) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2026-12-31T21:00 | FIU@NMSU | Over 156.5 (-115) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2026-12-31T22:00 | MARQ@CREI | Over 148.5 (-110) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2026-12-31T22:00 | UCSD@CSF | Under 164.5 (-105) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2026-12-31T22:00 | SUU@EWU | Under 151.5 (-110) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2026-12-31T22:00 | CP@UCRV | Under 161.5 (-110) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2026-12-31T23:00 | UNCO@MONT | Over 144.5 (-110) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2026-12-31T23:00 | WKU@KENN | Under 160.5 (-105) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2026-12-31T23:00 | CHAR@FAU | Over 151.5 (-106) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2027-01-01T00:00 | CONN@BUT | Under 145.5 (-105) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2027-01-01T01:00 | UNT@WICH | Under 145.5 (-110) | `follow_move` 619-580 (-1.3%) | - |  |
| BENCH | 2027-01-01T01:00 | COR@GONZ | Under 166.5 (-105) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Under 154.5 (-110) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | Under 140.5 (-105) | `follow_move` 619-580 (-1.3%) | - | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates +16.5 (-102) | `pin_move` 407-385 (-1.8%) | follow_move, with_public_50_59 | yes |
| BENCH | 2026-12-31T19:00 | ULM@ODU | Louisiana-Monroe Warhawks +15.5 (-110) | `consensus_gap` 118-105 (-1.6%) | - |  |
| BENCH | 2026-12-31T19:00 | DREX@WM | Drexel Dragons +9.5 (-118) | `consensus_gap` 118-105 (-1.6%) | - | yes |
| BENCH | 2026-12-31T20:00 | UWG@LIP | Lipscomb Bisons -5.5 (-120) | `consensus_gap` 118-105 (-1.6%) | - | yes |
| BENCH | 2026-12-31T21:00 | NAU@WEB | Weber State Wildcats +3.5 (-120) | `consensus_gap` 118-105 (-1.6%) | - |  |
| BENCH | 2026-12-31T21:00 | PRST@MTST | Montana State Bobcats -6.5 (-110) | `consensus_gap` 118-105 (-1.6%) | - |  |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | California Baptist Lancers +9.5 (-120) | `consensus_gap` 118-105 (-1.6%) | - | yes |
| BENCH | 2026-12-31T18:00 | USM@GAST | Southern Miss Golden Eagles +7.5 (-110) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2026-12-31T19:00 | CAMP@UNCW | Campbell Fighting Camels +8.5 (-115) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2026-12-31T19:00 | DREX@WM | William & Mary Tribe -9.5 (-104) | `follow_move` 500-480 (-2.1%) | - | yes |
| BENCH | 2026-12-31T20:00 | UWG@LIP | West Georgia Wolves +5.5 (-102) | `follow_move` 500-480 (-2.1%) | - | yes |
| BENCH | 2026-12-31T21:00 | USA@MRSH | South Alabama Jaguars +8.5 (-102) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2026-12-31T21:00 | CSB@UVU | Cal State Bakersfield Roadrunners +5.5 (-105) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2026-12-31T21:00 | FIU@NMSU | Florida International Golden Panthers +3.5 (-110) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2026-12-31T22:00 | MARQ@CREI | Creighton Bluejays -1.5 (-110) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Jacksonville State Gamecocks -1.5 (-105) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | UC Irvine Anteaters -10.5 (-102) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2027-01-01T01:00 | COR@GONZ | Cornell Big Red +32.5 (-110) | `follow_move` 500-480 (-2.1%) | - |  |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos -9.5 (-102) | `follow_move` 500-480 (-2.1%) | - | yes |
| BENCH | 2026-12-31T18:00 | TROY@APP | Over 136.5 (-110) | `public_65` 35-35 (-5.1%) | public_75, with_public_85_100 | yes |
| BENCH | 2026-12-31T20:00 | LT@CCAR | Over 135.5 (-108) | `public_65` 35-35 (-5.1%) | sharp_gap, money_moving, money_level, public_75, with_public_85_100 | yes |
| BENCH | 2026-12-31T19:00 | ARST@JMU | Arkansas State Red Wolves ML +136 | `money_level` 889-376 (-5.5%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T20:00 | UWG@LIP | West Georgia Wolves ML +205 | `follow_move` 582-591 (-8.8%) | - |  |
| BENCH | 2026-12-31T21:00 | CSN@SAC | Sacramento State Hornets ML -102 | `follow_move` 582-591 (-8.8%) | - | yes |
| BENCH | 2026-12-31T21:00 | UNF@AC | North Florida Ospreys ML +190 | `follow_move` 582-591 (-8.8%) | - |  |
| BENCH | 2026-12-31T22:00 | MARQ@CREI | Creighton Bluejays ML -122 | `follow_move` 582-591 (-8.8%) | consensus_gap |  |
| BENCH | 2026-12-31T22:00 | UCSD@CSF | UC San Diego Tritons ML +184 | `follow_move` 582-591 (-8.8%) | - | yes |
| BENCH | 2026-12-31T22:00 | CP@UCRV | Cal Poly Mustangs ML -108 | `follow_move` 582-591 (-8.8%) | - | yes |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Jacksonville State Gamecocks ML -118 | `follow_move` 582-591 (-8.8%) | - | yes |
| BENCH | 2026-12-31T23:00 | UNCO@MONT | Northern Colorado Bears ML +176 | `follow_move` 582-591 (-8.8%) | - | yes |
| BENCH | 2026-12-31T23:00 | WKU@KENN | Kennesaw State Owls ML +102 | `follow_move` 582-591 (-8.8%) | - | yes |
| BENCH | 2026-12-31T23:00 | CHAR@FAU | Florida Atlantic Owls ML +114 | `follow_move` 582-591 (-8.8%) | - | yes |
| BENCH | 2027-01-01T01:30 | TNST@USI | Tennessee State Tigers ML -345 | `follow_move` 582-591 (-8.8%) | - |  |
| BENCH | 2027-01-01T02:00 | UTU@IDHO | Idaho Vandals ML -275 | `follow_move` 582-591 (-8.8%) | - |  |
| BENCH | 2027-01-01T02:00 | UCSB@CBU | UC Santa Barbara Gauchos ML -410 | `follow_move` 582-591 (-8.8%) | - |  |
| BENCH | 2026-12-31T19:00 | ULM@ODU | Louisiana-Monroe Warhawks ML +1000 | `money_moving` 515-655 (-12.5%) | consensus_gap, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T19:00 | NCAT@ELON | North Carolina A&T Aggies ML +270 | `money_moving` 515-655 (-12.5%) | consensus_gap, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T23:00 | UCI@LBSU | Long Beach State 49ers ML +385 | `money_moving` 515-655 (-12.5%) | sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T18:00 | MONM@STON | Monmouth Hawks ML +310 | `consensus_gap` 344-283 (-12.7%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T20:00 | UL@GASO | Georgia Southern Eagles ML -122 | `consensus_gap` 344-283 (-12.7%) | - |  |
| BENCH | 2026-12-31T20:00 | LT@CCAR | Louisiana Tech Bulldogs ML -111 | `consensus_gap` 344-283 (-12.7%) | - |  |
| BENCH | 2026-12-31T21:00 | NAU@WEB | Weber State Wildcats ML +128 | `consensus_gap` 344-283 (-12.7%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | PRST@MTST | Portland State Vikings ML +230 | `consensus_gap` 344-283 (-12.7%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | CSN@SAC | Cal State Northridge Matadors ML -118 | `consensus_gap` 344-283 (-12.7%) | - | yes |
| BENCH | 2026-12-31T22:00 | UCSD@CSF | Cal State Fullerton Titans ML -220 | `consensus_gap` 344-283 (-12.7%) | - | yes |
| BENCH | 2026-12-31T22:00 | CP@UCRV | UC Riverside Highlanders ML -113 | `consensus_gap` 344-283 (-12.7%) | - | yes |
| BENCH | 2026-12-31T22:00 | MTU@JVST | Middle Tennessee Blue Raiders ML -102 | `consensus_gap` 344-283 (-12.7%) | - | yes |
| BENCH | 2026-12-31T23:00 | UNCO@MONT | Montana Grizzlies ML -215 | `consensus_gap` 344-283 (-12.7%) | - | yes |
| BENCH | 2026-12-31T23:00 | WKU@KENN | Western Kentucky Hilltoppers ML -122 | `consensus_gap` 344-283 (-12.7%) | - | yes |
| BENCH | 2026-12-31T23:00 | CHAR@FAU | Charlotte 49ers ML -134 | `consensus_gap` 344-283 (-12.7%) | - | yes |
| BENCH | 2027-01-01T01:00 | UNT@WICH | North Texas Mean Green ML +390 | `consensus_gap` 344-283 (-12.7%) | fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T19:00 | DREX@WM | Drexel Dragons ML +340 | `fade_public_65` 87-329 (-31.1%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T20:30 | MOSU@SHSU | Missouri State Bears ML +1000 | `fade_public_65` 87-329 (-31.1%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T21:00 | CSB@UVU | Cal State Bakersfield Roadrunners ML +195 | `fade_public_65` 87-329 (-31.1%) | fade_public_85_100 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
