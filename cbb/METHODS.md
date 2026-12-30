# CBB methods, ranked

Generated 2026-12-30 17:21 UTC by `methods.py` from 2080 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (14)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 53-92 (+20.2%) | -7.7u COOLING | 81-143 (-2.0%) | 2-8 (-43.3%) | 1-8 (-73.1%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 90-64 (+12.3%) | +3.1u | 158-159 (-4.3%) | 8-6 (+9.8%) | 8-5 (+18.7%) | 2026-12-03 |
| 3 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 59-41 (+12.4%) | +6.5u | 25-24 (-2.5%) | 7-4 (+20.0%) | 7-4 (+20.4%) | 2026-11-21 |
| 4 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 136-106 (+7.9%) | +1.1u | 77-66 (+3.2%) | 7-6 (+3.1%) | 7-4 (+22.3%) | 2026-11-21 |
| 5 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 20-13 (+15.1%) | -1.0u COOLING | 456-476 (-6.4%) | 18-17 (-2.9%) | 16-14 (+0.7%) | 2026-12-27 |
| 6 | spread | `fade_public_65` | 65%+ of tickets on the other side | 92-73 (+6.6%) | +2.7u | 284-254 (+1.0%) | 20-17 (+2.7%) | 18-11 (+18.0%) | 2026-12-13 |
| 7 | moneyline | `pin_move` | Pinnacle moved this way | 247-270 (+4.9%) | -6.1u COOLING | 104-106 (+1.8%) | 8-11 (+1.9%) | 5-12 (-25.3%) | 2026-11-21 |
| 8 | total | `consensus_gap` | FanDuel better than the other books | 168-137 (+4.2%) | -4.9u COOLING | 107-102 (-3.3%) | 20-18 (-0.3%) | 8-5 (+15.8%) | 2026-11-21 |
| 9 | total | `pin_value` | FanDuel's number better than Pinnacle's | 383-319 (+3.5%) | +4.7u | 181-161 (+0.5%) | 21-20 (-3.0%) | 21-14 (+13.8%) | 2026-11-21 |
| 10 | total | `money_delta` | big money swing this way | 264-230 (+2.4%) | +4.9u | 147-135 (-0.2%) | 22-13 (+20.5%) | 14-8 (+22.1%) | 2026-11-21 |
| 11 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 207-185 (+1.3%) | +1.1u | 122-104 (+3.4%) | 15-13 (+2.2%) | 11-9 (+5.2%) | 2026-11-21 |
| 12 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 18-15 (+4.7%) | -0.9u COOLING | 501-457 (-0.1%) | 16-13 (+5.1%) | 17-11 (+16.2%) | 2026-12-27 |
| 13 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 27-67 (+1.4%) | -11.1u COOLING | 18-55 (+13.5%) | 1-3 (+85.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 14 | spread | `old_strong` | 3 of the 5 original signals | 56-50 (+1.0%) | +6.5u | 77-78 (-4.3%) | 5-2 (+34.4%) | 5-2 (+35.4%) | 2026-12-03 |

## TRIAL (54)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 15 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 10-2 (+57.9%) | +7.0u | 123-100 (+5.6%) | 6-2 (+41.5%) | 6-2 (+42.4%) | 2026-12-27 |
| 16 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 10-4 (+35.1%) | +4.9u | 224-226 (-4.8%) | 11-13 (-12.5%) | 6-5 (+4.1%) | 2026-12-27 |
| 17 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 11-6 (+22.7%) | +3.9u | 193-178 (-0.5%) | 7-8 (-12.3%) | 6-5 (+3.5%) | 2026-12-27 |
| 18 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 17-11 (+15.0%) | +0.9u | 365-372 (-5.7%) | 17-16 (-2.8%) | 15-10 (+13.1%) | 2026-12-27 |
| 19 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-5 (+20.5%) | +2.9u | 35-14 (+36.7%) | 12-7 (+18.9%) | 9-6 (+13.6%) | 2026-12-27 |
| 20 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 5-2 (+37.0%) | +2.6u | 92-79 (+2.9%) | 10-7 (+12.8%) | 3-2 (+14.6%) | 2026-12-27 |
| 21 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 2-0 (+110.0%) | +2.2u | 38-35 (+5.0%) | 3-0 (+108.0%) | 2-0 (+112.0%) | 2026-12-27 |
| 22 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 3-4 (+31.3%) | +2.2u | 138-133 (+4.1%) | 5-6 (+14.9%) | 2-3 (-35.6%) | 2026-12-27 |
| 23 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 12-9 (+10.3%) | +1.2u | 209-207 (-3.6%) | 14-13 (-0.2%) | 9-8 (+2.1%) | 2026-12-27 |
| 24 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 15-12 (+6.2%) | +2.9u | 392-339 (+2.2%) | 17-11 (+15.6%) | 13-7 (+24.3%) | 2026-12-27 |
| 25 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 2-1 (+29.9%) | +0.9u | 66-73 (-8.9%) | 1-1 (-2.9%) | 1-1 (-2.9%) | 2026-12-27 |
| 26 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 1-0 (+87.0%) | +0.9u | 32-33 (-8.7%) | 1-1 (-6.5%) | 1-0 (+87.0%) | 2026-12-27 |
| 27 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 2-1 (+27.3%) | +0.8u | 73-39 (+24.7%) | 5-3 (+18.8%) | 2-0 (+88.9%) | 2026-12-28 |
| 28 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 6-5 (+6.0%) | +0.7u | 142-146 (-5.3%) | 6-5 (+5.0%) | 5-4 (+7.9%) | 2026-12-27 |
| 29 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 4-3 (+9.6%) | +0.7u | 173-137 (+6.6%) | 8-7 (+1.8%) | 5-3 (+20.3%) | 2026-12-27 |
| 30 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 7-6 (+3.5%) | +0.5u | 218-193 (+1.7%) | 7-6 (+3.1%) | 7-4 (+22.3%) | 2026-12-27 |
| 31 | total | `with_public_65_74` | 65-74% of tickets on this side | 5-4 (+4.7%) | +0.4u | 175-181 (-6.3%) | 13-12 (-1.1%) | 6-5 (+3.4%) | 2026-12-27 |
| 32 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 13-12 (-0.4%) | -0.9u | 386-360 (-0.9%) | 19-14 (+10.0%) | 16-11 (+13.9%) | 2026-12-27 |
| 33 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 1-1 (+12.5%) | +0.2u | 44-109 (+28.0%) | 2-3 (+93.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 34 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 1-1 (+12.5%) | +0.2u | 80-99 (+0.3%) | 1-2 (-28.0%) | 1-1 (+12.5%) | 2026-12-27 |
| 35 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 14-14 (-3.8%) | -0.7u | 390-395 (-5.0%) | 19-11 (+20.9%) | 18-10 (+23.1%) | 2026-12-27 |
| 36 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 2-2 (-2.8%) | -0.1u | 148-170 (-10.9%) | 10-7 (+12.6%) | 1-3 (-51.8%) | 2026-12-27 |
| 37 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-1 (-4.5%) | -0.1u | 71-55 (+8.5%) | 1-1 (-8.4%) | 1-1 (-8.4%) | 2026-12-27 |
| 38 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 20-13 (+11.8%) | 1-2 (-41.0%) | 0-0 | 2026-12-27 |
| 39 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 36-30 (+5.3%) | 1-0 (+83.3%) | 1-0 (+83.3%) | 2026-12-27 |
| 43 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 13-20 (-21.0%) | 2-1 (+40.7%) | 0-0 | 2026-12-27 |
| 44 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 2-2 (-4.5%) | -0.2u | 98-54 (+22.8%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-28 |
| 45 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 2-2 (-4.5%) | -0.2u | 96-76 (+7.1%) | 10-6 (+18.7%) | 3-0 (+90.7%) | 2026-12-27 |
| 46 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 11-11 (-4.5%) | +1.0u | 365-375 (-5.2%) | 15-18 (-12.7%) | 12-13 (-7.8%) | 2026-12-27 |
| 47 | spread | `with_public_75_84` | 75-84% of tickets on this side | 2-2 (-5.6%) | -0.2u | 76-96 (-16.4%) | 6-10 (-29.2%) | 0-3 (-100.0%) | 2026-12-27 |
| 48 | total | `with_public_85_100` | 85-100% of tickets on this side | 11-11 (-4.9%) | -2.9u | 375-365 (-4.0%) | 18-15 (+3.5%) | 13-12 (-1.3%) | 2026-12-27 |
| 49 | spread | `with_public_60_64` | 60-64% of tickets on this side | 2-2 (-6.4%) | -0.3u | 170-148 (+1.6%) | 7-10 (-22.2%) | 3-1 (+43.2%) | 2026-12-27 |
| 50 | spread | `with_public_50_59` | 50-59% of tickets on this side | 14-14 (-5.0%) | -0.9u | 395-390 (-4.2%) | 11-19 (-30.4%) | 10-18 (-32.4%) | 2026-12-27 |
| 51 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 1-1 (-19.9%) | -0.4u | 99-80 (-4.6%) | 2-1 (+12.0%) | 1-1 (-19.9%) | 2026-12-27 |
| 52 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 12-13 (-7.2%) | -2.6u | 292-307 (-6.3%) | 21-16 (+8.7%) | 14-13 (+0.4%) | 2026-12-27 |
| 53 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 1-2 (-25.0%) | -0.8u | 44-94 (+30.4%) | 2-3 (+93.0%) | 1-3 (-43.8%) | 2026-12-27 |
| 54 | total | `with_public_50_59` | 50-59% of tickets on this side | 3-4 (-17.6%) | -1.2u | 137-173 (-15.7%) | 7-8 (-10.9%) | 3-5 (-28.9%) | 2026-12-27 |
| 55 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 4-5 (-15.5%) | -1.4u | 181-175 (-2.5%) | 12-13 (-8.3%) | 5-6 (-12.8%) | 2026-12-27 |
| 56 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 2-3 (-22.6%) | -1.1u | 128-113 (+2.3%) | 3-5 (-27.8%) | 1-3 (-54.2%) | 2026-12-27 |
| 57 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 33-32 (+0.0%) | 1-1 (+1.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 58 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 3-5 (-29.6%) | -2.4u | 84-50 (+18.6%) | 2-4 (-36.6%) | 2-4 (-36.6%) | 2026-12-28 |
| 59 | total | `with_public_75_84` | 75-84% of tickets on this side | 9-12 (-18.9%) | -3.0u | 207-209 (-5.5%) | 13-14 (-8.8%) | 8-9 (-11.3%) | 2026-12-27 |
| 60 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 0-2 (-100.0%) | -2.0u | 26-81 (+33.0%) | 1-1 (+270.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 61 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-2 (-100.0%) | -2.0u | 35-38 (-12.4%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 62 | total | `with_public_60_64` | 60-64% of tickets on this side | 2-5 (-44.2%) | -3.1u | 79-92 (-12.0%) | 7-10 (-21.4%) | 2-3 (-23.6%) | 2026-12-27 |
| 63 | spread | `public_75` | 75%+ of tickets on this side | 7-11 (-25.6%) | -4.6u | 90-131 (-22.8%) | 10-16 (-27.1%) | 6-12 (-35.8%) | 2026-12-27 |
| 64 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 5-11 (-28.7%) | -4.6u | 266-297 (+2.8%) | 8-11 (+1.9%) | 4-8 (-14.4%) | 2026-12-27 |
| 65 | spread | `with_public_85_100` | 85-100% of tickets on this side | 5-9 (-31.3%) | -4.4u | 14-35 (-45.3%) | 7-12 (-29.5%) | 6-9 (-22.9%) | 2026-12-27 |
| 66 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-4 (-100.0%) | -4.0u | 82-140 (+15.9%) | 2-4 (-5.5%) | 1-4 (-51.6%) | 2026-12-27 |
| 67 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-6 (-64.9%) | -4.5u | 99-157 (+21.0%) | 2-5 (-19.0%) | 1-5 (-59.7%) | 2026-12-27 |
| 68 | spread | `with_public_65_74` | 65-74% of tickets on this side | 4-10 (-47.1%) | -6.6u | 226-224 (-4.6%) | 13-11 (+2.6%) | 5-6 (-15.3%) | 2026-12-27 |
| 69 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-8 (-63.9%) | -5.8u | 149-344 (-8.4%) | 2-14 (-64.9%) | 2-11 (-56.4%) | 2026-12-27 |
| 70 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-6 (-100.0%) | -6.0u | 70-128 (+13.5%) | 2-5 (-19.0%) | 0-4 (-100.0%) | 2026-12-27 |
| 71 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 3-17 (-55.5%) | -11.1u | 193-473 (-8.8%) | 4-19 (-50.0%) | 3-18 (-57.8%) | 2026-12-27 |

## BENCH (34)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 72 | total | `pin_move` | Pinnacle moved this way | 422-385 (-0.2%) | -4.8u | 202-195 (-2.7%) | 18-15 (+4.0%) | 20-13 (+16.0%) | 2026-11-21 |
| 73 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 326-285 (-0.3%) | +2.5u | 163-150 (-2.5%) | 19-17 (-1.3%) | 19-7 (+37.2%) | 2026-11-21 |
| 74 | spread | `money_level` | majority of the money | 639-598 (-1.8%) | -0.9u | 320-335 (-7.1%) | 30-30 (-6.0%) | 31-29 (-1.9%) | 2026-11-21 |
| 75 | total | `follow_move` | FanDuel moved this way | 604-572 (-1.8%) | +1.0u | 301-305 (-5.0%) | 33-28 (+3.3%) | 30-23 (+8.3%) | 2026-11-21 |
| 76 | spread | `follow_move` | FanDuel moved this way | 490-474 (-2.5%) | +2.9u | 250-266 (-7.5%) | 26-29 (-9.4%) | 21-25 (-12.6%) | 2026-11-21 |
| 77 | spread | `pin_move` | Pinnacle moved this way | 398-382 (-2.5%) | -1.0u | 195-216 (-9.3%) | 18-17 (-2.7%) | 17-18 (-8.0%) | 2026-11-21 |
| 78 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 254-248 (-2.7%) | -2.6u | 88-108 (-14.0%) | 22-17 (+7.9%) | 14-14 (-3.2%) | 2026-11-21 |
| 79 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 70-67 (-2.4%) | +2.7u | 42-44 (-6.8%) | 5-7 (-21.6%) | 5-4 (+5.3%) | 2026-11-21 |
| 80 | spread | `consensus_gap` | FanDuel better than the other books | 115-105 (-2.7%) | -5.2u | 86-75 (-1.0%) | 15-14 (-4.8%) | 8-3 (+34.8%) | 2026-11-21 |
| 81 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 122-123 (-3.9%) | +1.2u | 47-47 (-3.7%) | 5-6 (-12.3%) | 3-3 (-4.9%) | 2026-11-21 |
| 82 | total | `fade_public_65` | 65%+ of tickets on the other side | 195-198 (-4.8%) | -2.8u | 587-584 (-3.8%) | 30-32 (-7.4%) | 26-27 (-5.7%) | 2026-12-13 |
| 83 | spread | `money_delta` | big money swing this way | 199-201 (-5.1%) | +0.8u | 125-128 (-5.6%) | 15-14 (-1.5%) | 15-9 (+19.8%) | 2026-11-21 |
| 84 | spread | `money_moving` | money shifting this way | 605-610 (-5.2%) | -1.0u | 326-321 (-4.2%) | 35-26 (+8.5%) | 34-27 (+5.9%) | 2026-11-21 |
| 85 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 39-7 (-5.8%) | -0.3u | 1104-316 (-3.9%) | 40-7 (-4.4%) | 39-7 (-6.0%) | 2026-12-27 |
| 86 | moneyline | `money_level` | majority of the money | 872-367 (-5.5%) | -1.3u | 423-160 (-4.2%) | 40-11 (-11.9%) | 40-11 (-12.0%) | 2026-11-21 |
| 87 | total | `sharp_gap` | money % above ticket % | 644-659 (-5.5%) | -6.8u | 328-345 (-6.8%) | 32-33 (-6.5%) | 36-28 (+7.6%) | 2026-11-21 |
| 88 | moneyline | `public_75` | 75%+ of tickets on this side | 40-8 (-6.4%) | -1.3u | 1203-396 (-4.0%) | 41-8 (-4.8%) | 40-8 (-6.5%) | 2026-12-27 |
| 89 | spread | `sharp_gap` | money % above ticket % | 601-614 (-5.9%) | -1.0u | 329-318 (-3.3%) | 32-29 (-0.8%) | 33-27 (+4.3%) | 2026-11-21 |
| 90 | total | `money_moving` | money shifting this way | 641-670 (-6.6%) | -6.8u | 323-353 (-8.6%) | 35-30 (+2.3%) | 34-30 (+1.3%) | 2026-11-21 |
| 91 | total | `money_level` | majority of the money | 672-695 (-6.7%) | +0.8u | 358-329 (-0.6%) | 31-35 (-10.8%) | 36-30 (+3.3%) | 2026-11-21 |
| 92 | total | `public_65` | 65%+ of tickets on this side | 25-27 (-8.9%) | +0.8u | 757-755 (-4.9%) | 32-30 (-2.0%) | 27-26 (-3.5%) | 2026-12-27 |
| 93 | moneyline | `money_delta` | big money swing this way | 129-293 (-7.5%) | -5.0u | 50-169 (-20.4%) | 4-12 (-9.0%) | 2-9 (-15.9%) | 2026-11-21 |
| 94 | moneyline | `public_65` | 65%+ of tickets on this side | 40-10 (-10.1%) | -1.3u | 1238-434 (-4.4%) | 41-10 (-8.5%) | 40-10 (-10.3%) | 2026-12-27 |
| 95 | moneyline | `follow_move` | FanDuel moved this way | 566-580 (-8.9%) | -11.5u | 321-205 (-3.8%) | 24-23 (-26.8%) | 20-26 (-40.7%) | 2026-11-21 |
| 96 | total | `public_75` | 75%+ of tickets on this side | 20-23 (-11.7%) | +0.8u | 582-574 (-4.5%) | 25-24 (-3.2%) | 21-21 (-5.4%) | 2026-12-27 |
| 97 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 75-203 (-9.8%) | -1.6u | 39-77 (+17.1%) | 3-10 (+0.5%) | 2-9 (-23.5%) | 2026-11-21 |
| 98 | moneyline | `money_moving` | money shifting this way | 503-640 (-12.1%) | -6.5u | 214-321 (-8.3%) | 26-23 (-17.5%) | 25-21 (-8.7%) | 2026-11-21 |
| 99 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 152-391 (-12.3%) | -11.1u | 54-110 (-1.5%) | 4-19 (-50.0%) | 3-18 (-57.8%) | 2026-11-21 |
| 100 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 97-253 (-12.8%) | -12.6u | 39-80 (+1.9%) | 2-14 (-64.9%) | 2-11 (-56.4%) | 2026-11-21 |
| 101 | moneyline | `sharp_gap` | money % above ticket % | 498-650 (-12.6%) | -6.5u | 206-331 (-10.0%) | 25-25 (-23.4%) | 20-25 (-22.2%) | 2026-11-21 |
| 102 | moneyline | `consensus_gap` | FanDuel better than the other books | 336-279 (-12.8%) | -8.2u | 141-279 (-20.0%) | 22-27 (-37.2%) | 13-22 (-50.2%) | 2026-11-21 |
| 103 | spread | `public_65` | 65%+ of tickets on this side | 11-21 (-35.0%) | -4.8u | 316-355 (-10.6%) | 17-20 (-13.3%) | 11-18 (-28.0%) | 2026-12-27 |
| 104 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 83-308 (-28.8%) | -8.9u | 361-970 (-13.2%) | 10-41 (-38.4%) | 10-40 (-38.0%) | 2026-12-13 |
| 105 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 7-39 (-45.8%) | -11.1u | 316-1104 (-19.3%) | 7-40 (-46.4%) | 7-39 (-46.7%) | 2026-12-27 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 3-4 (-17.6%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 2-5 (-44.2%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 5-4 (+4.7%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 9-12 (-18.9%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 11-11 (-4.9%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 14-14 (-5.0%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 2-2 (-6.4%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 4-10 (-47.1%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 2-2 (-5.6%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 5-9 (-31.3%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 1-0 (+87.0%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-0 | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 0-2 (-100.0%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 1-1 (-19.9%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 39-7 (-5.8%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-30T19:00 | ARMY@HC | Holy Cross Crusaders ML +108 | `old_strong` 53-92 (+20.2%) | pin_move, pin_holding+good_number, pin_holding, justin_quiet_money+pin, justin_fade+line+pin, justin_quiet_money, justin_fade+line+pin+limit, justin_fade+line, money_delta, follow_move, pin_rlm, money_moving, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-30T21:00 | CAL@UNC | California Bears ML +168 | `old_strong` 53-92 (+20.2%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-30T21:30 | AMER@LEH | Lehigh Mountain Hawks ML +110 | `old_strong` 53-92 (+20.2%) | pin_move, pin_value, pin_holding+good_number, auto_consensus_gap+fade60+pin_hold, fade_public_75_84, auto_consensus_gap+fade60+fd_ok, auto_pin_value+fade60+pin_hold, pin_holding, justin_quiet_money+pin, justin_fade+line+pin, justin_quiet_money, justin_fade+line+pin+limit, justin_fade+line, follow_move, money_moving, rlm_quiet, sharp_gap, consensus_gap, fade_public_65 | yes |
| COOLING | 2026-12-30T23:00 | SJU@PROV | Providence Friars ML +136 | `old_strong` 53-92 (+20.2%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-30T23:00 | AKR@MASS | Massachusetts Minutemen ML +136 | `old_strong` 53-92 (+20.2%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T00:00 | SLU@FOR | Fordham Rams ML +188 | `old_strong` 53-92 (+20.2%) | pin_move, pin_holding+good_number, auto_consensus_gap+fade60+pin_hold, auto_consensus_gap+fade60+fd_ok, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T00:00 | COLG@BUCK | Bucknell Bison ML +120 | `old_strong` 53-92 (+20.2%) | pin_move, pin_holding+good_number, pin_holding, justin_quiet_money+pin, justin_fade+line+pin, justin_quiet_money, justin_fade+line, money_delta, follow_move, pin_rlm, money_moving, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T01:00 | XAV@GTWN | Georgetown Hoyas ML +104 | `old_strong` 53-92 (+20.2%) | pin_move, fade_public_65_74, pin_holding+good_number, pin_holding, justin_quiet_money+pin, justin_fade+line+pin, justin_quiet_money, justin_fade+line, money_delta, follow_move, money_moving, rlm_quiet, sharp_gap, fade_public_65 | yes |
| COOLING | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles ML +390 | `old_strong` 53-92 (+20.2%) | pin_move, pin_holding, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| LEAD | 2026-12-31T00:00 | RICH@GMU | Under 142.5 (-106) | `old_strong` 90-64 (+12.3%) | pin_rlm, money_delta, rlm_ratio, pin_holding, justin_quiet_money+pin, justin_quiet_money, fade_public_85_100, pin_move, follow_move, fade_public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T00:30 | DUKE@GT | Under 153.5 (-110) | `old_strong` 90-64 (+12.3%) | pin_rlm, rlm_ratio, pin_holding, justin_fade+line+pin, justin_quiet_money+pin, justin_quiet_money, fade_public_85_100, justin_fade+line, pin_move, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T02:30 | ECU@MEM | Under 157.5 (-110) | `old_strong` 90-64 (+12.3%) | consensus_gap, pin_value, pin_holding, pin_holding+good_number, justin_fade+line+pin, justin_fade+line, fade_public_65_74, pin_move, follow_move, rlm_quiet, fade_public_65 | yes |
| LEAD | 2026-12-31T01:00 | CSU@WIS | Wisconsin Badgers -10.5 (-110) | `pin_rlm` 59-41 (+12.4%) | pin_holding, fade_public_65, old_strong, justin_quiet_money+pin, justin_quiet_money, pin_holding+good_number, fade_public_85_100, justin_fade+line+pin, justin_fade+line+pin+limit, justin_fade+line, follow_move, pin_move, rlm_ratio, rlm_quiet, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T18:00 | CHAT@WCU | Chattanooga Mocs +2.5 (-105) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, fade_public_50_59, money_level, pin_move, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T21:00 | CAL@UNC | California Bears +4.5 (-102) | `pin_holding` 20-13 (+15.1%) | with_public_50_59, money_level, pin_move | yes |
| COOLING | 2026-12-30T21:00 | ORE@OSU | Ohio State Buckeyes -8.5 (-118) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, with_public_60_64, pin_value, money_level, pin_move, consensus_gap, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T21:00 | LAF@NAVY | Navy Midshipmen +1.5 (-120) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, mined_sharp_steady_low_total, with_public_65_74, pin_value, money_level, pin_move, consensus_gap, money_moving, sharp_gap, public_65 | yes |
| COOLING | 2026-12-30T21:30 | AMER@LEH | Lehigh Mountain Hawks +2.5 (-120) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, with_public_65_74, pin_value, money_level, follow_move, pin_move, consensus_gap, money_moving, sharp_gap, public_65 | yes |
| COOLING | 2026-12-30T23:00 | SJU@PROV | Providence Friars +3.5 (-110) | `pin_holding` 20-13 (+15.1%) | fade_public_65, pin_holding+good_number, fade_public_85_100, pin_value, pin_move | yes |
| COOLING | 2026-12-30T23:00 | NIU@YSU | Northern Illinois Huskies -1.5 (-114) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, pin_value, pin_move |  |
| COOLING | 2026-12-31T00:00 | DAV@DUQ | Davidson Wildcats -3.5 (-110) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, pin_value, pin_move |  |
| COOLING | 2026-12-31T00:00 | LAS@DAY | La Salle Explorers +10.5 (-102) | `pin_holding` 20-13 (+15.1%) | fade_public_65, pin_holding+good_number, fade_public_85_100, pin_move, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T00:00 | COLG@BUCK | Bucknell Bison +2.5 (-105) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, follow_move, pin_move |  |
| COOLING | 2026-12-31T00:00 | RICH@GMU | George Mason Patriots -8.5 (-110) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, pin_value, pin_move |  |
| COOLING | 2026-12-31T00:30 | DUKE@GT | Duke Blue Devils -20.5 (-110) | `pin_holding` 20-13 (+15.1%) | old_strong, fade_public_60_64, justin_fade+line+pin, justin_fade+line, follow_move, pin_move, rlm_quiet, money_delta | yes |
| COOLING | 2026-12-31T01:00 | XAV@GTWN | Georgetown Hoyas +1.5 (-110) | `pin_holding` 20-13 (+15.1%) | pin_holding+good_number, follow_move, pin_move |  |
| COOLING | 2026-12-31T02:00 | MORE@UTM | Morehead State Eagles +9.5 (-102) | `pin_holding` 20-13 (+15.1%) | fade_public_65, old_strong, fade_public_85_100, justin_fade+line+pin, justin_fade+line, follow_move, pin_move, rlm_quiet | yes |
| LEAD | 2026-12-30T21:00 | HALL@DEP | DePaul Blue Demons -4.5 (-120) | `fade_public_65` 92-73 (+6.6%) | fade_public_65_74, justin_fade+line, pin_value, follow_move, rlm_quiet | yes |
| LEAD | 2026-12-30T21:00 | LAF@NAVY | Lafayette Leopards -1.5 (-102) | `fade_public_65` 92-73 (+6.6%) | fade_public_65_74, justin_fade+line, follow_move, rlm_quiet | yes |
| LEAD | 2026-12-30T21:30 | AMER@LEH | American Eagles -2.5 (-102) | `fade_public_65` 92-73 (+6.6%) | fade_public_65_74 | yes |
| LEAD | 2026-12-30T23:00 | USC@PUR | Purdue Boilermakers -2.5 (-114) | `fade_public_65` 92-73 (+6.6%) | fade_public_65_74, justin_quiet_money, follow_move, rlm_ratio, money_moving, sharp_gap | yes |
| LEAD | 2026-12-30T23:00 | FUR@VMI | VMI Keydets +6.5 (-106) | `fade_public_65` 92-73 (+6.6%) | fade_public_75_84, justin_fade+line, follow_move, rlm_quiet, money_delta | yes |
| LEAD | 2026-12-30T23:00 | TNTC@WOF | Wofford Terriers +11.5 (-120) | `fade_public_65` 92-73 (+6.6%) | fade_public_75_84, pin_value, consensus_gap | yes |
| LEAD | 2026-12-31T00:00 | URI@JOES | Saint Joseph's (PA) Hawks -6.5 (-110) | `fade_public_65` 92-73 (+6.6%) | fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, money_delta | yes |
| LEAD | 2026-12-31T00:00 | CIT@UNCG | The Citadel Bulldogs +7.5 (-115) | `fade_public_65` 92-73 (+6.6%) | fade_public_85_100, money_delta, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T00:00 | WRST@CLEV | Cleveland State Vikings +11.5 (-106) | `fade_public_65` 92-73 (+6.6%) | fade_public_75_84, pin_value | yes |
| LEAD | 2026-12-31T01:00 | STET@UALR | Little Rock Trojans -8.5 (-114) | `fade_public_65` 92-73 (+6.6%) | fade_public_85_100, justin_fade+line, follow_move, rlm_quiet | yes |
| LEAD | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers -16.5 (-120) | `fade_public_65` 92-73 (+6.6%) | fade_public_75_84, pin_value, money_delta, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T19:00 | TEM@RICE | Temple Owls ML -122 | `pin_move` 247-270 (+4.9%) | pin_holding+good_number, with_public_65_74, pin_holding, money_level, public_65, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T21:00 | LAF@NAVY | Navy Midshipmen ML -108 | `pin_move` 247-270 (+4.9%) | pin_holding+good_number, with_public_50_59, pin_holding, money_level, money_moving, sharp_gap, consensus_gap | yes |
| COOLING | 2026-12-30T23:00 | TNTC@WOF | Tennessee Tech Golden Eagles ML -670 | `pin_move` 247-270 (+4.9%) | pin_holding, with_public_85_100, money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-30T23:00 | NIU@YSU | Northern Illinois Huskies ML -122 | `pin_move` 247-270 (+4.9%) | pin_value, pin_holding+good_number, with_public_60_64, pin_holding, money_level, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| COOLING | 2026-12-31T00:00 | DAV@DUQ | Davidson Wildcats ML -160 | `pin_move` 247-270 (+4.9%) | pin_value, pin_holding+good_number, pin_holding, with_public_85_100, money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T00:00 | IUIN@NKU | IU Indianapolis Jaguars ML +116 | `pin_move` 247-270 (+4.9%) | pin_holding, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T00:00 | WRST@CLEV | Wright State Raiders ML -710 | `pin_move` 247-270 (+4.9%) | pin_holding+good_number, pin_holding, with_public_85_100, money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2026-12-31T01:00 | CSU@WIS | Wisconsin Badgers ML -580 | `pin_move` 247-270 (+4.9%) | pin_holding+good_number, pin_holding, with_public_85_100, money_level, public_75, public_65, follow_move | yes |
| COOLING | 2026-12-30T19:00 | TEM@RICE | Under 152.5 (-110) | `consensus_gap` 168-137 (+4.2%) | pin_value, fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T21:00 | ORE@OSU | Over 160.5 (-110) | `consensus_gap` 168-137 (+4.2%) | pin_value, pin_holding, pin_holding+good_number, with_public_65_74, pin_move, follow_move, sharp_gap, money_moving, money_level, public_65 | yes |
| COOLING | 2026-12-30T21:30 | AMER@LEH | Under 142.5 (-110) | `consensus_gap` 168-137 (+4.2%) | pin_value, money_delta, mined_swing_quiet_game, fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T23:00 | ETSU@MER | Under 154.5 (-110) | `consensus_gap` 168-137 (+4.2%) | money_delta, fade_public_60_64 | yes |
| COOLING | 2026-12-31T02:00 | LINW@SIUE | Over 137.5 (-115) | `consensus_gap` 168-137 (+4.2%) | pin_value, pin_holding, pin_holding+good_number, with_public_85_100, pin_move, money_level, public_65, public_75 | yes |
| COOLING | 2026-12-31T02:00 | MORE@UTM | Over 141.5 (-110) | `consensus_gap` 168-137 (+4.2%) | pin_value, pin_holding, pin_holding+good_number, with_public_85_100, pin_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-30T18:00 | CHAT@WCU | Under 149.5 (-114) | `pin_value` 383-319 (+3.5%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-30T19:00 | STAN@ND | Over 141.5 (-110) | `pin_value` 383-319 (+3.5%) | pin_holding, pin_holding+good_number, with_public_85_100, pin_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-30T19:00 | ARMY@HC | Over 143.5 (-110) | `pin_value` 383-319 (+3.5%) | pin_holding, pin_holding+good_number, with_public_85_100, pin_move, follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-30T21:00 | CAL@UNC | Under 156.5 (-110) | `pin_value` 383-319 (+3.5%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2026-12-30T21:00 | LAF@NAVY | Over 133.5 (-110) | `pin_value` 383-319 (+3.5%) | with_public_85_100, follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-30T23:00 | SJU@PROV | Over 152.5 (-115) | `pin_value` 383-319 (+3.5%) | - | yes |
| LEAD | 2026-12-30T23:00 | TNTC@WOF | Under 173.5 (-110) | `pin_value` 383-319 (+3.5%) | pin_holding, pin_holding+good_number, with_public_85_100, pin_move, follow_move, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-30T23:00 | NIU@YSU | Over 146.5 (-110) | `pin_value` 383-319 (+3.5%) | pin_holding, pin_holding+good_number, with_public_85_100, pin_move, follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-30T23:00 | AKR@MASS | Under 152.5 (-105) | `pin_value` 383-319 (+3.5%) | money_delta, mined_swing_quiet_game, fade_public_65_74, fade_public_65, sharp_gap, money_moving, money_level | yes |
| LEAD | 2026-12-31T00:00 | DAV@DUQ | Under 136.5 (-110) | `pin_value` 383-319 (+3.5%) | fade_public_85_100, fade_public_65 | yes |
| LEAD | 2026-12-31T00:00 | SLU@FOR | Under 153.5 (-105) | `pin_value` 383-319 (+3.5%) | pin_holding, pin_holding+good_number, fade_public_50_59, justin_quiet_money+pin, justin_quiet_money, pin_move, follow_move, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T00:00 | LAS@DAY | Over 144.5 (-110) | `pin_value` 383-319 (+3.5%) | pin_holding, pin_holding+good_number, with_public_85_100, pin_move, follow_move, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-31T00:00 | COLG@BUCK | Over 137.5 (-115) | `pin_value` 383-319 (+3.5%) | with_public_85_100, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-31T00:00 | RICH@GMU | Over 142.5 (-114) | `pin_value` 383-319 (+3.5%) | with_public_85_100, public_65, public_75 | yes |
| LEAD | 2026-12-31T00:30 | DUKE@GT | Over 153.5 (-110) | `pin_value` 383-319 (+3.5%) | with_public_85_100, money_level, public_65, public_75 | yes |
| LEAD | 2026-12-31T01:00 | CSU@WIS | Under 148.5 (-110) | `pin_value` 383-319 (+3.5%) | pin_holding, pin_holding+good_number, fade_public_85_100, pin_move, fade_public_65 | yes |
| LEAD | 2026-12-30T19:00 | BU@L-MD | Under 139.5 (-114) | `money_delta` 264-230 (+2.4%) | rlm_ratio, justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-30T21:00 | LAF@NAVY | Under 133.5 (-110) | `money_delta` 264-230 (+2.4%) | fade_public_85_100, fade_public_65 | yes |
| LEAD | 2026-12-30T23:00 | USC@PUR | Under 143.5 (-105) | `money_delta` 264-230 (+2.4%) | rlm_ratio, justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T00:00 | URI@JOES | Under 141.5 (-105) | `money_delta` 264-230 (+2.4%) | rlm_ratio, justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T00:00 | LAS@DAY | Under 144.5 (-110) | `money_delta` 264-230 (+2.4%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T00:30 | TULN@UAB | Under 150.5 (-105) | `money_delta` 264-230 (+2.4%) | fade_public_75_84, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T01:00 | VCU@SBON | Under 147.5 (-114) | `money_delta` 264-230 (+2.4%) | fade_public_85_100, fade_public_65 | yes |
| LEAD | 2026-12-31T01:00 | USF@TLSA | Under 156.5 (-110) | `money_delta` 264-230 (+2.4%) | mined_swing_quiet_game, fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T01:00 | STET@UALR | Under 156.5 (-110) | `money_delta` 264-230 (+2.4%) | rlm_ratio, justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T01:00 | XAV@GTWN | Under 158.5 (-110) | `rlm_ratio` 207-185 (+1.3%) | justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T02:00 | LINW@SIUE | Under 137.5 (-105) | `rlm_ratio` 207-185 (+1.3%) | justin_quiet_money, fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T18:00 | CHAT@WCU | Over 149.5 (-106) | `pin_holding` 18-15 (+4.7%) | with_public_85_100, pin_move, follow_move, money_level, public_65, public_75 | yes |
| COOLING | 2026-12-31T00:00 | DAV@DUQ | Over 136.5 (-110) | `pin_holding` 18-15 (+4.7%) | with_public_85_100, pin_move, follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| COOLING | 2026-12-31T00:00 | IUIN@NKU | Over 160.5 (-115) | `pin_holding` 18-15 (+4.7%) | pin_holding+good_number, fade_public_50_59, pin_move, sharp_gap, money_moving, money_level | yes |
| COOLING | 2026-12-30T23:00 | TNTC@WOF | Wofford Terriers ML +480 | `pin_value` 27-67 (+1.4%) | auto_consensus_gap+fade60+pin_hold, auto_consensus_gap+fade60+fd_ok, auto_pin_value+fade60+pin_hold, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T00:00 | LAS@DAY | La Salle Explorers ML +500 | `pin_value` 27-67 (+1.4%) | auto_consensus_gap+fade60+pin_hold, auto_consensus_gap+fade60+fd_ok, auto_pin_value+fade60+pin_hold, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| COOLING | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates ML +1100 | `pin_value` 27-67 (+1.4%) | auto_pin_value+fade60+pin_hold, justin_fade+line, follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-30T19:00 | TEM@RICE | Rice Owls ML +104 | `fade_public_65_74` 2-0 (+110.0%) | money_delta, fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | RMU@PFW | Robert Morris Colonials ML -100 | `fade_public_65_74` 2-0 (+110.0%) | justin_fade+line, money_delta, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-31T01:00 | LOU@VT | Virginia Tech Hokies ML +102 | `fade_public_65_74` 2-0 (+110.0%) | money_level, money_delta, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-31T01:00 | LOU@VT | Under 147.5 (-105) | `fade_public_75_84` 12-9 (+10.3%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T23:00 | USC@PUR | Purdue Boilermakers ML -150 | `with_public_50_59` 1-0 (+87.0%) | follow_move | yes |
| TRIAL | 2026-12-31T00:00 | MILW@DET | Under 153.5 (-105) | `fade_public_50_59` 4-3 (+9.6%) | sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T21:00 | CAL@UNC | Over 156.5 (-110) | `with_public_65_74` 5-4 (+4.7%) | pin_move, follow_move, sharp_gap, money_moving, money_level, public_65 | yes |
| TRIAL | 2026-12-30T23:00 | FUR@VMI | Over 154.5 (-110) | `with_public_65_74` 5-4 (+4.7%) | follow_move, sharp_gap, money_moving, money_level, public_65 | yes |
| TRIAL | 2026-12-30T23:00 | AKR@MASS | Over 152.5 (-115) | `with_public_65_74` 5-4 (+4.7%) | follow_move, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | WRST@CLEV | Over 149.5 (-110) | `with_public_65_74` 5-4 (+4.7%) | follow_move, money_level, public_65 | yes |
| TRIAL | 2026-12-31T02:30 | ECU@MEM | Over 157.5 (-110) | `with_public_65_74` 5-4 (+4.7%) | sharp_gap, money_moving, money_level, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | WRST@CLEV | Cleveland State Vikings ML +520 | `auto_consensus_gap+fade60+pin_hold` 1-1 (+12.5%) | auto_consensus_gap+fade60+fd_ok, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-30T18:00 | CHAT@WCU | Chattanooga Mocs ML +120 | `fade_public_75_84` 1-1 (+12.5%) | money_delta, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | MILW@DET | Detroit Mercy Titans ML +125 | `fade_public_75_84` 1-1 (+12.5%) | justin_quiet_money, money_level, follow_move, money_moving, rlm_ratio, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | GB@OAK | Green Bay Phoenix ML +126 | `fade_public_75_84` 1-1 (+12.5%) | money_level, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2026-12-30T19:00 | BU@L-MD | Loyola (MD) Greyhounds +10.5 (-110) | `fade_public_50_59` 14-14 (-3.8%) | follow_move, consensus_gap, rlm_quiet, money_delta | yes |
| TRIAL | 2026-12-30T19:00 | ARMY@HC | Army Black Knights -2.5 (-102) | `fade_public_50_59` 14-14 (-3.8%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T19:00 | NHC@NEB | New Haven Chargers +37.5 (-102) | `fade_public_50_59` 14-14 (-3.8%) | - | yes |
| TRIAL | 2026-12-30T19:00 | TEM@RICE | Temple Owls -1.5 (-110) | `fade_public_50_59` 14-14 (-3.8%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T21:00 | CAL@UNC | North Carolina Tar Heels -4.5 (-120) | `fade_public_50_59` 14-14 (-3.8%) | pin_value, money_delta, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T19:00 | STAN@ND | Stanford Cardinal +5.5 (-110) | `fade_public_60_64` 2-2 (-2.8%) | - | yes |
| TRIAL | 2026-12-30T21:00 | ORE@OSU | Oregon Ducks +8.5 (-104) | `fade_public_60_64` 2-2 (-2.8%) | justin_fade+line, follow_move, rlm_quiet, money_delta | yes |
| TRIAL | 2026-12-30T23:00 | ETSU@MER | Mercer Bears ML -111 | `with_public_60_64` 0-0 | money_level, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| TRIAL | 2026-12-30T23:00 | ETSU@MER | East Tennessee State Buccaneers ML -108 | `fade_public_60_64` 0-0 | money_delta | yes |
| TRIAL | 2026-12-30T23:00 | NIU@YSU | Youngstown State Penguins ML +104 | `fade_public_60_64` 0-0 | - | yes |
| TRIAL | 2026-12-30T19:00 | STAN@ND | Under 141.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | justin_fade+line, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-30T19:00 | ARMY@HC | Under 143.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T19:00 | NHC@NEB | Under 141.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T21:00 | HALL@DEP | Under 129.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T23:00 | TNTC@WOF | Over 173.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T23:00 | NIU@YSU | Under 146.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | RMU@PFW | Under 137.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | COLG@BUCK | Under 137.5 (-105) | `fade_public_85_100` 11-11 (-4.5%) | pin_move, fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | CIT@UNCG | Under 141.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | GB@OAK | Under 149.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T01:00 | GW@L-IL | Under 141.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | justin_fade+line, follow_move, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2026-12-31T02:00 | MORE@UTM | Under 141.5 (-110) | `fade_public_85_100` 11-11 (-4.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T23:00 | FUR@VMI | Furman Paladins -6.5 (-114) | `with_public_75_84` 2-2 (-5.6%) | public_75, money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-30T23:00 | TNTC@WOF | Tennessee Tech Golden Eagles -11.5 (-102) | `with_public_75_84` 2-2 (-5.6%) | public_75, money_level, follow_move, pin_move, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | WRST@CLEV | Wright State Raiders -11.5 (-114) | `with_public_75_84` 2-2 (-5.6%) | public_75, money_level, follow_move, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T02:30 | ECU@MEM | East Carolina Pirates +16.5 (-102) | `with_public_75_84` 2-2 (-5.6%) | public_75, money_level, follow_move, pin_move, public_65 | yes |
| TRIAL | 2026-12-30T19:00 | BU@L-MD | Over 139.5 (-106) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-30T19:00 | NHC@NEB | Over 141.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-30T19:00 | TEM@RICE | Over 152.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | follow_move, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-30T21:00 | HALL@DEP | Over 129.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-30T21:30 | AMER@LEH | Over 142.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | follow_move, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-30T23:00 | USC@PUR | Over 143.5 (-115) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T00:00 | URI@JOES | Over 141.5 (-115) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T00:00 | RMU@PFW | Over 137.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T00:00 | CIT@UNCG | Over 141.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T00:00 | GB@OAK | Over 149.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | XAV@GTWN | Over 158.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | CSU@WIS | Over 148.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | VCU@SBON | Over 147.5 (-106) | `with_public_85_100` 11-11 (-4.9%) | follow_move, sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | GW@L-IL | Over 141.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | USF@TLSA | Over 156.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | STET@UALR | Over 156.5 (-110) | `with_public_85_100` 11-11 (-4.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-30T19:00 | STAN@ND | Notre Dame Fighting Irish -5.5 (-110) | `with_public_60_64` 2-2 (-6.4%) | pin_value, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T00:30 | DUKE@GT | Georgia Tech Yellow Jackets +20.5 (-110) | `with_public_60_64` 2-2 (-6.4%) | pin_value, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T18:00 | CHAT@WCU | Western Carolina Catamounts -2.5 (-115) | `with_public_50_59` 14-14 (-5.0%) | - | yes |
| TRIAL | 2026-12-30T19:00 | BU@L-MD | Boston University Terriers -10.5 (-110) | `with_public_50_59` 14-14 (-5.0%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T19:00 | ARMY@HC | Holy Cross Crusaders +2.5 (-120) | `with_public_50_59` 14-14 (-5.0%) | - | yes |
| TRIAL | 2026-12-30T19:00 | NHC@NEB | Nebraska Cornhuskers -37.5 (-120) | `with_public_50_59` 14-14 (-5.0%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-30T19:00 | TEM@RICE | Rice Owls +1.5 (-110) | `with_public_50_59` 14-14 (-5.0%) | - | yes |
| TRIAL | 2026-12-30T18:00 | CHAT@WCU | Western Carolina Catamounts ML -142 | `with_public_75_84` 1-1 (-19.9%) | money_level, public_75, public_65, follow_move | yes |
| TRIAL | 2026-12-30T21:30 | AMER@LEH | American Eagles ML -132 | `with_public_75_84` 1-1 (-19.9%) | money_level, public_75, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | MILW@DET | Milwaukee Panthers ML -150 | `with_public_75_84` 1-1 (-19.9%) | public_75, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | GB@OAK | Oakland Golden Grizzlies ML -150 | `with_public_75_84` 1-1 (-19.9%) | public_75, public_65, follow_move | yes |
| TRIAL | 2026-12-31T00:00 | SLU@FOR | Over 153.5 (-115) | `with_public_50_59` 3-4 (-17.6%) | money_level | yes |
| TRIAL | 2026-12-31T00:00 | MILW@DET | Over 153.5 (-115) | `with_public_50_59` 3-4 (-17.6%) | follow_move, money_level | yes |
| TRIAL | 2026-12-31T00:00 | IUIN@NKU | Under 160.5 (-105) | `with_public_50_59` 3-4 (-17.6%) | follow_move | yes |
| TRIAL | 2026-12-30T21:00 | ORE@OSU | Under 160.5 (-110) | `fade_public_65_74` 4-5 (-15.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-30T23:00 | FUR@VMI | Under 154.5 (-110) | `fade_public_65_74` 4-5 (-15.5%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T00:00 | WRST@CLEV | Under 149.5 (-110) | `fade_public_65_74` 4-5 (-15.5%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T21:00 | LAF@NAVY | Lafayette Leopards ML -111 | `fade_public_50_59` 0-1 (-100.0%) | follow_move, rlm_quiet | yes |
| TRIAL | 2026-12-30T23:00 | USC@PUR | USC Trojans ML +125 | `fade_public_50_59` 0-1 (-100.0%) | money_level, money_moving, sharp_gap, consensus_gap | yes |
| TRIAL | 2026-12-30T21:00 | HALL@DEP | Seton Hall Pirates +4.5 (-102) | `mined_sharp_steady_low_total` 3-5 (-29.6%) | with_public_65_74, money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T00:30 | TULN@UAB | Over 150.5 (-115) | `with_public_75_84` 9-12 (-18.9%) | money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T01:00 | LOU@VT | Over 147.5 (-115) | `with_public_75_84` 9-12 (-18.9%) | sharp_gap, money_moving, money_level, public_65, public_75 | yes |
| TRIAL | 2026-12-31T00:00 | RMU@PFW | Purdue Fort Wayne Mastodons ML -120 | `with_public_65_74` 0-2 (-100.0%) | money_level, public_65, money_moving, sharp_gap | yes |
| TRIAL | 2026-12-31T01:00 | LOU@VT | Louisville Cardinals ML -122 | `with_public_65_74` 0-2 (-100.0%) | public_65, follow_move | yes |
| TRIAL | 2026-12-31T01:00 | XAV@GTWN | Xavier Musketeers ML -122 | `with_public_65_74` 0-2 (-100.0%) | money_level, public_65 | yes |
| TRIAL | 2026-12-30T23:00 | ETSU@MER | Over 154.5 (-110) | `with_public_60_64` 2-5 (-44.2%) | follow_move, sharp_gap, money_moving, money_level | yes |
| TRIAL | 2026-12-30T23:00 | SJU@PROV | St. John's Red Storm -3.5 (-110) | `public_75` 7-11 (-25.6%) | with_public_85_100, money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | URI@JOES | Rhode Island Rams +6.5 (-110) | `public_75` 7-11 (-25.6%) | with_public_85_100, money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | LAS@DAY | Dayton Flyers -10.5 (-120) | `public_75` 7-11 (-25.6%) | with_public_85_100, money_level, public_65 | yes |
| TRIAL | 2026-12-31T00:00 | CIT@UNCG | UNC Greensboro Spartans -7.5 (-105) | `public_75` 7-11 (-25.6%) | with_public_85_100, money_level, follow_move, public_65 | yes |
| TRIAL | 2026-12-31T01:00 | CSU@WIS | Colorado State Rams +10.5 (-110) | `public_75` 7-11 (-25.6%) | with_public_85_100, money_level, public_65 | yes |
| TRIAL | 2026-12-31T01:00 | STET@UALR | Stetson Hatters +8.5 (-106) | `public_75` 7-11 (-25.6%) | with_public_85_100, money_level, public_65 | yes |
| TRIAL | 2026-12-31T02:00 | MORE@UTM | Tennessee-Martin Skyhawks -9.5 (-120) | `public_75` 7-11 (-25.6%) | with_public_85_100, pin_value, money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2026-12-30T23:00 | USC@PUR | USC Trojans +2.5 (-106) | `with_public_65_74` 4-10 (-47.1%) | money_level, public_65 | yes |
| TRIAL | 2026-12-30T21:00 | ORE@OSU | Oregon Ducks ML +350 | `justin_quiet_money` 1-8 (-63.9%) | money_level, money_delta, follow_move, pin_rlm, money_moving, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T00:00 | RICH@GMU | Richmond Spiders ML +290 | `justin_quiet_money` 1-8 (-63.9%) | justin_fade+line, follow_move, money_moving, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave ML +172 | `justin_quiet_money` 1-8 (-63.9%) | justin_fade+line, money_delta, follow_move, money_moving, rlm_quiet, rlm_ratio, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-30T19:00 | BU@L-MD | Loyola (MD) Greyhounds ML +420 | `justin_fade+line` 3-17 (-55.5%) | follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-30T23:00 | FUR@VMI | VMI Keydets ML +230 | `justin_fade+line` 3-17 (-55.5%) | follow_move, rlm_quiet, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| TRIAL | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies ML +195 | `justin_fade+line` 3-17 (-55.5%) | follow_move, rlm_quiet, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T01:00 | USF@TLSA | Tulsa Golden Hurricane -3.5 (-120) | `pin_value` 326-285 (-0.3%) | - |  |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars -5.5 (-120) | `pin_value` 326-285 (-0.3%) | - | yes |
| BENCH | 2026-12-30T23:00 | SJU@PROV | Under 152.5 (-105) | `follow_move` 604-572 (-1.8%) | sharp_gap, money_moving, money_level | yes |
| BENCH | 2026-12-30T23:00 | ETSU@MER | Mercer Bears -1.5 (-100) | `follow_move` 490-474 (-2.5%) | - |  |
| BENCH | 2026-12-31T00:00 | MILW@DET | Detroit Mercy Titans +2.5 (-105) | `follow_move` 490-474 (-2.5%) | - |  |
| BENCH | 2026-12-31T00:00 | RMU@PFW | Robert Morris Colonials +1.5 (-110) | `follow_move` 490-474 (-2.5%) | - |  |
| BENCH | 2026-12-31T00:30 | TULN@UAB | Tulane Green Wave +4.5 (-102) | `follow_move` 490-474 (-2.5%) | - |  |
| BENCH | 2026-12-31T01:00 | VCU@SBON | St. Bonaventure Bonnies +5.5 (-105) | `follow_move` 490-474 (-2.5%) | - |  |
| BENCH | 2026-12-31T01:00 | GW@L-IL | George Washington Colonials -4.5 (-102) | `follow_move` 490-474 (-2.5%) | - |  |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | Lindenwood Lions +5.5 (-102) | `follow_move` 490-474 (-2.5%) | - | yes |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Fordham Rams +5.5 (-110) | `consensus_gap` 115-105 (-2.7%) | - |  |
| BENCH | 2026-12-31T00:00 | GB@OAK | Oakland Golden Grizzlies -2.5 (-120) | `consensus_gap` 115-105 (-2.7%) | - |  |
| BENCH | 2026-12-30T19:00 | STAN@ND | Notre Dame Fighting Irish ML -225 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T19:00 | BU@L-MD | Boston University Terriers ML -550 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T19:00 | ARMY@HC | Army Black Knights ML -130 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, consensus_gap | yes |
| BENCH | 2026-12-30T21:00 | CAL@UNC | North Carolina Tar Heels ML -205 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T21:00 | HALL@DEP | DePaul Blue Demons ML -200 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move | yes |
| BENCH | 2026-12-30T21:00 | ORE@OSU | Ohio State Buckeyes ML -450 | `with_public_85_100` 39-7 (-5.8%) | public_75, public_65 | yes |
| BENCH | 2026-12-30T23:00 | SJU@PROV | St. John's Red Storm ML -162 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2026-12-30T23:00 | FUR@VMI | Furman Paladins ML -285 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-30T23:00 | AKR@MASS | Akron Zips ML -162 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:00 | URI@JOES | Saint Joseph's (PA) Hawks ML -265 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move | yes |
| BENCH | 2026-12-31T00:00 | SLU@FOR | Saint Louis Billikens ML -225 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:00 | LAS@DAY | Dayton Flyers ML -690 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:00 | IUIN@NKU | Northern Kentucky Norse ML -138 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:00 | COLG@BUCK | Colgate Raiders ML -142 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, consensus_gap | yes |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | UNC Greensboro Spartans ML -300 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T00:00 | RICH@GMU | George Mason Patriots ML -375 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65 | yes |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Duke Blue Devils ML -4000 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65 | yes |
| BENCH | 2026-12-31T00:30 | TULN@UAB | UAB Blazers ML -210 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65 | yes |
| BENCH | 2026-12-31T01:00 | VCU@SBON | VCU Rams ML -235 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T01:00 | GW@L-IL | George Washington Colonials ML -176 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T01:00 | USF@TLSA | Tulsa Golden Hurricane ML -176 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T01:00 | STET@UALR | Little Rock Trojans ML -385 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move | yes |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | SIU-Edwardsville Cougars ML -245 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T02:00 | MORE@UTM | Tennessee-Martin Skyhawks ML -520 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T02:30 | ECU@MEM | Memphis Tigers ML -2500 | `with_public_85_100` 39-7 (-5.8%) | money_level, public_75, public_65, money_moving, sharp_gap | yes |
| BENCH | 2026-12-31T01:00 | CSU@WIS | Colorado State Rams ML +430 | `money_delta` 129-293 (-7.5%) | money_moving, sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T21:00 | HALL@DEP | Seton Hall Pirates ML +164 | `money_moving` 503-640 (-12.1%) | sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:00 | URI@JOES | Rhode Island Rams ML +215 | `money_moving` 503-640 (-12.1%) | sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:30 | DUKE@GT | Georgia Tech Yellow Jackets ML +1400 | `money_moving` 503-640 (-12.1%) | sharp_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-31T01:00 | STET@UALR | Stetson Hatters ML +310 | `money_moving` 503-640 (-12.1%) | sharp_gap, consensus_gap, fade_public_65, fade_public_85_100 | yes |
| BENCH | 2026-12-30T19:00 | STAN@ND | Stanford Cardinal ML +188 | `fade_public_65` 83-308 (-28.8%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:00 | DAV@DUQ | Duquesne Dukes ML +134 | `fade_public_65` 83-308 (-28.8%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T00:00 | CIT@UNCG | The Citadel Bulldogs ML +245 | `fade_public_65` 83-308 (-28.8%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T01:00 | GW@L-IL | Loyola (IL) Ramblers ML +142 | `fade_public_65` 83-308 (-28.8%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T01:00 | USF@TLSA | South Florida Bulls ML +146 | `fade_public_65` 83-308 (-28.8%) | fade_public_85_100 | yes |
| BENCH | 2026-12-31T02:00 | LINW@SIUE | Lindenwood Lions ML +202 | `fade_public_65` 83-308 (-28.8%) | fade_public_85_100 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
