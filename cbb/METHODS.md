# CBB methods, ranked

Generated 2027-01-02 01:58 UTC by `methods.py` from 2173 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (21)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 62-106 (+17.4%) | +2.9u | 81-143 (-2.0%) | 12-28 (-15.9%) | 11-23 (-14.2%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 96-66 (+13.9%) | +3.1u | 158-159 (-4.3%) | 14-13 (-0.3%) | 14-10 (+12.6%) | 2026-12-03 |
| 3 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 62-43 (+12.6%) | +6.7u | 25-24 (-2.5%) | 10-10 (-5.0%) | 10-7 (+12.0%) | 2026-11-21 |
| 4 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 145-111 (+8.7%) | +3.0u | 77-66 (+3.2%) | 10-9 (+0.7%) | 9-6 (+15.1%) | 2026-11-21 |
| 5 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 23-15 (+15.6%) | +1.2u | 193-178 (-0.5%) | 26-17 (+16.2%) | 22-13 (+20.5%) | 2026-12-27 |
| 6 | moneyline | `pin_move` | Pinnacle moved this way | 276-285 (+5.7%) | +1.7u | 104-106 (+1.8%) | 39-30 (+15.0%) | 34-28 (+7.0%) | 2026-11-21 |
| 7 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 28-21 (+9.7%) | +1.2u | 386-360 (-0.9%) | 35-35 (-4.2%) | 27-24 (+1.8%) | 2026-12-27 |
| 8 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 31-23 (+9.0%) | -4.8u COOLING | 365-372 (-5.7%) | 41-31 (+8.0%) | 35-23 (+14.0%) | 2026-12-27 |
| 9 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 33-25 (+8.4%) | +6.7u | 392-339 (+2.2%) | 41-32 (+7.1%) | 32-23 (+11.0%) | 2026-12-27 |
| 10 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 41-32 (+7.4%) | +4.7u | 501-457 (-0.1%) | 41-38 (-0.9%) | 38-31 (+5.2%) | 2026-12-27 |
| 11 | spread | `fade_public_65` | 65%+ of tickets on the other side | 111-91 (+5.1%) | +3.0u | 284-254 (+1.0%) | 49-43 (+1.7%) | 41-29 (+11.8%) | 2026-12-13 |
| 12 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 23-17 (+9.5%) | +1.1u | 224-226 (-4.8%) | 35-33 (-1.4%) | 23-17 (+10.1%) | 2026-12-27 |
| 13 | total | `consensus_gap` | FanDuel better than the other books | 176-146 (+3.3%) | -1.2u COOLING | 107-102 (-3.3%) | 53-54 (-6.2%) | 19-18 (-3.2%) | 2026-11-21 |
| 14 | total | `pin_value` | FanDuel's number better than Pinnacle's | 406-342 (+2.9%) | -1.1u COOLING | 181-161 (+0.5%) | 49-53 (-9.0%) | 45-36 (+5.4%) | 2026-11-21 |
| 15 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 221-191 (+2.9%) | +7.0u | 122-104 (+3.4%) | 25-29 (-11.5%) | 20-17 (+3.7%) | 2026-11-21 |
| 16 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 23-19 (+5.7%) | +3.1u | 292-307 (-6.3%) | 41-37 (+0.8%) | 28-25 (+2.1%) | 2026-12-27 |
| 17 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 37-31 (+3.7%) | -2.7u COOLING | 456-476 (-6.4%) | 47-35 (+9.3%) | 40-29 (+10.1%) | 2026-12-27 |
| 18 | total | `money_delta` | big money swing this way | 284-257 (+0.6%) | -0.9u COOLING | 147-135 (-0.2%) | 46-48 (-6.3%) | 30-31 (-5.8%) | 2026-11-21 |
| 19 | moneyline | `public_75` | 75%+ of tickets on this side | 100-28 (+0.3%) | +3.4u | 1203-396 (-4.0%) | 101-29 (+0.2%) | 100-28 (+0.4%) | 2026-12-27 |
| 20 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 34-31 (+0.5%) | -0.6u COOLING | 390-395 (-5.0%) | 41-30 (+11.1%) | 37-22 (+20.8%) | 2026-12-27 |
| 21 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 29-24 (+0.3%) | +1.5u | 266-297 (+2.8%) | 39-30 (+15.0%) | 28-22 (+3.7%) | 2026-12-27 |

## TRIAL (38)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 22 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 15-6 (+36.4%) | +6.7u | 123-100 (+5.6%) | 15-6 (+37.4%) | 15-5 (+44.5%) | 2026-12-27 |
| 23 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 6-0 (+86.6%) | +5.2u | 32-33 (-8.7%) | 4-3 (+7.3%) | 3-2 (+12.3%) | 2026-12-27 |
| 24 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 17-9 (+23.3%) | +8.9u | 138-133 (+4.1%) | 28-21 (+11.5%) | 18-12 (+4.7%) | 2026-12-27 |
| 25 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 15-9 (+20.1%) | +3.0u | 218-193 (+1.7%) | 12-12 (-4.2%) | 11-8 (+11.2%) | 2026-12-27 |
| 26 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 10-4 (+21.9%) | +3.1u | 99-80 (-4.6%) | 12-6 (+14.1%) | 9-4 (+19.1%) | 2026-12-27 |
| 27 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 11-8 (+12.7%) | +2.4u | 128-113 (+2.3%) | 17-17 (-3.4%) | 12-11 (+0.2%) | 2026-12-27 |
| 28 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 8-5 (+17.2%) | +2.2u | 92-79 (+2.9%) | 18-19 (-7.0%) | 6-6 (-3.8%) | 2026-12-27 |
| 29 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-6 (+12.4%) | +1.9u | 35-14 (+36.7%) | 19-17 (-0.1%) | 9-8 (+0.3%) | 2026-12-27 |
| 30 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 4-2 (+29.3%) | +1.8u | 66-73 (-8.9%) | 6-2 (+45.2%) | 5-2 (+38.7%) | 2026-12-27 |
| 31 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 5-3 (+18.8%) | +1.5u | 74-40 (+24.2%) | 15-15 (-4.9%) | 4-4 (-5.5%) | 2026-12-28 |
| 32 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 8-6 (+10.3%) | +1.4u | 96-76 (+7.1%) | 21-16 (+7.7%) | 9-4 (+32.1%) | 2026-12-27 |
| 33 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 9-7 (+9.0%) | +1.4u | 142-146 (-5.3%) | 12-12 (-3.8%) | 9-8 (+2.8%) | 2026-12-27 |
| 34 | total | `with_public_65_74` | 65-74% of tickets on this side | 16-13 (+4.3%) | +0.8u | 175-181 (-6.3%) | 42-28 (+13.9%) | 18-12 (+13.9%) | 2026-12-27 |
| 35 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 4-3 (+16.9%) | +1.2u | 38-35 (+5.0%) | 7-4 (+29.0%) | 5-1 (+71.7%) | 2026-12-27 |
| 36 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+98.0%) | +1.0u | 13-20 (-21.0%) | 4-5 (-12.5%) | 0-3 (-100.0%) | 2026-12-27 |
| 37 | total | `with_public_50_59` | 50-59% of tickets on this side | 15-13 (+2.2%) | +2.8u | 137-173 (-15.7%) | 20-21 (-6.6%) | 10-13 (-17.0%) | 2026-12-27 |
| 38 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 11-10 (+1.0%) | -0.8u | 148-170 (-10.9%) | 24-20 (+4.5%) | 8-10 (-15.2%) | 2026-12-27 |
| 39 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 7-6 (+2.2%) | +0.3u | 98-54 (+22.8%) | 3-8 (-48.3%) | 2-5 (-45.4%) | 2026-12-28 |
| 40 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 8-7 (+0.5%) | +0.1u | 84-50 (+18.6%) | 5-7 (-21.2%) | 5-6 (-14.4%) | 2026-12-28 |
| 44 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 6-11 (-6.1%) | -1.0u | 82-140 (+15.9%) | 7-14 (+0.8%) | 6-7 (+32.8%) | 2026-12-27 |
| 45 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 9-16 (-6.2%) | +1.0u | 99-157 (+21.0%) | 11-19 (+4.7%) | 10-17 (+1.1%) | 2026-12-27 |
| 46 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 3-6 (-12.2%) | -1.1u | 44-94 (+30.4%) | 10-15 (+22.6%) | 3-7 (-14.2%) | 2026-12-27 |
| 47 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 4-5 (-13.9%) | -1.2u | 71-55 (+8.5%) | 5-7 (-19.6%) | 4-4 (-4.1%) | 2026-12-27 |
| 48 | spread | `with_public_60_64` | 60-64% of tickets on this side | 10-11 (-11.0%) | -1.3u | 170-148 (+1.6%) | 20-24 (-13.7%) | 10-8 (+5.3%) | 2026-12-27 |
| 49 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 20-13 (+11.8%) | 5-4 (+2.4%) | 3-0 (+78.5%) | 2026-12-27 |
| 50 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 13-15 (-11.4%) | -4.7u | 173-137 (+6.6%) | 21-20 (-2.1%) | 13-10 (+7.9%) | 2026-12-27 |
| 51 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 3-4 (-24.3%) | -1.7u | 35-38 (-12.4%) | 4-7 (-32.6%) | 1-5 (-69.2%) | 2026-12-27 |
| 52 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 3-7 (-21.0%) | -2.1u | 44-109 (+28.0%) | 10-18 (+6.8%) | 1-6 (-58.9%) | 2026-12-27 |
| 53 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 13-16 (-14.2%) | -2.7u | 181-175 (-2.5%) | 28-42 (-23.3%) | 12-18 (-23.2%) | 2026-12-27 |
| 54 | spread | `with_public_75_84` | 75-84% of tickets on this side | 6-8 (-20.3%) | -2.9u | 76-96 (-16.4%) | 16-21 (-18.1%) | 4-9 (-42.1%) | 2026-12-27 |
| 55 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 1-3 (-51.2%) | -2.0u | 36-30 (+5.3%) | 2-4 (-36.9%) | 2-2 (-5.4%) | 2026-12-27 |
| 56 | spread | `with_public_85_100` | 85-100% of tickets on this side | 6-9 (-22.9%) | -3.4u | 14-35 (-45.3%) | 17-19 (-10.3%) | 8-9 (-9.7%) | 2026-12-27 |
| 57 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 6-14 (-20.2%) | -4.0u | 70-128 (+13.5%) | 10-18 (+4.7%) | 6-14 (-20.9%) | 2026-12-27 |
| 58 | total | `with_public_60_64` | 60-64% of tickets on this side | 5-8 (-26.5%) | -3.5u | 79-92 (-12.0%) | 19-18 (-2.0%) | 6-6 (-5.5%) | 2026-12-27 |
| 59 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 2-6 (-43.5%) | -3.5u | 26-81 (+33.0%) | 1-9 (-26.0%) | 0-6 (-100.0%) | 2026-12-27 |
| 60 | spread | `public_75` | 75%+ of tickets on this side | 12-17 (-21.6%) | -4.9u | 90-131 (-22.8%) | 24-28 (-12.5%) | 12-18 (-23.8%) | 2026-12-27 |
| 61 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 4-10 (-38.5%) | -5.4u | 80-99 (+0.3%) | 6-12 (-30.7%) | 4-9 (-35.4%) | 2026-12-27 |
| 62 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-6 (-100.0%) | -6.0u | 33-32 (+0.0%) | 3-4 (-19.3%) | 2-3 (-27.1%) | 2026-12-27 |

## BENCH (43)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 63 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 348-303 (-0.1%) | -3.2u | 163-150 (-2.5%) | 46-44 (-4.6%) | 43-23 (+21.8%) | 2026-11-21 |
| 64 | total | `pin_move` | Pinnacle moved this way | 452-413 (-0.3%) | -2.8u | 202-195 (-2.7%) | 44-44 (-4.5%) | 47-39 (+4.4%) | 2026-11-21 |
| 65 | total | `follow_move` | FanDuel moved this way | 647-599 (-0.8%) | +1.1u | 301-305 (-5.0%) | 82-67 (+5.3%) | 76-58 (+8.6%) | 2026-11-21 |
| 66 | spread | `old_strong` | 3 of the 5 original signals | 60-55 (-0.1%) | +4.9u | 77-78 (-4.3%) | 9-8 (+1.4%) | 9-5 (+23.6%) | 2026-12-03 |
| 67 | moneyline | `public_65` | 65%+ of tickets on this side | 103-32 (-1.0%) | +3.4u | 1238-434 (-4.4%) | 105-33 (-0.3%) | 101-33 (-2.7%) | 2026-12-27 |
| 68 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 266-254 (-1.6%) | +5.1u | 88-108 (-14.0%) | 43-38 (+1.8%) | 30-26 (+3.6%) | 2026-11-21 |
| 69 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 77-72 (-1.3%) | +4.9u | 42-44 (-6.8%) | 14-14 (-4.2%) | 13-8 (+18.3%) | 2026-11-21 |
| 70 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 25-23 (-0.2%) | +1.1u | 365-375 (-5.2%) | 38-48 (-15.0%) | 27-27 (-4.0%) | 2026-12-27 |
| 71 | spread | `money_level` | majority of the money | 684-641 (-1.9%) | -0.8u | 320-335 (-7.1%) | 73-72 (-4.7%) | 72-73 (-5.6%) | 2026-11-21 |
| 72 | spread | `follow_move` | FanDuel moved this way | 524-501 (-1.9%) | -2.6u | 250-266 (-7.5%) | 69-60 (+3.4%) | 58-51 (+2.3%) | 2026-11-21 |
| 73 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 134-130 (-2.0%) | +3.3u | 47-47 (-3.7%) | 22-18 (+6.3%) | 16-11 (+13.8%) | 2026-11-21 |
| 74 | total | `with_public_75_84` | 75-84% of tickets on this side | 21-19 (-0.6%) | +4.6u | 207-209 (-5.5%) | 41-39 (-2.8%) | 21-17 (+4.7%) | 2026-12-27 |
| 75 | spread | `pin_move` | Pinnacle moved this way | 423-404 (-2.2%) | -2.6u | 195-216 (-9.3%) | 50-38 (+8.4%) | 50-37 (+9.6%) | 2026-11-21 |
| 76 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 90-24 (-2.4%) | +1.5u | 1104-316 (-3.9%) | 98-24 (+2.3%) | 91-24 (-1.7%) | 2026-12-27 |
| 77 | spread | `consensus_gap` | FanDuel better than the other books | 119-109 (-2.9%) | -1.5u | 86-75 (-1.0%) | 46-40 (-1.3%) | 20-10 (+23.6%) | 2026-11-21 |
| 78 | total | `public_65` | 65%+ of tickets on this side | 60-57 (-2.7%) | +2.8u | 757-755 (-4.9%) | 80-68 (+2.8%) | 66-56 (+2.6%) | 2026-12-27 |
| 79 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 29-74 (-3.1%) | -6.6u | 18-55 (+13.5%) | 6-12 (-12.1%) | 1-8 (-79.8%) | 2026-11-21 |
| 80 | spread | `money_delta` | big money swing this way | 221-220 (-4.4%) | -0.7u | 125-128 (-5.6%) | 36-36 (-4.3%) | 35-25 (+11.9%) | 2026-11-21 |
| 81 | spread | `money_moving` | money shifting this way | 655-651 (-4.6%) | +6.7u | 326-321 (-4.2%) | 73-73 (-5.1%) | 79-65 (+4.5%) | 2026-11-21 |
| 82 | total | `public_75` | 75%+ of tickets on this side | 44-44 (-5.0%) | +0.8u | 582-574 (-4.5%) | 66-58 (+1.1%) | 48-44 (-1.0%) | 2026-12-27 |
| 83 | spread | `sharp_gap` | money % above ticket % | 651-655 (-5.1%) | +6.7u | 329-318 (-3.3%) | 70-76 (-8.9%) | 78-65 (+3.8%) | 2026-11-21 |
| 84 | moneyline | `money_level` | majority of the money | 934-395 (-5.2%) | +6.1u | 423-160 (-4.2%) | 102-40 (-3.3%) | 102-40 (-6.4%) | 2026-11-21 |
| 85 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 11-25 (-5.8%) | +7.9u | 149-344 (-8.4%) | 17-35 (+2.1%) | 12-23 (+10.6%) | 2026-12-27 |
| 86 | total | `fade_public_65` | 65%+ of tickets on the other side | 225-233 (-5.7%) | -4.6u | 587-584 (-3.8%) | 68-80 (-11.9%) | 56-66 (-11.8%) | 2026-12-13 |
| 87 | total | `sharp_gap` | money % above ticket % | 688-706 (-5.7%) | -2.8u | 328-345 (-6.8%) | 75-83 (-9.6%) | 76-77 (-5.1%) | 2026-11-21 |
| 88 | moneyline | `money_delta` | big money swing this way | 143-315 (-6.2%) | +6.5u | 50-169 (-20.4%) | 23-42 (+5.4%) | 15-27 (+8.6%) | 2026-11-21 |
| 89 | total | `money_level` | majority of the money | 719-740 (-6.5%) | +2.8u | 358-329 (-0.6%) | 80-79 (-4.2%) | 86-72 (+3.3%) | 2026-11-21 |
| 90 | total | `money_moving` | money shifting this way | 685-717 (-6.7%) | -2.8u | 323-353 (-8.6%) | 79-79 (-4.8%) | 74-79 (-7.7%) | 2026-11-21 |
| 91 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 19-21 (-8.3%) | -6.5u | 209-207 (-3.6%) | 39-41 (-6.3%) | 17-21 (-13.8%) | 2026-12-27 |
| 92 | total | `with_public_85_100` | 85-100% of tickets on this side | 23-25 (-8.7%) | -2.9u | 375-365 (-4.0%) | 48-38 (+6.3%) | 27-27 (-5.0%) | 2026-12-27 |
| 93 | spread | `with_public_50_59` | 50-59% of tickets on this side | 31-34 (-9.0%) | -0.8u | 395-390 (-4.2%) | 30-41 (-19.7%) | 22-37 (-29.6%) | 2026-12-27 |
| 94 | moneyline | `follow_move` | FanDuel moved this way | 617-617 (-7.7%) | -4.5u | 321-205 (-3.8%) | 80-58 (+4.5%) | 71-63 (-7.5%) | 2026-11-21 |
| 95 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 81-215 (-9.9%) | +1.8u | 39-77 (+17.1%) | 8-31 (-26.3%) | 7-17 (-3.7%) | 2026-11-21 |
| 96 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 106-269 (-11.0%) | +5.9u | 39-80 (+1.9%) | 15-35 (-1.7%) | 11-23 (+7.8%) | 2026-11-21 |
| 97 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 17-41 (-13.6%) | +0.6u | 193-473 (-8.8%) | 22-51 (-18.6%) | 17-40 (-20.1%) | 2026-12-27 |
| 98 | moneyline | `money_moving` | money shifting this way | 548-683 (-11.0%) | -2.3u | 214-321 (-8.3%) | 75-65 (-11.6%) | 72-57 (+2.3%) | 2026-11-21 |
| 99 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 166-417 (-11.3%) | +0.6u | 54-110 (-1.5%) | 23-52 (-8.4%) | 18-45 (-12.5%) | 2026-11-21 |
| 100 | moneyline | `sharp_gap` | money % above ticket % | 543-693 (-11.5%) | -2.3u | 206-331 (-10.0%) | 73-68 (-15.0%) | 67-61 (-2.4%) | 2026-11-21 |
| 101 | moneyline | `consensus_gap` | FanDuel better than the other books | 359-294 (-12.3%) | +0.5u | 141-279 (-20.0%) | 71-69 (-10.1%) | 48-41 (-8.1%) | 2026-11-21 |
| 102 | spread | `with_public_65_74` | 65-74% of tickets on this side | 17-23 (-20.1%) | -2.9u | 226-224 (-4.6%) | 33-35 (-7.6%) | 17-23 (-19.7%) | 2026-12-27 |
| 103 | spread | `public_65` | 65%+ of tickets on this side | 29-40 (-20.7%) | -4.8u | 316-355 (-10.6%) | 43-49 (-11.4%) | 29-41 (-21.5%) | 2026-12-27 |
| 104 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 24-90 (-30.4%) | -9.0u | 316-1104 (-19.3%) | 24-98 (-31.6%) | 24-91 (-31.1%) | 2026-12-27 |
| 105 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 105-371 (-27.9%) | -13.8u | 361-970 (-13.2%) | 33-105 (-26.3%) | 33-101 (-26.9%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 15-13 (+2.2%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 5-8 (-26.5%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 16-13 (+4.3%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 21-19 (-0.6%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 23-25 (-8.7%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 31-34 (-9.0%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 10-11 (-11.0%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 17-23 (-20.1%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 6-8 (-20.3%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 6-9 (-22.9%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 6-0 (+86.6%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-1 (-100.0%) | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 3-4 (-24.3%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 10-4 (+21.9%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 90-24 (-2.4%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2027-01-02T17:00 | GT@SYR | Under 150.5 (-114) | `justin_quiet_money` 28-21 (+9.7%) | rlm_ratio, money_delta, fade_public_50_59, follow_move, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T17:00 | OSU@IOWA | Under 141.5 (-110) | `justin_quiet_money` 28-21 (+9.7%) | rlm_ratio, justin_fade+line, money_delta, fade_public_65_74, follow_move, rlm_quiet, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T19:00 | USC@IND | Under 153.5 (-110) | `justin_quiet_money` 28-21 (+9.7%) | rlm_ratio, justin_fade+line, money_delta, follow_move, rlm_quiet, fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T20:45 | MSU@NEB | Under 149.5 (-105) | `justin_quiet_money` 28-21 (+9.7%) | rlm_ratio, justin_fade+line, money_delta, follow_move, rlm_quiet, fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2027-01-02T17:30 | DUQ@VCU | Under 143.5 (-110) | `consensus_gap` 176-146 (+3.3%) | follow_move |  |
| COOLING | 2027-01-02T18:00 | CHAT@CIT | Under 145.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-02T19:00 | USC@IND | Over 153.5 (-110) | `consensus_gap` 176-146 (+3.3%) | public_65, public_75, money_level, with_public_85_100 | yes |
| COOLING | 2027-01-02T19:00 | MTU@KENN | Over 146.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-02T19:00 | WOF@UNCG | Over 149.5 (-115) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-02T19:00 | OHIO@BGSU | Under 162.5 (-105) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-02T19:00 | ECU@UAB | Under 150.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T19:30 | DAY@DAV | Over 137.5 (-115) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T21:00 | UTAH@UCF | Over 148.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T21:00 | PRST@MONT | Over 145.5 (-115) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T21:00 | CSN@UVU | Over 159.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T21:00 | MOSU@NMSU | Over 135.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T22:00 | HAW@SJSU | Under 146.5 (-105) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T22:00 | SUU@IDHO | Over 150.5 (-115) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T22:00 | ETSU@SAM | Under 145.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T22:00 | INST@ILST | Over 143.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - |  |
| COOLING | 2027-01-02T23:00 | STAN@LOU | Over 139.5 (-115) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-02T23:00 | DEL@LIB | Under 142.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-03T00:00 | SCU@PAC | Over 152.5 (-110) | `consensus_gap` 176-146 (+3.3%) | follow_move |  |
| COOLING | 2027-01-03T02:00 | UCSD@LBSU | Under 144.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-03T03:00 | BYU@ASU | Under 152.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - | yes |
| COOLING | 2027-01-03T03:00 | USD@SMC | Under 152.5 (-110) | `consensus_gap` 176-146 (+3.3%) | - |  |
| LEAD | 2027-01-02T18:00 | CLEM@NCST | Under 139.5 (-110) | `justin_fade+line` 23-19 (+5.7%) | fade_public_65_74, follow_move, rlm_quiet, fade_public_65 | yes |
| LEAD | 2027-01-03T01:00 | TCU@HOU | Under 143.5 (-108) | `justin_fade+line` 23-19 (+5.7%) | follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T17:00 | TTU@CIN | Under 138.5 (-110) | `money_delta` 284-257 (+0.6%) | fade_public_65, sharp_gap, money_moving, fade_public_75_84 | yes |
| COOLING | 2027-01-02T17:00 | ARIZ@ISU | Under 150.5 (-105) | `money_delta` 284-257 (+0.6%) | fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T17:00 | HALL@XAV | Under 140.5 (-105) | `money_delta` 284-257 (+0.6%) | fade_public_65_74, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2027-01-02T17:00 | RUTG@PUR | Under 150.5 (-110) | `money_delta` 284-257 (+0.6%) | fade_public_50_59, sharp_gap, money_level, money_moving | yes |
| COOLING | 2027-01-02T18:00 | UGA@MISS | Under 149.5 (-108) | `money_delta` 284-257 (+0.6%) | fade_public_65_74, fade_public_65 | yes |
| COOLING | 2027-01-02T20:30 | SCAR@LSU | Under 150.5 (-106) | `money_delta` 284-257 (+0.6%) | fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T17:00 | KSU@BAY | Baylor Bears ML -1450 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-02T17:00 | GT@SYR | Syracuse Orange ML -2300 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T17:00 | HALL@XAV | Xavier Musketeers ML -320 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| LEAD | 2027-01-02T17:00 | RUTG@PUR | Purdue Boilermakers ML -350 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T17:00 | OSU@IOWA | Iowa Hawkeyes ML -162 | `public_75` 100-28 (+0.3%) | with_public_75_84, public_65, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T17:00 | TOWS@CAMP | Campbell Fighting Camels ML -122 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| LEAD | 2027-01-02T17:30 | DUQ@VCU | VCU Rams ML -1100 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100 | yes |
| LEAD | 2027-01-02T18:00 | UGA@MISS | Ole Miss Rebels ML -410 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-02T18:00 | CLEM@NCST | North Carolina State Wolfpack ML -345 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T18:00 | CHAT@CIT | Chattanooga Mocs ML -265 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, consensus_gap | yes |
| LEAD | 2027-01-02T18:30 | WVU@KU | Kansas Jayhawks ML -360 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| LEAD | 2027-01-02T19:00 | USC@IND | Indiana Hoosiers ML -295 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| LEAD | 2027-01-02T19:00 | MIA@PITT | Miami (FL) Hurricanes ML -235 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T19:00 | WASH@MICH | Michigan Wolverines ML -720 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T19:00 | ORE@PSU | Oregon Ducks ML -132 | `public_75` 100-28 (+0.3%) | with_public_75_84, public_65, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T19:15 | CAL@DUKE | Duke Blue Devils ML -2000 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T19:30 | DAY@DAV | Davidson Wildcats ML -200 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T20:30 | SCAR@LSU | LSU Tigers ML -900 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-02T20:30 | VT@WAKE | Wake Forest Demon Deacons ML -122 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, follow_move | yes |
| LEAD | 2027-01-02T21:00 | UK@OKLA | Kentucky Wildcats ML -118 | `public_75` 100-28 (+0.3%) | with_public_75_84, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T21:00 | UTAH@UCF | UCF Knights ML -600 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-02T21:00 | MIZZ@ARK | Arkansas Razorbacks ML -295 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T23:00 | FLA@TEX | Texas Longhorns ML -132 | `public_75` 100-28 (+0.3%) | with_public_75_84, public_65 | yes |
| LEAD | 2027-01-02T23:00 | STAN@LOU | Louisville Cardinals ML -800 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| LEAD | 2027-01-02T23:00 | UCLA@MD | UCLA Bruins ML -215 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-03T01:00 | VAN@TENN | Vanderbilt Commodores ML -160 | `public_75` 100-28 (+0.3%) | with_public_75_84, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-03T01:00 | TCU@HOU | Houston Cougars ML -1000 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-03T01:00 | COLO@OKST | Oklahoma State Cowboys ML -900 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-03T01:00 | ILL@WIS | Illinois Fighting Illini ML -1250 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-03T01:30 | AUB@TXAM | Texas A&M Aggies ML -176 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| LEAD | 2027-01-03T03:00 | LMU@SEA | Seattle Redhawks ML -580 | `public_75` 100-28 (+0.3%) | public_65, with_public_85_100, money_level | yes |
| TRIAL | 2027-01-02T17:00 | TTU@CIN | Cincinnati Bearcats ML -122 | `with_public_50_59` 6-0 (+86.6%) | - | yes |
| TRIAL | 2027-01-02T17:00 | ARIZ@ISU | Iowa State Cyclones ML -166 | `with_public_50_59` 6-0 (+86.6%) | money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T19:00 | PROV@DEP | DePaul Blue Demons ML -122 | `with_public_50_59` 6-0 (+86.6%) | follow_move | yes |
| TRIAL | 2027-01-02T19:00 | WASH@MICH | Over 161.5 (-110) | `fade_public_60_64` 8-5 (+17.2%) | sharp_gap, money_moving | yes |
| TRIAL | 2027-01-02T17:00 | HALL@XAV | Over 140.5 (-115) | `with_public_65_74` 16-13 (+4.3%) | public_65, money_level | yes |
| TRIAL | 2027-01-02T17:00 | OSU@IOWA | Over 141.5 (-110) | `with_public_65_74` 16-13 (+4.3%) | public_65, money_level | yes |
| TRIAL | 2027-01-02T18:00 | UGA@MISS | Over 149.5 (-112) | `with_public_65_74` 16-13 (+4.3%) | follow_move, public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T18:00 | CLEM@NCST | Over 139.5 (-110) | `with_public_65_74` 16-13 (+4.3%) | public_65, money_level | yes |
| TRIAL | 2027-01-02T18:30 | WVU@KU | Over 147.5 (-112) | `with_public_65_74` 16-13 (+4.3%) | follow_move, public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T19:15 | CAL@DUKE | Over 145.5 (-110) | `with_public_65_74` 16-13 (+4.3%) | public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T21:00 | UK@OKLA | Over 143.5 (-110) | `with_public_65_74` 16-13 (+4.3%) | follow_move, public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T20:45 | MSU@NEB | Michigan State Spartans ML +142 | `fade_public_60_64` 1-0 (+98.0%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T21:00 | UNC@BC | North Carolina Tar Heels ML -111 | `fade_public_60_64` 1-0 (+98.0%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T17:00 | GT@SYR | Over 150.5 (-106) | `with_public_50_59` 15-13 (+2.2%) | - | yes |
| TRIAL | 2027-01-02T17:00 | RUTG@PUR | Over 150.5 (-110) | `with_public_50_59` 15-13 (+2.2%) | follow_move | yes |
| TRIAL | 2027-01-02T19:00 | MIA@PITT | Under 151.5 (-110) | `with_public_50_59` 15-13 (+2.2%) | sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T19:00 | ORE@PSU | Under 154.5 (-105) | `with_public_50_59` 15-13 (+2.2%) | sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T23:00 | FLA@TEX | Over 154.5 (-110) | `with_public_50_59` 15-13 (+2.2%) | sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T20:45 | MSU@NEB | Nebraska Cornhuskers ML -176 | `with_public_60_64` 0-1 (-100.0%) | follow_move | yes |
| TRIAL | 2027-01-02T21:00 | UNC@BC | Boston College Eagles ML -108 | `with_public_60_64` 0-1 (-100.0%) | follow_move | yes |
| TRIAL | 2027-01-02T19:00 | MIA@PITT | Over 151.5 (-110) | `fade_public_50_59` 13-15 (-11.4%) | follow_move, rlm_quiet | yes |
| TRIAL | 2027-01-02T19:00 | ORE@PSU | Over 154.5 (-115) | `fade_public_50_59` 13-15 (-11.4%) | - | yes |
| TRIAL | 2027-01-02T23:00 | FLA@TEX | Under 154.5 (-110) | `fade_public_50_59` 13-15 (-11.4%) | follow_move | yes |
| TRIAL | 2027-01-02T18:30 | WVU@KU | Under 147.5 (-108) | `fade_public_65_74` 13-16 (-14.2%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T19:15 | CAL@DUKE | Under 145.5 (-110) | `fade_public_65_74` 13-16 (-14.2%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T21:00 | UK@OKLA | Under 143.5 (-110) | `fade_public_65_74` 13-16 (-14.2%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T19:00 | WASH@MICH | Under 161.5 (-110) | `with_public_60_64` 5-8 (-26.5%) | follow_move, money_level | yes |
| TRIAL | 2027-01-02T17:00 | OSU@IOWA | Ohio State Buckeyes ML +136 | `fade_public_75_84` 4-10 (-38.5%) | money_delta, follow_move, justin_fade+line, rlm_quiet, fade_public_65 | yes |
| TRIAL | 2027-01-02T19:00 | ORE@PSU | Penn State Nittany Lions ML +110 | `fade_public_75_84` 4-10 (-38.5%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T21:00 | UK@OKLA | Oklahoma Sooners ML -102 | `fade_public_75_84` 4-10 (-38.5%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T23:00 | FLA@TEX | Florida Gators ML +110 | `fade_public_75_84` 4-10 (-38.5%) | money_level, justin_quiet_money, follow_move, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2027-01-03T01:00 | VAN@TENN | Tennessee Volunteers ML +134 | `fade_public_75_84` 4-10 (-38.5%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T17:00 | TTU@CIN | Texas Tech Red Raiders ML +102 | `fade_public_50_59` 0-6 (-100.0%) | money_level, justin_quiet_money, follow_move, rlm_ratio, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T17:00 | ARIZ@ISU | Arizona Wildcats ML +138 | `fade_public_50_59` 0-6 (-100.0%) | - | yes |
| TRIAL | 2027-01-02T19:00 | PROV@DEP | Providence Friars ML +102 | `fade_public_50_59` 0-6 (-100.0%) | money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T17:00 | TTU@CIN | Over 138.5 (-110) | `follow_move` 647-599 (-0.8%) | with_public_75_84, public_65, public_75, money_level | yes |
| BENCH | 2027-01-02T17:00 | ARIZ@ISU | Over 150.5 (-115) | `follow_move` 647-599 (-0.8%) | public_65, public_75, sharp_gap, money_level, money_moving, with_public_85_100 | yes |
| BENCH | 2027-01-02T17:00 | KSU@BAY | Over 153.5 (-115) | `follow_move` 647-599 (-0.8%) | public_65, public_75, sharp_gap, money_level, money_moving, with_public_85_100 | yes |
| BENCH | 2027-01-02T18:00 | CHAT@CIT | Over 145.5 (-110) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-02T18:00 | USA@APP | Over 134.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T18:00 | VMI@WCU | Over 147.5 (-115) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T18:00 | ULM@CCAR | Under 145.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | PROV@DEP | Over 140.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | BUFF@KENT | Under 142.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | STON@HOF | Over 130.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | MTU@KENN | Under 146.5 (-110) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | WOF@UNCG | Under 149.5 (-105) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | WMU@AKR | Over 147.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | BALL@MASS | Under 144.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | ELON@WM | Under 160.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | OHIO@BGSU | Over 162.5 (-115) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | DREX@HAMP | Over 135.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | EVAN@UNI | Under 147.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T20:00 | USM@GASO | Under 159.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | Over 150.5 (-114) | `follow_move` 647-599 (-0.8%) | public_65, public_75, money_level, with_public_85_100 | yes |
| BENCH | 2027-01-02T20:30 | VT@WAKE | Under 149.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T20:30 | FIU@SHSU | Under 162.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | MIZZ@ARK | Under 152.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | UNC@BC | Under 144.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | TNTC@FUR | Under 172.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | JOES@GW | Under 146.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:30 | USI@SEMO | Under 146.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:30 | SIUE@WIU | Under 132.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Under 145.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T23:00 | ALA@MSST | Over 166.5 (-114) | `follow_move` 647-599 (-0.8%) | public_65, public_75, money_level, with_public_85_100 | yes |
| BENCH | 2027-01-02T23:00 | SMU@UVA | Under 148.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T23:00 | STAN@LOU | Under 139.5 (-105) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-02T23:00 | DEL@LIB | Over 142.5 (-110) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-03T00:00 | NE@UNCW | Over 155.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-03T00:00 | DEN@SF | Under 136.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Over 146.5 (-110) | `follow_move` 647-599 (-0.8%) | public_65, public_75, sharp_gap, money_level, money_moving, with_public_85_100 | yes |
| BENCH | 2027-01-03T01:00 | ILL@WIS | Under 166.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-03T01:00 | GC@UCD | Under 151.5 (-105) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-03T01:15 | NEV@WYO | Under 146.5 (-110) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-03T02:00 | UCSD@LBSU | Over 144.5 (-110) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-03T03:00 | BYU@ASU | Over 152.5 (-110) | `follow_move` 647-599 (-0.8%) | - | yes |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Over 143.5 (-110) | `follow_move` 647-599 (-0.8%) | public_65, public_75, money_level, with_public_85_100 | yes |
| BENCH | 2027-01-03T03:00 | CSB@SAC | Over 155.5 (-114) | `follow_move` 647-599 (-0.8%) | - |  |
| BENCH | 2027-01-02T17:00 | KSU@BAY | Under 153.5 (-105) | `fade_public_85_100` 25-23 (-0.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T23:00 | ALA@MSST | Under 166.5 (-106) | `fade_public_85_100` 25-23 (-0.2%) | fade_public_65 | yes |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Under 146.5 (-110) | `fade_public_85_100` 25-23 (-0.2%) | fade_public_65 | yes |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Under 143.5 (-110) | `fade_public_85_100` 25-23 (-0.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | TTU@CIN | Texas Tech Red Raiders +1.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T17:00 | ARIZ@ISU | Iowa State Cyclones -3.5 (-114) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T17:00 | KSU@BAY | Kansas State Wildcats +14.5 (-104) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T17:00 | GT@SYR | Syracuse Orange -16.5 (-104) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T17:00 | OSU@IOWA | Ohio State Buckeyes +3.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T17:30 | DUQ@VCU | Duquesne Dukes +13.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Georgia Bulldogs +8.5 (-102) | `follow_move` 524-501 (-1.9%) | - | yes |
| BENCH | 2027-01-02T18:00 | CLEM@NCST | Clemson Tigers +7.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T18:00 | UL@GAST | Georgia State Panthers -6.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T18:00 | CHAT@CIT | The Citadel Bulldogs +6.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T18:00 | USA@APP | South Alabama Jaguars +5.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T18:00 | ULM@CCAR | Louisiana-Monroe Warhawks +8.5 (-105) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:00 | MIA@PITT | Miami (FL) Hurricanes -5.5 (-115) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:00 | WASH@MICH | Washington Huskies +11.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:00 | ORE@PSU | Oregon Ducks -2.5 (-104) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:00 | BUFF@KENT | Buffalo Bulls +6.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:00 | WMU@AKR | Western Michigan Broncos +8.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:00 | ELON@WM | Elon Phoenix +8.5 (-102) | `follow_move` 524-501 (-1.9%) | - | yes |
| BENCH | 2027-01-02T19:00 | TROY@JMU | Troy Trojans +10.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:15 | CAL@DUKE | Duke Blue Devils -16.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T19:30 | DAY@DAV | Dayton Flyers +4.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T20:00 | SIU@VALP | Southern Illinois Salukis +4.5 (-102) | `follow_move` 524-501 (-1.9%) | - | yes |
| BENCH | 2027-01-02T20:00 | TOL@CMU | Toledo Rockets -4.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T20:30 | FIU@SHSU | Florida International Golden Panthers +2.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T20:45 | MSU@NEB | Nebraska Cornhuskers -4.5 (-104) | `follow_move` 524-501 (-1.9%) | - | yes |
| BENCH | 2027-01-02T21:00 | UTAH@UCF | Utah Utes +10.5 (-105) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T21:00 | MIZZ@ARK | Arkansas Razorbacks -7.5 (-104) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T21:00 | TNTC@FUR | Tennessee Tech Golden Eagles -1.5 (-105) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T21:00 | ARST@MRSH | Arkansas State Red Wolves -1.5 (-100) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T21:00 | FOR@LAS | Fordham Rams -5.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T21:30 | SIUE@WIU | Western Illinois Leathernecks +5.5 (-114) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T21:30 | GMU@URI | Rhode Island Rams +3.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T22:00 | HAW@SJSU | Hawaii Warriors +2.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Jacksonville State Gamecocks +6.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T23:00 | FLA@TEX | Florida Gators +1.5 (-102) | `follow_move` 524-501 (-1.9%) | - | yes |
| BENCH | 2027-01-02T23:00 | DEL@LIB | Delaware Fightin Blue Hens +10.5 (-115) | `follow_move` 524-501 (-1.9%) | - | yes |
| BENCH | 2027-01-03T00:00 | SCU@PAC | Santa Clara Broncos -6.5 (-102) | `follow_move` 524-501 (-1.9%) | consensus_gap |  |
| BENCH | 2027-01-03T00:00 | NE@UNCW | Northeastern Huskies +11.5 (-102) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-03T00:00 | DEN@SF | Denver Pioneers +8.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Vanderbilt Commodores -3.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Houston Cougars -13.5 (-104) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-03T01:00 | ILL@WIS | Wisconsin Badgers +14.5 (-120) | `follow_move` 524-501 (-1.9%) | consensus_gap |  |
| BENCH | 2027-01-03T01:15 | NEV@WYO | Wyoming Cowboys -1.5 (+100) | `follow_move` 524-501 (-1.9%) | - | yes |
| BENCH | 2027-01-03T01:30 | AUB@TXAM | Auburn Tigers +3.5 (-104) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Loyola Marymount Lions +10.5 (-110) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-03T03:00 | USD@SMC | San Diego Toreros +10.5 (-104) | `follow_move` 524-501 (-1.9%) | - |  |
| BENCH | 2027-01-02T17:00 | TOWS@CAMP | Over 138.5 (-115) | `with_public_75_84` 21-19 (-0.6%) | public_65, public_75, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T17:00 | RUTG@PUR | Purdue Boilermakers -7.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Ole Miss Rebels -8.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T19:00 | STON@HOF | Stony Brook Seawolves -2.5 (-115) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T19:00 | ELON@WM | William & Mary Tribe -8.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T19:00 | UTSA@TEM | Temple Owls -10.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T20:00 | SIU@VALP | Valparaiso Beacons -4.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T20:45 | MSU@NEB | Michigan State Spartans +4.5 (-118) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T21:00 | MOSU@NMSU | New Mexico State Aggies -9.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T21:30 | TNST@EIU | Eastern Illinois Panthers +12.5 (-110) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T21:30 | UTM@LINW | Tennessee-Martin Skyhawks -6.5 (-115) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T23:00 | FLA@TEX | Texas Longhorns -1.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T23:00 | SMU@UVA | Virginia Cavaliers -13.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T23:00 | STAN@LOU | Louisville Cardinals -11.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T23:00 | DEL@LIB | Liberty Flames -10.5 (-105) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-03T01:15 | NEV@WYO | Nevada Wolf Pack +1.5 (-122) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T20:45 | MSU@NEB | Over 149.5 (-115) | `public_65` 60-57 (-2.7%) | public_75, money_level, with_public_85_100 | yes |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Over 143.5 (-112) | `public_65` 60-57 (-2.7%) | public_75, money_level, with_public_85_100 | yes |
| BENCH | 2027-01-02T17:30 | DUQ@VCU | Duquesne Dukes ML +720 | `money_level` 934-395 (-5.2%) | justin_quiet_money, money_delta, follow_move, rlm_ratio, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | CHAT@CIT | The Citadel Bulldogs ML +215 | `money_level` 934-395 (-5.2%) | justin_quiet_money, follow_move, rlm_ratio, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T20:30 | VT@WAKE | Virginia Tech Hokies ML +104 | `money_level` 934-395 (-5.2%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | KSU@BAY | Kansas State Wildcats ML +890 | `justin_quiet_money` 11-25 (-5.8%) | follow_move, rlm_ratio, justin_fade+line, money_moving, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Georgia Bulldogs ML +320 | `justin_quiet_money` 11-25 (-5.8%) | money_delta, follow_move, rlm_ratio, justin_fade+line, money_moving, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | South Carolina Gamecocks ML +610 | `justin_quiet_money` 11-25 (-5.8%) | follow_move, rlm_ratio, justin_fade+line, money_moving, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | UTAH@UCF | Utah Utes ML +450 | `justin_quiet_money` 11-25 (-5.8%) | follow_move, rlm_ratio, justin_fade+line, money_moving, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-03T01:30 | AUB@TXAM | Auburn Tigers ML +146 | `justin_quiet_money` 11-25 (-5.8%) | money_delta, follow_move, rlm_ratio, justin_fade+line, money_moving, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Loyola Marymount Lions ML +440 | `justin_quiet_money` 11-25 (-5.8%) | follow_move, rlm_ratio, justin_fade+line, money_moving, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | TOWS@CAMP | Under 138.5 (-105) | `fade_public_65` 225-233 (-5.7%) | fade_public_75_84 | yes |
| BENCH | 2027-01-02T18:30 | WVU@KU | West Virginia Mountaineers ML +280 | `money_delta` 143-315 (-6.2%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | USC@IND | USC Trojans ML +235 | `money_delta` 143-315 (-6.2%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | CLEM@NCST | Clemson Tigers ML +275 | `follow_move` 617-617 (-7.7%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | UL@GAST | Georgia State Panthers ML -265 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T18:00 | USA@APP | South Alabama Jaguars ML +180 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T18:00 | VMI@WCU | Western Carolina Catamounts ML -300 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T19:00 | WASH@MICH | Washington Huskies ML +530 | `follow_move` 617-617 (-7.7%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | STON@HOF | Hofstra Pride ML +120 | `follow_move` 617-617 (-7.7%) | - | yes |
| BENCH | 2027-01-02T19:00 | WMU@AKR | Akron Zips ML -385 | `follow_move` 617-617 (-7.7%) | consensus_gap |  |
| BENCH | 2027-01-02T19:00 | BALL@MASS | Ball State Cardinals ML +310 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T19:00 | EMU@M-OH | Eastern Michigan Eagles ML +275 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T19:00 | OHIO@BGSU | Ohio Bobcats ML -108 | `follow_move` 617-617 (-7.7%) | - | yes |
| BENCH | 2027-01-02T19:00 | EVAN@UNI | Northern Iowa Panthers ML -240 | `follow_move` 617-617 (-7.7%) | consensus_gap |  |
| BENCH | 2027-01-02T19:30 | DAY@DAV | Dayton Flyers ML +164 | `follow_move` 617-617 (-7.7%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T20:00 | USM@GASO | Southern Miss Golden Eagles ML +132 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T21:00 | MIZZ@ARK | Missouri Tigers ML +240 | `follow_move` 617-617 (-7.7%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | PRST@MONT | Portland State Vikings ML -122 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T21:00 | TNTC@FUR | Tennessee Tech Golden Eagles ML -115 | `follow_move` 617-617 (-7.7%) | - | yes |
| BENCH | 2027-01-02T21:00 | ARST@MRSH | Arkansas State Red Wolves ML -111 | `follow_move` 617-617 (-7.7%) | - | yes |
| BENCH | 2027-01-02T22:00 | HAW@SJSU | Hawaii Warriors ML +120 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Jacksonville State Gamecocks ML +215 | `follow_move` 617-617 (-7.7%) | - | yes |
| BENCH | 2027-01-02T23:00 | ALA@MSST | Mississippi State Bulldogs ML +102 | `follow_move` 617-617 (-7.7%) | consensus_gap |  |
| BENCH | 2027-01-02T23:00 | DEL@LIB | Delaware Fightin Blue Hens ML +420 | `follow_move` 617-617 (-7.7%) | - | yes |
| BENCH | 2027-01-03T00:00 | SCU@PAC | Santa Clara Broncos ML -245 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-03T01:00 | ILL@WIS | Wisconsin Badgers ML +760 | `follow_move` 617-617 (-7.7%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-03T03:00 | BYU@ASU | Arizona State Sun Devils ML -104 | `follow_move` 617-617 (-7.7%) | - |  |
| BENCH | 2027-01-02T17:00 | TOWS@CAMP | Towson Tigers ML +102 | `money_moving` 548-683 (-11.0%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T23:00 | STAN@LOU | Stanford Cardinal ML +570 | `money_moving` 548-683 (-11.0%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T23:00 | UCLA@MD | Maryland Terrapins ML +180 | `money_moving` 548-683 (-11.0%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-03T01:00 | COLO@OKST | Colorado Buffaloes ML +610 | `money_moving` 548-683 (-11.0%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | STON@HOF | Stony Brook Seawolves ML -142 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T19:00 | OHIO@BGSU | Bowling Green Falcons ML -111 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T19:00 | LT@ODU | Louisiana Tech Bulldogs ML +134 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T20:00 | TOL@CMU | Central Michigan Chippewas ML +142 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T21:00 | TNTC@FUR | Furman Paladins ML -104 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T21:00 | ARST@MRSH | Marshall Thundering Herd ML -108 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T21:00 | UCSB@UCRV | UC Riverside Highlanders ML +240 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T21:00 | CSN@UVU | Cal State Northridge Matadors ML +146 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T21:00 | FOR@LAS | Fordham Rams ML -205 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T21:00 | JOES@GW | Saint Joseph's (PA) Hawks ML +320 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T21:00 | SBON@SLU | Saint Louis Billikens ML -580 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T22:00 | UTU@EWU | Utah Tech Trailblazers ML +160 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T22:00 | ETSU@SAM | Samford Bulldogs ML -108 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Western Kentucky Hilltoppers ML -265 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T23:00 | SMU@UVA | Southern Methodist Mustangs ML +760 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T23:00 | L-IL@RICH | Loyola (IL) Ramblers ML -108 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T23:00 | DEL@LIB | Liberty Flames ML -550 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T17:00 | GT@SYR | Georgia Tech Yellow Jackets ML +1100 | `fade_public_85_100` 24-90 (-30.4%) | fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | HALL@XAV | Seton Hall Pirates ML +255 | `fade_public_85_100` 24-90 (-30.4%) | fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | RUTG@PUR | Rutgers Scarlet Knights ML +280 | `fade_public_85_100` 24-90 (-30.4%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | MIA@PITT | Pittsburgh Panthers ML +195 | `fade_public_85_100` 24-90 (-30.4%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:15 | CAL@DUKE | California Bears ML +1060 | `fade_public_85_100` 24-90 (-30.4%) | fade_public_65 | yes |
| BENCH | 2027-01-03T01:00 | TCU@HOU | TCU Horned Frogs ML +660 | `fade_public_85_100` 24-90 (-30.4%) | fade_public_65 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
