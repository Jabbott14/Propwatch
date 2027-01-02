# CBB methods, ranked

Generated 2027-01-02 07:54 UTC by `methods.py` from 2176 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

105 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (19)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `old_strong` | 3 of the 5 original signals | 62-106 (+17.4%) | +2.9u | 81-143 (-2.0%) | 12-28 (-15.9%) | 11-23 (-14.2%) | 2026-12-03 |
| 2 | total | `old_strong` | 3 of the 5 original signals | 96-67 (+13.2%) | +1.2u | 158-159 (-4.3%) | 14-14 (-3.9%) | 14-11 (+8.1%) | 2026-12-03 |
| 3 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 62-43 (+12.6%) | +6.7u | 25-24 (-2.5%) | 10-10 (-5.0%) | 10-7 (+12.0%) | 2026-11-21 |
| 4 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 145-112 (+8.3%) | +1.1u | 77-66 (+3.2%) | 10-10 (-4.3%) | 9-7 (+7.9%) | 2026-11-21 |
| 5 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 23-15 (+15.6%) | +1.2u | 193-178 (-0.5%) | 26-17 (+16.2%) | 22-13 (+20.5%) | 2026-12-27 |
| 6 | moneyline | `pin_move` | Pinnacle moved this way | 276-286 (+5.6%) | -1.0u COOLING | 104-106 (+1.8%) | 39-31 (+13.3%) | 34-29 (+5.3%) | 2026-11-21 |
| 7 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 33-25 (+8.4%) | +6.7u | 392-339 (+2.2%) | 41-33 (+5.6%) | 32-24 (+9.1%) | 2026-12-27 |
| 8 | spread | `fade_public_65` | 65%+ of tickets on the other side | 111-91 (+5.1%) | +3.0u | 284-254 (+1.0%) | 49-43 (+1.7%) | 41-29 (+11.8%) | 2026-12-13 |
| 9 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 23-17 (+9.5%) | +1.1u | 224-226 (-4.8%) | 35-33 (-1.4%) | 23-17 (+10.1%) | 2026-12-27 |
| 10 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 31-24 (+7.0%) | -4.8u COOLING | 365-372 (-5.7%) | 41-32 (+6.5%) | 35-24 (+12.1%) | 2026-12-27 |
| 11 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 41-33 (+5.9%) | +2.8u | 501-457 (-0.1%) | 41-39 (-2.2%) | 38-32 (+3.7%) | 2026-12-27 |
| 12 | total | `consensus_gap` | FanDuel better than the other books | 177-146 (+3.6%) | -1.2u COOLING | 107-102 (-3.3%) | 54-56 (-7.1%) | 20-18 (-0.8%) | 2026-11-21 |
| 13 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 29-23 (+7.1%) | +1.2u | 386-360 (-0.9%) | 36-37 (-5.5%) | 28-26 (-0.3%) | 2026-12-27 |
| 14 | total | `pin_value` | FanDuel's number better than Pinnacle's | 407-342 (+3.0%) | +0.8u | 181-161 (+0.5%) | 50-54 (-9.0%) | 45-36 (+5.4%) | 2026-11-21 |
| 15 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 222-193 (+2.6%) | +3.1u | 122-104 (+3.4%) | 25-31 (-14.7%) | 20-19 (-1.6%) | 2026-11-21 |
| 16 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 24-20 (+5.2%) | +3.1u | 292-307 (-6.3%) | 42-39 (-0.5%) | 29-27 (+0.1%) | 2026-12-27 |
| 17 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 37-32 (+2.2%) | -4.7u COOLING | 456-476 (-6.4%) | 47-36 (+8.0%) | 40-30 (+8.5%) | 2026-12-27 |
| 18 | total | `money_delta` | big money swing this way | 284-259 (+0.2%) | -4.7u COOLING | 147-135 (-0.2%) | 46-50 (-8.2%) | 30-32 (-7.3%) | 2026-11-21 |
| 19 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 35-32 (+0.4%) | -0.7u COOLING | 390-395 (-5.0%) | 41-33 (+6.6%) | 38-23 (+19.9%) | 2026-12-27 |

## TRIAL (38)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 20 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 15-6 (+36.4%) | +6.7u | 123-100 (+5.6%) | 15-6 (+37.4%) | 15-5 (+44.5%) | 2026-12-27 |
| 21 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 6-0 (+86.6%) | +5.2u | 32-33 (-8.7%) | 4-4 (-6.2%) | 3-3 (-6.4%) | 2026-12-27 |
| 22 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 17-9 (+23.3%) | +8.9u | 138-133 (+4.1%) | 28-21 (+11.5%) | 18-12 (+4.7%) | 2026-12-27 |
| 23 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 15-10 (+15.3%) | +1.1u | 218-193 (+1.7%) | 12-13 (-8.0%) | 11-9 (+5.7%) | 2026-12-27 |
| 24 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 12-8 (+16.6%) | +3.3u | 128-113 (+2.3%) | 18-17 (-0.7%) | 13-11 (+4.0%) | 2026-12-27 |
| 25 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 10-4 (+21.9%) | +3.1u | 99-80 (-4.6%) | 12-6 (+14.1%) | 9-4 (+19.1%) | 2026-12-27 |
| 26 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 8-5 (+17.2%) | +2.2u | 92-79 (+2.9%) | 19-19 (-4.4%) | 6-6 (-3.8%) | 2026-12-27 |
| 27 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 2-0 (+97.1%) | +1.9u | 13-20 (-21.0%) | 4-5 (-12.5%) | 0-3 (-100.0%) | 2026-12-27 |
| 28 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 9-6 (+12.4%) | +1.9u | 35-14 (+36.7%) | 19-17 (-0.1%) | 9-8 (+0.3%) | 2026-12-27 |
| 29 | total | `mined_swing_quiet_game` | big money swing this way; FanDuel no worse than Pinnacle; lightly bet game | 5-3 (+18.8%) | +1.5u | 74-40 (+24.2%) | 15-16 (-8.0%) | 4-4 (-5.5%) | 2026-12-28 |
| 30 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 8-6 (+10.3%) | +1.4u | 96-76 (+7.1%) | 21-16 (+7.7%) | 9-4 (+32.1%) | 2026-12-27 |
| 31 | total | `with_public_65_74` | 65-74% of tickets on this side | 16-13 (+4.3%) | +0.8u | 175-181 (-6.3%) | 43-28 (+15.0%) | 18-12 (+13.9%) | 2026-12-27 |
| 32 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 12-10 (+5.1%) | -0.8u | 148-170 (-10.9%) | 25-20 (+6.4%) | 9-10 (-9.6%) | 2026-12-27 |
| 33 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 4-3 (+16.9%) | +1.2u | 38-35 (+5.0%) | 7-4 (+29.0%) | 5-1 (+71.7%) | 2026-12-27 |
| 34 | total | `with_public_50_59` | 50-59% of tickets on this side | 15-13 (+2.2%) | +2.8u | 137-173 (-15.7%) | 21-21 (-4.2%) | 10-13 (-17.0%) | 2026-12-27 |
| 35 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 4-3 (+10.8%) | +0.8u | 66-73 (-8.9%) | 6-3 (+29.1%) | 5-3 (+21.4%) | 2026-12-27 |
| 36 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 9-8 (+2.5%) | +0.4u | 142-146 (-5.3%) | 12-13 (-7.6%) | 9-9 (-2.9%) | 2026-12-27 |
| 37 | total | `mined_quiet_side_full_limit` | Pinnacle at full limit; 50-59% of tickets on the other side | 7-6 (+2.2%) | +0.3u | 98-54 (+22.8%) | 3-8 (-48.3%) | 2-5 (-45.4%) | 2026-12-28 |
| 38 | spread | `mined_sharp_steady_low_total` | money % above ticket %; line moved in one direction; low total for the sport | 8-7 (+0.5%) | +0.1u | 84-50 (+18.6%) | 5-7 (-21.2%) | 5-6 (-14.4%) | 2026-12-28 |
| 42 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 6-11 (-6.1%) | -1.0u | 82-140 (+15.9%) | 7-14 (+0.8%) | 6-7 (+32.8%) | 2026-12-27 |
| 43 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 9-16 (-6.2%) | +1.0u | 99-157 (+21.0%) | 11-19 (+4.7%) | 10-17 (+1.1%) | 2026-12-27 |
| 44 | moneyline | `auto_consensus_gap+fade60+fd_ok` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; FanDuel no worse than Pinnacle | 3-6 (-12.2%) | -1.1u | 44-94 (+30.4%) | 11-15 (+27.8%) | 4-7 (+1.6%) | 2026-12-27 |
| 45 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 4-5 (-13.9%) | -1.2u | 71-55 (+8.5%) | 5-7 (-19.6%) | 4-4 (-4.1%) | 2026-12-27 |
| 46 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 13-15 (-11.4%) | -4.7u | 173-137 (+6.6%) | 21-21 (-4.4%) | 13-10 (+7.9%) | 2026-12-27 |
| 47 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 3-4 (-24.3%) | -1.7u | 35-38 (-12.4%) | 4-7 (-32.6%) | 1-5 (-69.2%) | 2026-12-27 |
| 48 | moneyline | `auto_consensus_gap+fade60+pin_hold` | FanDuel better than the other books; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 3-7 (-21.0%) | -2.1u | 44-109 (+28.0%) | 11-18 (+11.5%) | 1-6 (-58.9%) | 2026-12-27 |
| 49 | spread | `with_public_60_64` | 60-64% of tickets on this side | 10-12 (-15.0%) | -1.3u | 170-148 (+1.6%) | 20-25 (-15.6%) | 10-9 (-0.3%) | 2026-12-27 |
| 50 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 13-16 (-14.2%) | -2.7u | 181-175 (-2.5%) | 28-43 (-24.4%) | 12-18 (-23.2%) | 2026-12-27 |
| 51 | spread | `with_public_75_84` | 75-84% of tickets on this side | 6-8 (-20.3%) | -2.9u | 76-96 (-16.4%) | 16-21 (-18.1%) | 4-9 (-42.1%) | 2026-12-27 |
| 52 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 1-3 (-51.2%) | -2.0u | 36-30 (+5.3%) | 2-4 (-36.9%) | 2-2 (-5.4%) | 2026-12-27 |
| 53 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-2 (-100.0%) | -2.0u | 20-13 (+11.8%) | 5-4 (+2.4%) | 3-0 (+78.5%) | 2026-12-27 |
| 54 | spread | `with_public_85_100` | 85-100% of tickets on this side | 6-9 (-22.9%) | -3.4u | 14-35 (-45.3%) | 17-19 (-10.3%) | 8-9 (-9.7%) | 2026-12-27 |
| 55 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 6-14 (-20.2%) | -4.0u | 70-128 (+13.5%) | 10-18 (+4.7%) | 6-14 (-20.9%) | 2026-12-27 |
| 56 | total | `with_public_60_64` | 60-64% of tickets on this side | 5-8 (-26.5%) | -3.5u | 79-92 (-12.0%) | 19-19 (-4.6%) | 6-6 (-5.5%) | 2026-12-27 |
| 57 | moneyline | `auto_pin_value+fade60+pin_hold` | FanDuel's number better than Pinnacle's; public (60%+ tickets and money) on the other side; Pinnacle's move is holding | 2-6 (-43.5%) | -3.5u | 26-81 (+33.0%) | 1-9 (-26.0%) | 0-6 (-100.0%) | 2026-12-27 |
| 58 | spread | `public_75` | 75%+ of tickets on this side | 12-17 (-21.6%) | -4.9u | 90-131 (-22.8%) | 24-28 (-12.5%) | 12-18 (-23.8%) | 2026-12-27 |
| 59 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 4-10 (-38.5%) | -5.4u | 80-99 (+0.3%) | 6-12 (-30.7%) | 4-9 (-35.4%) | 2026-12-27 |
| 60 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-6 (-100.0%) | -6.0u | 33-32 (+0.0%) | 4-4 (-5.3%) | 3-3 (-6.6%) | 2026-12-27 |

## BENCH (45)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 61 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 348-304 (-0.3%) | -5.0u | 163-150 (-2.5%) | 46-46 (-6.6%) | 43-24 (+19.9%) | 2026-11-21 |
| 62 | total | `pin_move` | Pinnacle moved this way | 452-415 (-0.5%) | -4.7u | 202-195 (-2.7%) | 44-46 (-6.6%) | 47-41 (+2.0%) | 2026-11-21 |
| 63 | total | `follow_move` | FanDuel moved this way | 648-601 (-0.8%) | -0.8u | 301-305 (-5.0%) | 83-69 (+4.5%) | 77-60 (+7.6%) | 2026-11-21 |
| 64 | spread | `old_strong` | 3 of the 5 original signals | 60-55 (-0.1%) | +4.9u | 77-78 (-4.3%) | 9-8 (+1.4%) | 9-5 (+23.6%) | 2026-12-03 |
| 65 | moneyline | `public_75` | 75%+ of tickets on this side | 101-29 (-0.3%) | +3.2u | 1203-396 (-4.0%) | 102-30 (-0.4%) | 101-29 (-0.2%) | 2026-12-27 |
| 66 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 267-255 (-1.6%) | +5.0u | 88-108 (-14.0%) | 44-40 (+0.5%) | 31-28 (+1.5%) | 2026-11-21 |
| 67 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 77-72 (-1.3%) | +4.9u | 42-44 (-6.8%) | 14-14 (-4.2%) | 13-8 (+18.3%) | 2026-11-21 |
| 68 | spread | `money_level` | majority of the money | 686-642 (-1.8%) | +3.0u | 320-335 (-7.1%) | 75-73 (-4.0%) | 74-74 (-4.9%) | 2026-11-21 |
| 69 | spread | `follow_move` | FanDuel moved this way | 525-501 (-1.8%) | -2.6u | 250-266 (-7.5%) | 70-60 (+4.1%) | 59-51 (+3.1%) | 2026-11-21 |
| 70 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 135-130 (-1.7%) | +5.2u | 47-47 (-3.7%) | 23-18 (+8.5%) | 17-11 (+16.6%) | 2026-11-21 |
| 71 | moneyline | `public_65` | 65%+ of tickets on this side | 104-33 (-1.5%) | +3.2u | 1238-434 (-4.4%) | 106-34 (-0.8%) | 102-34 (-3.3%) | 2026-12-27 |
| 72 | total | `public_65` | 65%+ of tickets on this side | 62-58 (-2.0%) | +0.8u | 757-755 (-4.9%) | 82-69 (+3.3%) | 68-57 (+3.2%) | 2026-12-27 |
| 73 | spread | `pin_move` | Pinnacle moved this way | 423-406 (-2.4%) | -4.5u | 195-216 (-9.3%) | 50-40 (+6.0%) | 50-39 (+7.2%) | 2026-11-21 |
| 74 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 29-25 (-1.6%) | +0.4u | 266-297 (+2.8%) | 39-31 (+13.3%) | 28-22 (+3.7%) | 2026-12-27 |
| 75 | spread | `consensus_gap` | FanDuel better than the other books | 119-109 (-2.9%) | -1.5u | 86-75 (-1.0%) | 46-42 (-3.5%) | 20-10 (+23.6%) | 2026-11-21 |
| 76 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 91-25 (-3.0%) | +2.7u | 1104-316 (-3.9%) | 99-25 (+1.7%) | 92-25 (-2.4%) | 2026-12-27 |
| 77 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 29-74 (-3.1%) | -6.6u | 18-55 (+13.5%) | 6-12 (-12.1%) | 1-8 (-79.8%) | 2026-11-21 |
| 78 | total | `with_public_75_84` | 75-84% of tickets on this side | 21-20 (-3.0%) | +2.7u | 207-209 (-5.5%) | 42-40 (-2.8%) | 21-17 (+4.7%) | 2026-12-27 |
| 79 | total | `public_75` | 75%+ of tickets on this side | 46-45 (-4.0%) | +2.7u | 582-574 (-4.5%) | 68-59 (+1.8%) | 50-45 (-0.2%) | 2026-12-27 |
| 80 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 25-25 (-4.2%) | -0.8u | 365-375 (-5.2%) | 39-50 (-15.8%) | 28-29 (-5.7%) | 2026-12-27 |
| 81 | spread | `money_moving` | money shifting this way | 657-652 (-4.5%) | +8.6u | 326-321 (-4.2%) | 75-74 (-4.3%) | 81-66 (+5.0%) | 2026-11-21 |
| 82 | spread | `money_delta` | big money swing this way | 221-221 (-4.6%) | -2.7u | 125-128 (-5.6%) | 36-37 (-5.6%) | 35-26 (+10.1%) | 2026-11-21 |
| 83 | total | `with_public_85_100` | 85-100% of tickets on this side | 25-25 (-4.8%) | -1.0u | 375-365 (-4.0%) | 50-39 (+7.0%) | 29-28 (-3.4%) | 2026-12-27 |
| 84 | spread | `sharp_gap` | money % above ticket % | 653-656 (-5.1%) | +8.6u | 329-318 (-3.3%) | 72-77 (-8.1%) | 80-66 (+4.3%) | 2026-11-21 |
| 85 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 11-25 (-5.8%) | +7.9u | 149-344 (-8.4%) | 17-37 (-1.7%) | 12-23 (+10.6%) | 2026-12-27 |
| 86 | moneyline | `money_level` | majority of the money | 935-397 (-5.3%) | +4.1u | 423-160 (-4.2%) | 103-42 (-4.4%) | 103-42 (-7.5%) | 2026-11-21 |
| 87 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 20-21 (-5.9%) | -4.6u | 209-207 (-3.6%) | 40-42 (-6.2%) | 17-21 (-13.8%) | 2026-12-27 |
| 88 | total | `sharp_gap` | money % above ticket % | 689-708 (-5.8%) | -2.8u | 328-345 (-6.8%) | 76-85 (-10.1%) | 77-79 (-5.7%) | 2026-11-21 |
| 89 | total | `fade_public_65` | 65%+ of tickets on the other side | 226-235 (-5.9%) | -2.7u | 587-584 (-3.8%) | 69-82 (-12.3%) | 57-68 (-12.3%) | 2026-12-13 |
| 90 | moneyline | `money_delta` | big money swing this way | 144-316 (-6.2%) | +8.5u | 50-169 (-20.4%) | 24-43 (+5.2%) | 16-27 (+10.7%) | 2026-11-21 |
| 91 | total | `money_level` | majority of the money | 720-742 (-6.5%) | +0.9u | 358-329 (-0.6%) | 83-79 (-2.5%) | 88-73 (+3.7%) | 2026-11-21 |
| 92 | total | `money_moving` | money shifting this way | 685-720 (-6.8%) | -4.7u | 323-353 (-8.6%) | 80-81 (-5.3%) | 74-82 (-9.5%) | 2026-11-21 |
| 93 | spread | `with_public_50_59` | 50-59% of tickets on this side | 32-35 (-8.9%) | -0.8u | 395-390 (-4.2%) | 33-41 (-15.0%) | 23-38 (-28.8%) | 2026-12-27 |
| 94 | moneyline | `follow_move` | FanDuel moved this way | 618-619 (-7.8%) | -5.5u | 321-205 (-3.8%) | 81-60 (+4.0%) | 72-64 (-7.0%) | 2026-11-21 |
| 95 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 81-215 (-9.9%) | +1.8u | 39-77 (+17.1%) | 8-31 (-26.3%) | 7-17 (-3.7%) | 2026-11-21 |
| 96 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 18-42 (-12.2%) | +3.2u | 193-473 (-8.8%) | 23-52 (-17.6%) | 18-40 (-17.0%) | 2026-12-27 |
| 97 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 106-269 (-11.0%) | +5.9u | 39-80 (+1.9%) | 15-36 (-3.6%) | 11-23 (+7.8%) | 2026-11-21 |
| 98 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 167-418 (-11.2%) | +0.2u | 54-110 (-1.5%) | 24-53 (-7.7%) | 19-45 (-9.8%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 548-685 (-11.2%) | -4.4u | 214-321 (-8.3%) | 76-67 (-12.6%) | 73-59 (+0.9%) | 2026-11-21 |
| 100 | moneyline | `sharp_gap` | money % above ticket % | 543-695 (-11.7%) | -4.4u | 206-331 (-10.0%) | 74-70 (-16.0%) | 68-63 (-3.7%) | 2026-11-21 |
| 101 | moneyline | `consensus_gap` | FanDuel better than the other books | 359-294 (-12.3%) | +0.5u | 141-279 (-20.0%) | 71-72 (-12.0%) | 50-42 (-6.9%) | 2026-11-21 |
| 102 | spread | `with_public_65_74` | 65-74% of tickets on this side | 17-23 (-20.1%) | -2.9u | 226-224 (-4.6%) | 33-35 (-7.6%) | 17-23 (-19.7%) | 2026-12-27 |
| 103 | spread | `public_65` | 65%+ of tickets on this side | 29-40 (-20.7%) | -4.8u | 316-355 (-10.6%) | 43-49 (-11.4%) | 29-41 (-21.5%) | 2026-12-27 |
| 104 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 25-91 (-29.3%) | -12.1u | 316-1104 (-19.3%) | 25-99 (-30.8%) | 25-92 (-30.0%) | 2026-12-27 |
| 105 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 106-372 (-27.7%) | -13.2u | 361-970 (-13.2%) | 34-106 (-25.7%) | 34-102 (-26.1%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 15-13 (+2.2%) | 137-173 (-15.7%) | 63-76 (-13.5%) | 173-137 (+6.6%) |
| total | 60-64% | 5-8 (-26.5%) | 79-92 (-12.0%) | 45-46 (-5.9%) | 92-79 (+2.9%) |
| total | 65-74% | 16-13 (+4.3%) | 175-181 (-6.3%) | 97-92 (-2.3%) | 181-175 (-2.5%) |
| total | 75-84% | 21-20 (-3.0%) | 207-209 (-5.5%) | 126-153 (-14.3%) | 209-207 (-3.6%) |
| total | 85-100% | 25-25 (-4.8%) | 375-365 (-4.0%) | 308-300 (-4.1%) | 365-375 (-5.2%) |
| spread | 50-59% | 32-35 (-8.9%) | 395-390 (-4.2%) | 285-260 (-0.5%) | 390-395 (-5.0%) |
| spread | 60-64% | 10-12 (-15.0%) | 170-148 (+1.6%) | 109-94 (+1.8%) | 148-170 (-10.9%) |
| spread | 65-74% | 17-23 (-20.1%) | 226-224 (-4.6%) | 133-135 (-5.6%) | 224-226 (-4.8%) |
| spread | 75-84% | 6-8 (-20.3%) | 76-96 (-16.4%) | 43-57 (-18.7%) | 96-76 (+7.1%) |
| spread | 85-100% | 6-9 (-22.9%) | 14-35 (-45.3%) | 6-14 (-43.0%) | 35-14 (+36.7%) |
| moneyline | 50-59% | 6-0 (+86.6%) | 32-33 (-8.7%) | 23-25 (-11.3%) | 33-32 (+0.0%) |
| moneyline | 60-64% | 0-2 (-100.0%) | 20-13 (+11.8%) | 17-10 (+16.3%) | 13-20 (-21.0%) |
| moneyline | 65-74% | 3-4 (-24.3%) | 35-38 (-12.4%) | 24-24 (-8.3%) | 38-35 (+5.0%) |
| moneyline | 75-84% | 10-4 (+21.9%) | 99-80 (-4.6%) | 72-51 (+2.3%) | 80-99 (+0.3%) |
| moneyline | 85-100% | 91-25 (-3.0%) | 1104-316 (-3.9%) | 725-219 (-3.5%) | 316-1104 (-19.3%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2027-01-02T17:00 | KSU@BAY | Kansas State Wildcats ML +860 | `old_strong` 62-106 (+17.4%) | pin_move, justin_quiet_money+pin, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, justin_quiet_money, follow_move, pin_rlm, justin_fade+line, rlm_ratio, rlm_quiet, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-02T19:00 | BALL@MASS | Ball State Cardinals ML +310 | `old_strong` 62-106 (+17.4%) | pin_move, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, follow_move, justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-02T19:00 | TROY@JMU | Troy Trojans ML +390 | `old_strong` 62-106 (+17.4%) | pin_move, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, follow_move, justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-02T19:00 | EVAN@UNI | Evansville Purple Aces ML +172 | `old_strong` 62-106 (+17.4%) | pin_move, justin_quiet_money+pin, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, justin_quiet_money, money_delta, follow_move, pin_rlm, justin_fade+line, rlm_ratio, rlm_quiet, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-02T21:00 | TNTC@FUR | Tennessee Tech Golden Eagles ML -134 | `old_strong` 62-106 (+17.4%) | pin_move, fade_public_50_59, follow_move, rlm_quiet | yes |
| LEAD | 2027-01-02T21:00 | FOR@LAS | La Salle Explorers ML +158 | `old_strong` 62-106 (+17.4%) | pin_move, pin_holding+good_number, justin_quiet_money+pin, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, justin_quiet_money, money_delta, follow_move, pin_rlm, justin_fade+line, rlm_ratio, rlm_quiet, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-02T21:00 | SBON@SLU | St. Bonaventure Bonnies ML +390 | `old_strong` 62-106 (+17.4%) | pin_move, justin_fade+line+pin, justin_fade+line+pin+limit, pin_holding, follow_move, justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-02T23:00 | ALA@MSST | Mississippi State Bulldogs ML -104 | `old_strong` 62-106 (+17.4%) | pin_move, justin_fade+line+pin, justin_fade+line+pin+limit, fade_public_75_84, pin_holding, follow_move, justin_fade+line, rlm_quiet, fade_public_65 | yes |
| LEAD | 2027-01-02T17:00 | GT@SYR | Under 148.5 (-108) | `old_strong` 96-67 (+13.2%) | pin_rlm, pin_holding, justin_quiet_money, rlm_ratio, justin_fade+line, justin_quiet_money+pin, justin_fade+line+pin, fade_public_65_74, pin_move, follow_move, rlm_quiet, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T17:00 | RUTG@PUR | Under 150.5 (-110) | `pin_rlm` 145-112 (+8.3%) | pin_holding+good_number, pin_holding, pin_value, money_delta, fade_public_60_64, mined_swing_quiet_game, pin_move, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T17:00 | KSU@BAY | Kansas State Wildcats +14.5 (-110) | `justin_quiet_money` 23-15 (+15.6%) | fade_public_65, fade_public_65_74, pin_holding+good_number, pin_holding, justin_quiet_money+pin, justin_fade+line, justin_fade+line+pin, old_strong, follow_move, rlm_quiet, pin_move, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T20:45 | MSU@NEB | Nebraska Cornhuskers -4.5 (-104) | `justin_quiet_money` 23-15 (+15.6%) | fade_public_65, fade_public_75_84, rlm_ratio, money_level, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2027-01-02T17:00 | ARIZ@ISU | Arizona Wildcats ML +125 | `pin_move` 276-286 (+5.6%) | fade_public_60_64, pin_holding | yes |
| COOLING | 2027-01-02T17:00 | HALL@XAV | Seton Hall Pirates ML +255 | `pin_move` 276-286 (+5.6%) | pin_holding, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T17:00 | TOWS@CAMP | Campbell Fighting Camels ML -138 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, with_public_75_84, public_75, public_65, pin_holding, follow_move | yes |
| COOLING | 2027-01-02T18:00 | CLEM@NCST | North Carolina State Wolfpack ML -345 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| COOLING | 2027-01-02T18:00 | USA@APP | Appalachian State Mountaineers ML -220 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, pin_value, money_level, money_moving, sharp_gap | yes |
| COOLING | 2027-01-02T18:30 | WVU@KU | Kansas Jayhawks ML -385 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, money_level, follow_move | yes |
| COOLING | 2027-01-02T19:00 | WASH@MICH | Michigan Wolverines ML -800 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, money_level, consensus_gap | yes |
| COOLING | 2027-01-02T19:00 | BUFF@KENT | Buffalo Bulls ML +240 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, pin_holding, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T19:00 | STON@HOF | Stony Brook Seawolves ML -170 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, follow_move, consensus_gap | yes |
| COOLING | 2027-01-02T19:30 | DAY@DAV | Davidson Wildcats ML -200 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, pin_value, money_level | yes |
| COOLING | 2027-01-02T20:00 | SIU@VALP | Southern Illinois Salukis ML +190 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, auto_pin_value+fade60+pin_hold, pin_holding, pin_value, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T20:00 | TOL@CMU | Toledo Rockets ML -176 | `pin_move` 276-286 (+5.6%) | public_75, public_65, pin_holding, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| COOLING | 2027-01-02T21:00 | PRST@MONT | Portland State Vikings ML -122 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, pin_holding, consensus_gap |  |
| COOLING | 2027-01-02T21:00 | MOSU@NMSU | New Mexico State Aggies ML -720 | `pin_move` 276-286 (+5.6%) | public_75, public_65, pin_holding, with_public_85_100, money_level, follow_move | yes |
| COOLING | 2027-01-02T21:30 | GMU@URI | George Mason Patriots ML -188 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, money_level, follow_move | yes |
| COOLING | 2027-01-02T23:00 | UCLA@MD | UCLA Bruins ML -215 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, public_75, public_65, pin_holding, with_public_85_100, money_level | yes |
| COOLING | 2027-01-03T00:00 | SCU@PAC | Santa Clara Broncos ML -275 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, pin_holding, follow_move, consensus_gap |  |
| COOLING | 2027-01-03T01:00 | PEPP@PORT | Pepperdine Waves ML -200 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, pin_holding, consensus_gap | yes |
| COOLING | 2027-01-03T01:15 | NEV@WYO | Nevada Wolf Pack ML -111 | `pin_move` 276-286 (+5.6%) | pin_holding, consensus_gap | yes |
| COOLING | 2027-01-03T01:30 | AUB@TXAM | Auburn Tigers ML +158 | `pin_move` 276-286 (+5.6%) | pin_holding+good_number, pin_holding, money_delta, pin_rlm, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-02T17:00 | KSU@BAY | Over 154.5 (-115) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move, public_65, with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T17:00 | TOWS@CAMP | Over 139.5 (-115) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move, public_65, with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T18:30 | WVU@KU | Under 147.5 (-108) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, fade_public_65_74, pin_move, fade_public_65 | yes |
| LEAD | 2027-01-02T19:00 | WMU@AKR | Over 148.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move |  |
| LEAD | 2027-01-02T19:00 | BALL@MASS | Under 143.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_move, follow_move |  |
| LEAD | 2027-01-02T19:00 | OHIO@BGSU | Under 160.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move | yes |
| LEAD | 2027-01-02T19:00 | LT@ODU | Over 132.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move, public_65, public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T20:00 | SIU@VALP | Over 156.5 (-115) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_move, follow_move | yes |
| LEAD | 2027-01-02T21:00 | MIZZ@ARK | Under 151.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, fade_public_50_59, pin_move, follow_move | yes |
| LEAD | 2027-01-02T21:00 | UNC@BC | Under 144.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move |  |
| LEAD | 2027-01-02T21:00 | FOR@LAS | Over 146.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move |  |
| LEAD | 2027-01-02T21:00 | SBON@SLU | Under 151.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_move |  |
| LEAD | 2027-01-02T22:00 | UTU@EWU | Over 162.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_move | yes |
| LEAD | 2027-01-02T23:00 | FLA@TEX | Under 152.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, justin_quiet_money, pin_value, money_delta, justin_quiet_money+pin, fade_public_50_59, pin_move, follow_move, sharp_gap, money_moving | yes |
| LEAD | 2027-01-03T00:00 | DEN@SF | Under 137.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move |  |
| LEAD | 2027-01-03T01:00 | VAN@TENN | Under 146.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, consensus_gap, pin_value, pin_move, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-03T01:00 | GC@UCD | Over 155.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move |  |
| LEAD | 2027-01-03T01:15 | NEV@WYO | Over 148.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move |  |
| LEAD | 2027-01-03T02:00 | UCSD@LBSU | Over 145.5 (-110) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move, follow_move |  |
| LEAD | 2027-01-03T03:00 | CSB@SAC | Under 155.5 (-106) | `pin_holding+good_number` 33-25 (+8.4%) | pin_holding, pin_value, pin_move | yes |
| LEAD | 2027-01-02T17:00 | TTU@CIN | Cincinnati Bearcats -1.5 (-110) | `fade_public_65` 111-91 (+5.1%) | fade_public_65_74, money_moving, sharp_gap | yes |
| LEAD | 2027-01-02T17:00 | ARIZ@ISU | Iowa State Cyclones -2.5 (-120) | `fade_public_65` 111-91 (+5.1%) | justin_fade+line, fade_public_75_84, pin_value, follow_move, rlm_quiet, money_delta | yes |
| LEAD | 2027-01-02T17:00 | GT@SYR | Georgia Tech Yellow Jackets +16.5 (-118) | `fade_public_65` 111-91 (+5.1%) | fade_public_65_74 | yes |
| LEAD | 2027-01-02T17:30 | DUQ@VCU | Duquesne Dukes +14.5 (-110) | `fade_public_65` 111-91 (+5.1%) | fade_public_75_84 | yes |
| LEAD | 2027-01-02T19:15 | CAL@DUKE | California Bears +16.5 (-110) | `fade_public_65` 111-91 (+5.1%) | fade_public_85_100 | yes |
| COOLING | 2027-01-02T17:00 | RUTG@PUR | Purdue Boilermakers -8.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, follow_move, pin_move |  |
| COOLING | 2027-01-02T17:00 | TOWS@CAMP | Campbell Fighting Camels -2.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, follow_move, pin_move |  |
| COOLING | 2027-01-02T18:00 | CLEM@NCST | North Carolina State Wolfpack -7.5 (-120) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_value, pin_move, consensus_gap | yes |
| COOLING | 2027-01-02T18:30 | WVU@KU | Kansas Jayhawks -8.5 (-112) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, fade_public_50_59, pin_move | yes |
| COOLING | 2027-01-02T19:00 | WASH@MICH | Michigan Wolverines -12.5 (-102) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move | yes |
| COOLING | 2027-01-02T19:00 | BALL@MASS | Ball State Cardinals +8.5 (-102) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move |  |
| COOLING | 2027-01-02T19:00 | ELON@WM | William & Mary Tribe -9.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move |  |
| COOLING | 2027-01-02T19:00 | EVAN@UNI | Evansville Purple Aces +4.5 (-102) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, follow_move, pin_move | yes |
| COOLING | 2027-01-02T19:15 | CAL@DUKE | Duke Blue Devils -16.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, with_public_85_100, public_75, pin_value, money_level, follow_move, pin_move, public_65 | yes |
| COOLING | 2027-01-02T20:00 | SIU@VALP | Southern Illinois Salukis +5.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move |  |
| COOLING | 2027-01-02T21:00 | UNC@BC | North Carolina Tar Heels -1.5 (-100) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move | yes |
| COOLING | 2027-01-02T21:00 | PRST@MONT | Portland State Vikings -1.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_value, pin_move |  |
| COOLING | 2027-01-02T21:00 | FOR@LAS | La Salle Explorers +4.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_value, pin_move, consensus_gap |  |
| COOLING | 2027-01-02T21:30 | GMU@URI | George Mason Patriots -4.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move |  |
| COOLING | 2027-01-02T23:00 | STAN@LOU | Louisville Cardinals -12.5 (-120) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_value, follow_move, pin_move, consensus_gap |  |
| COOLING | 2027-01-02T23:00 | UCLA@MD | UCLA Bruins -5.5 (-105) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_value, pin_move |  |
| COOLING | 2027-01-02T23:00 | DEL@LIB | Liberty Flames -10.5 (-105) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move | yes |
| COOLING | 2027-01-03T01:00 | COLO@OKST | Oklahoma State Cowboys -12.5 (-120) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_value, pin_move |  |
| COOLING | 2027-01-03T01:00 | UND@UNLV | UNLV Rebels -16.5 (-110) | `pin_holding+good_number` 31-24 (+7.0%) | pin_holding, pin_move |  |
| LEAD | 2027-01-02T20:00 | TOL@CMU | Over 156.5 (-110) | `pin_holding` 41-33 (+5.9%) | pin_move, follow_move | yes |
| LEAD | 2027-01-02T21:30 | SIUE@WIU | Under 131.5 (-110) | `pin_holding` 41-33 (+5.9%) | pin_move, follow_move | yes |
| LEAD | 2027-01-03T01:00 | PEPP@PORT | Under 151.5 (-110) | `pin_holding` 41-33 (+5.9%) | pin_move, follow_move | yes |
| COOLING | 2027-01-02T18:00 | NJIT@UMBC | Under 142.5 (-112) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T18:00 | LMC@LIU | Over 139.5 (-114) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T19:00 | USC@IND | Over 153.5 (-110) | `consensus_gap` 177-146 (+3.6%) | public_65, public_75, with_public_85_100, money_level | yes |
| COOLING | 2027-01-02T19:00 | BUFF@KENT | Over 142.5 (-115) | `consensus_gap` 177-146 (+3.6%) | pin_value | yes |
| COOLING | 2027-01-02T19:00 | STON@HOF | Under 130.5 (-110) | `consensus_gap` 177-146 (+3.6%) | pin_value, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T19:00 | WOF@UNCG | Over 149.5 (-115) | `consensus_gap` 177-146 (+3.6%) | with_public_50_59, money_level | yes |
| COOLING | 2027-01-02T19:00 | OHIO@BGSU | Over 160.5 (-110) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T19:00 | TROY@JMU | Over 144.5 (-115) | `consensus_gap` 177-146 (+3.6%) | pin_value, with_public_60_64, money_level | yes |
| COOLING | 2027-01-02T19:00 | ECU@UAB | Under 150.5 (-110) | `consensus_gap` 177-146 (+3.6%) | fade_public_65_74, fade_public_65 | yes |
| COOLING | 2027-01-02T19:00 | CCSU@CHS | Under 127.5 (-118) | `consensus_gap` 177-146 (+3.6%) | justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T19:00 | BU@LEH | Under 145.5 (-114) | `consensus_gap` 177-146 (+3.6%) | fade_public_65_74, fade_public_65 | yes |
| COOLING | 2027-01-02T19:00 | UTA@STET | Under 158.5 (-115) | `consensus_gap` 177-146 (+3.6%) | - |  |
| COOLING | 2027-01-02T19:00 | EKY@QUC | Under 165.5 (-114) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T20:00 | SIU@VALP | Under 156.5 (-105) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T20:00 | TOL@CMU | Under 156.5 (-110) | `consensus_gap` 177-146 (+3.6%) | pin_value | yes |
| COOLING | 2027-01-02T20:30 | FIU@SHSU | Over 162.5 (-115) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T21:00 | UK@OKLA | Under 146.5 (-110) | `consensus_gap` 177-146 (+3.6%) | pin_value, fade_public_75_84, fade_public_65 | yes |
| COOLING | 2027-01-02T21:00 | NCAT@COFC | Over 157.5 (-115) | `consensus_gap` 177-146 (+3.6%) | follow_move |  |
| COOLING | 2027-01-02T21:00 | PRST@MONT | Under 147.5 (-110) | `consensus_gap` 177-146 (+3.6%) | pin_value | yes |
| COOLING | 2027-01-02T21:00 | CSN@UVU | Under 161.5 (-110) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T21:00 | JOES@GW | Over 146.5 (-115) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T21:30 | USI@SEMO | Over 145.5 (-110) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T21:30 | IW@HCU | Over 139.5 (-112) | `consensus_gap` 177-146 (+3.6%) | - |  |
| COOLING | 2027-01-02T22:00 | HAW@SJSU | Under 146.5 (-105) | `consensus_gap` 177-146 (+3.6%) | pin_value |  |
| COOLING | 2027-01-02T22:00 | UTU@EWU | Under 162.5 (-110) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T22:00 | SUU@IDHO | Over 150.5 (-115) | `consensus_gap` 177-146 (+3.6%) | pin_value |  |
| COOLING | 2027-01-02T22:00 | ARPB@AAMU | Under 139.5 (-108) | `consensus_gap` 177-146 (+3.6%) | - |  |
| COOLING | 2027-01-02T22:00 | UNA@LIP | Over 160.5 (-112) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-02T23:00 | STAN@LOU | Over 141.5 (-115) | `consensus_gap` 177-146 (+3.6%) | pin_move, follow_move |  |
| COOLING | 2027-01-02T23:00 | UCLA@MD | Under 147.5 (-110) | `consensus_gap` 177-146 (+3.6%) | pin_value |  |
| COOLING | 2027-01-02T23:00 | DEL@LIB | Over 142.5 (-115) | `consensus_gap` 177-146 (+3.6%) | pin_value, follow_move |  |
| COOLING | 2027-01-03T00:00 | SCU@PAC | Over 152.5 (-110) | `consensus_gap` 177-146 (+3.6%) | pin_value, follow_move |  |
| COOLING | 2027-01-03T00:00 | NE@UNCW | Under 156.5 (-110) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-03T00:00 | JAC@AC | Under 142.5 (-114) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-03T01:00 | TCU@HOU | Under 143.5 (-108) | `consensus_gap` 177-146 (+3.6%) | justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-03T01:00 | PEPP@PORT | Over 151.5 (-110) | `consensus_gap` 177-146 (+3.6%) | pin_value | yes |
| COOLING | 2027-01-03T03:00 | BYU@ASU | Under 152.5 (-110) | `consensus_gap` 177-146 (+3.6%) | - | yes |
| COOLING | 2027-01-03T03:00 | CSB@SAC | Over 155.5 (-114) | `consensus_gap` 177-146 (+3.6%) | follow_move | yes |
| LEAD | 2027-01-02T18:00 | CLEM@NCST | Under 138.5 (-110) | `justin_quiet_money` 29-23 (+7.1%) | rlm_ratio, justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T19:00 | USC@IND | Under 153.5 (-110) | `justin_quiet_money` 29-23 (+7.1%) | rlm_ratio, justin_fade+line, money_delta, follow_move, rlm_quiet, fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T19:00 | WOF@UNCG | Under 149.5 (-105) | `justin_quiet_money` 29-23 (+7.1%) | fade_public_50_59, follow_move, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T19:00 | UVM@BING | Under 135.5 (-108) | `justin_quiet_money` 29-23 (+7.1%) | rlm_ratio, justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T20:45 | MSU@NEB | Under 149.5 (-105) | `justin_quiet_money` 29-23 (+7.1%) | rlm_ratio, justin_fade+line, follow_move, rlm_quiet, fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T17:00 | TTU@CIN | Over 137.5 (-110) | `pin_value` 407-342 (+3.0%) | public_65, with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T17:00 | ARIZ@ISU | Over 149.5 (-115) | `pin_value` 407-342 (+3.0%) | public_65, with_public_75_84, public_75, money_level | yes |
| LEAD | 2027-01-02T17:00 | GT@SYR | Over 148.5 (-112) | `pin_value` 407-342 (+3.0%) | with_public_65_74, public_65, money_level | yes |
| LEAD | 2027-01-02T17:00 | HALL@XAV | Under 141.5 (-110) | `pin_value` 407-342 (+3.0%) | fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T17:00 | OSU@IOWA | Under 141.5 (-110) | `pin_value` 407-342 (+3.0%) | justin_fade+line, follow_move, rlm_quiet, fade_public_75_84, fade_public_65 | yes |
| LEAD | 2027-01-02T18:00 | CLEM@NCST | Over 138.5 (-110) | `pin_value` 407-342 (+3.0%) | public_65, public_75, with_public_85_100, money_level | yes |
| LEAD | 2027-01-02T18:00 | CHAT@CIT | Under 145.5 (-110) | `pin_value` 407-342 (+3.0%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2027-01-02T18:00 | USA@APP | Under 134.5 (-105) | `pin_value` 407-342 (+3.0%) | fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T19:00 | WASH@MICH | Under 161.5 (-110) | `pin_value` 407-342 (+3.0%) | with_public_50_59, follow_move, money_level | yes |
| LEAD | 2027-01-02T19:00 | PROV@DEP | Over 140.5 (-110) | `pin_value` 407-342 (+3.0%) | follow_move, public_65, with_public_75_84, public_75, money_level | yes |
| LEAD | 2027-01-02T19:00 | ORE@PSU | Over 154.5 (-115) | `pin_value` 407-342 (+3.0%) | with_public_60_64, money_level | yes |
| LEAD | 2027-01-02T19:00 | ELON@WM | Over 160.5 (-110) | `pin_value` 407-342 (+3.0%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2027-01-02T19:00 | DREX@HAMP | Under 135.5 (-110) | `pin_value` 407-342 (+3.0%) | - | yes |
| LEAD | 2027-01-02T19:00 | EVAN@UNI | Under 149.5 (-105) | `pin_value` 407-342 (+3.0%) | fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| LEAD | 2027-01-02T19:15 | CAL@DUKE | Under 146.5 (-105) | `pin_value` 407-342 (+3.0%) | fade_public_60_64 | yes |
| LEAD | 2027-01-02T19:30 | DAY@DAV | Over 138.5 (-110) | `pin_value` 407-342 (+3.0%) | follow_move, public_65, public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T20:00 | USM@GASO | Over 158.5 (-115) | `pin_value` 407-342 (+3.0%) | - | yes |
| LEAD | 2027-01-02T20:30 | VT@WAKE | Under 150.5 (-110) | `pin_value` 407-342 (+3.0%) | with_public_60_64, follow_move, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T20:45 | MSU@NEB | Over 149.5 (-115) | `pin_value` 407-342 (+3.0%) | public_65, public_75, with_public_85_100, money_level | yes |
| LEAD | 2027-01-02T21:00 | TNTC@FUR | Under 172.5 (-110) | `pin_value` 407-342 (+3.0%) | follow_move, public_65, with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T21:00 | ARST@MRSH | Under 169.5 (-110) | `pin_value` 407-342 (+3.0%) | - |  |
| LEAD | 2027-01-02T21:30 | SIUE@WIU | Over 131.5 (-110) | `pin_value` 407-342 (+3.0%) | - | yes |
| LEAD | 2027-01-02T21:30 | TNST@EIU | Over 145.5 (-115) | `pin_value` 407-342 (+3.0%) | - |  |
| LEAD | 2027-01-02T21:30 | GMU@URI | Over 138.5 (-110) | `pin_value` 407-342 (+3.0%) | public_65, public_75, with_public_85_100 | yes |
| LEAD | 2027-01-02T22:00 | INST@ILST | Over 143.5 (-110) | `pin_value` 407-342 (+3.0%) | - |  |
| LEAD | 2027-01-02T23:00 | ALA@MSST | Over 167.5 (-110) | `pin_value` 407-342 (+3.0%) | follow_move, public_65, public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| LEAD | 2027-01-02T23:00 | NAU@IDST | Under 143.5 (-110) | `pin_value` 407-342 (+3.0%) | follow_move |  |
| LEAD | 2027-01-03T01:00 | COLO@OKST | Over 154.5 (-110) | `pin_value` 407-342 (+3.0%) | - | yes |
| LEAD | 2027-01-03T01:00 | ILL@WIS | Over 166.5 (-110) | `pin_value` 407-342 (+3.0%) | - | yes |
| LEAD | 2027-01-03T01:00 | UNM@UTEP | Under 147.5 (-110) | `pin_value` 407-342 (+3.0%) | - | yes |
| LEAD | 2027-01-03T01:30 | AUB@TXAM | Over 163.5 (-106) | `pin_value` 407-342 (+3.0%) | - | yes |
| LEAD | 2027-01-02T17:30 | DUQ@VCU | Under 144.5 (-105) | `justin_fade+line` 24-20 (+5.2%) | follow_move, rlm_quiet, fade_public_75_84, fade_public_65 | yes |
| LEAD | 2027-01-02T18:00 | ULM@CCAR | Under 145.5 (-105) | `justin_fade+line` 24-20 (+5.2%) | money_delta, fade_public_65_74, follow_move, rlm_quiet, fade_public_65 | yes |
| LEAD | 2027-01-02T21:00 | UMES@MORG | Under 135.5 (-108) | `justin_fade+line` 24-20 (+5.2%) | follow_move, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| COOLING | 2027-01-02T17:00 | ARIZ@ISU | Arizona Wildcats +2.5 (-102) | `pin_holding` 37-32 (+2.2%) | with_public_75_84, public_75, money_level, pin_move, money_moving, sharp_gap, public_65 | yes |
| COOLING | 2027-01-02T19:00 | TROY@JMU | Troy Trojans +9.5 (-102) | `pin_holding` 37-32 (+2.2%) | follow_move, pin_move | yes |
| COOLING | 2027-01-02T21:00 | TNTC@FUR | Tennessee Tech Golden Eagles -2.5 (-102) | `pin_holding` 37-32 (+2.2%) | follow_move, pin_move | yes |
| COOLING | 2027-01-02T21:00 | MOSU@NMSU | New Mexico State Aggies -11.5 (-110) | `pin_holding` 37-32 (+2.2%) | follow_move, pin_move | yes |
| COOLING | 2027-01-03T01:00 | ILL@WIS | Illinois Fighting Illini -14.5 (-102) | `pin_holding` 37-32 (+2.2%) | pin_move | yes |
| COOLING | 2027-01-02T17:00 | TTU@CIN | Under 137.5 (-110) | `money_delta` 284-259 (+0.2%) | fade_public_75_84, fade_public_65 | yes |
| COOLING | 2027-01-02T17:00 | ARIZ@ISU | Under 149.5 (-105) | `money_delta` 284-259 (+0.2%) | fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2027-01-02T17:00 | KSU@BAY | Under 154.5 (-105) | `money_delta` 284-259 (+0.2%) | fade_public_75_84, fade_public_65 | yes |
| COOLING | 2027-01-02T18:00 | UGA@MISS | Under 150.5 (-106) | `money_delta` 284-259 (+0.2%) | fade_public_65_74, fade_public_65 | yes |
| COOLING | 2027-01-02T18:00 | VMI@WCU | Under 147.5 (-105) | `money_delta` 284-259 (+0.2%) | fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2027-01-02T19:00 | PROV@DEP | Under 140.5 (-110) | `money_delta` 284-259 (+0.2%) | fade_public_75_84, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2027-01-02T20:30 | SCAR@LSU | Under 149.5 (-106) | `money_delta` 284-259 (+0.2%) | fade_public_85_100, sharp_gap, fade_public_65, money_moving | yes |
| COOLING | 2027-01-02T18:00 | UGA@MISS | Ole Miss Rebels -9.5 (-120) | `fade_public_50_59` 35-32 (+0.4%) | money_level, money_moving, money_delta, sharp_gap | yes |
| COOLING | 2027-01-02T19:00 | USC@IND | Indiana Hoosiers -6.5 (-120) | `fade_public_50_59` 35-32 (+0.4%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T17:00 | TTU@CIN | Cincinnati Bearcats ML -120 | `with_public_50_59` 6-0 (+86.6%) | consensus_gap | yes |
| TRIAL | 2027-01-02T19:00 | DREX@HAMP | Drexel Dragons ML -120 | `with_public_50_59` 6-0 (+86.6%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T21:00 | UNC@BC | Boston College Eagles ML -108 | `with_public_50_59` 6-0 (+86.6%) | follow_move | yes |
| TRIAL | 2027-01-02T21:00 | TNTC@FUR | Furman Paladins ML +112 | `with_public_50_59` 6-0 (+86.6%) | pin_value, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T19:00 | WOF@UNCG | UNC Greensboro Spartans ML -111 | `with_public_75_84` 10-4 (+21.9%) | public_75, public_65, money_level | yes |
| TRIAL | 2027-01-02T19:00 | UTA@STET | Stetson Hatters ML -122 | `with_public_75_84` 10-4 (+21.9%) | public_75, public_65, money_level, consensus_gap | yes |
| TRIAL | 2027-01-02T21:00 | UK@OKLA | Kentucky Wildcats ML -115 | `with_public_75_84` 10-4 (+21.9%) | public_75, public_65, money_level, money_moving, sharp_gap, consensus_gap | yes |
| TRIAL | 2027-01-02T23:00 | ALA@MSST | Alabama Crimson Tide ML -115 | `with_public_75_84` 10-4 (+21.9%) | public_75, public_65, money_level, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-03T01:00 | VAN@TENN | Vanderbilt Commodores ML -150 | `with_public_75_84` 10-4 (+21.9%) | public_75, public_65, money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T19:00 | MIA@PITT | Under 151.5 (-105) | `fade_public_60_64` 8-5 (+17.2%) | sharp_gap, money_moving | yes |
| TRIAL | 2027-01-02T19:00 | ORE@PSU | Under 154.5 (-105) | `fade_public_60_64` 8-5 (+17.2%) | sharp_gap, money_moving | yes |
| TRIAL | 2027-01-02T19:00 | TROY@JMU | Under 144.5 (-105) | `fade_public_60_64` 8-5 (+17.2%) | sharp_gap, money_moving | yes |
| TRIAL | 2027-01-02T20:30 | VT@WAKE | Over 150.5 (-110) | `fade_public_60_64` 8-5 (+17.2%) | - | yes |
| TRIAL | 2027-01-02T21:00 | UTAH@UCF | Under 148.5 (-110) | `fade_public_60_64` 8-5 (+17.2%) | - | yes |
| TRIAL | 2027-01-02T20:45 | MSU@NEB | Michigan State Spartans ML +142 | `fade_public_60_64` 2-0 (+97.1%) | money_level, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T18:00 | UGA@MISS | Over 150.5 (-114) | `with_public_65_74` 16-13 (+4.3%) | follow_move, public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T18:00 | CHAT@CIT | Over 145.5 (-110) | `with_public_65_74` 16-13 (+4.3%) | follow_move, public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T18:00 | ULM@CCAR | Over 145.5 (-115) | `with_public_65_74` 16-13 (+4.3%) | public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T18:30 | WVU@KU | Over 147.5 (-112) | `with_public_65_74` 16-13 (+4.3%) | follow_move, public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T19:00 | ELON@WM | Under 160.5 (-110) | `with_public_65_74` 16-13 (+4.3%) | follow_move, public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T19:00 | ECU@UAB | Over 150.5 (-110) | `with_public_65_74` 16-13 (+4.3%) | public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T19:00 | BU@LEH | Over 145.5 (-106) | `with_public_65_74` 16-13 (+4.3%) | public_65, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T21:30 | SCST@HOW | Under 147.5 (-114) | `with_public_65_74` 16-13 (+4.3%) | public_65, money_level | yes |
| TRIAL | 2027-01-02T19:00 | PROV@DEP | Providence Friars ML +102 | `fade_public_65_74` 4-3 (+16.9%) | auto_consensus_gap+fade60+fd_ok, auto_consensus_gap+fade60+pin_hold, money_moving, sharp_gap, consensus_gap, fade_public_65 | yes |
| TRIAL | 2027-01-02T23:00 | FLA@TEX | Florida Gators ML -102 | `fade_public_65_74` 4-3 (+16.9%) | justin_quiet_money, money_level, follow_move, pin_rlm, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2027-01-02T21:00 | MIZZ@ARK | Over 151.5 (-110) | `with_public_50_59` 15-13 (+2.2%) | sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T23:00 | FLA@TEX | Over 152.5 (-110) | `with_public_50_59` 15-13 (+2.2%) | money_level | yes |
| TRIAL | 2027-01-02T19:00 | WASH@MICH | Over 161.5 (-110) | `fade_public_50_59` 13-15 (-11.4%) | - | yes |
| TRIAL | 2027-01-02T19:00 | PROV@DEP | DePaul Blue Demons ML -122 | `with_public_65_74` 3-4 (-24.3%) | public_65, money_level, follow_move | yes |
| TRIAL | 2027-01-02T23:00 | FLA@TEX | Texas Longhorns ML -118 | `with_public_65_74` 3-4 (-24.3%) | public_65 | yes |
| TRIAL | 2027-01-02T17:00 | RUTG@PUR | Rutgers Scarlet Knights ML +310 | `auto_consensus_gap+fade60+pin_hold` 3-7 (-21.0%) | consensus_gap, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2027-01-03T01:00 | ILL@WIS | Wisconsin Badgers ML +760 | `auto_consensus_gap+fade60+pin_hold` 3-7 (-21.0%) | follow_move, justin_fade+line, rlm_quiet, consensus_gap, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2027-01-02T21:30 | SCST@HOW | Over 147.5 (-106) | `fade_public_65_74` 13-16 (-14.2%) | sharp_gap, fade_public_65, money_moving | yes |
| TRIAL | 2027-01-02T17:30 | DUQ@VCU | VCU Rams -14.5 (-110) | `with_public_75_84` 6-8 (-20.3%) | public_75, money_level, money_moving, sharp_gap, public_65 | yes |
| TRIAL | 2027-01-02T20:45 | MSU@NEB | Michigan State Spartans +4.5 (-118) | `with_public_75_84` 6-8 (-20.3%) | public_75, pin_value, public_65 | yes |
| TRIAL | 2027-01-02T17:00 | ARIZ@ISU | Iowa State Cyclones ML -150 | `with_public_60_64` 0-2 (-100.0%) | money_level, follow_move, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T20:45 | MSU@NEB | Nebraska Cornhuskers ML -176 | `with_public_60_64` 0-2 (-100.0%) | follow_move | yes |
| TRIAL | 2027-01-02T17:00 | RUTG@PUR | Over 150.5 (-110) | `with_public_60_64` 5-8 (-26.5%) | follow_move | yes |
| TRIAL | 2027-01-02T19:00 | MIA@PITT | Over 151.5 (-115) | `with_public_60_64` 5-8 (-26.5%) | follow_move, money_level | yes |
| TRIAL | 2027-01-02T19:15 | CAL@DUKE | Over 146.5 (-115) | `with_public_60_64` 5-8 (-26.5%) | follow_move, sharp_gap, money_level, money_moving | yes |
| TRIAL | 2027-01-02T21:00 | UTAH@UCF | Over 148.5 (-110) | `with_public_60_64` 5-8 (-26.5%) | money_level | yes |
| TRIAL | 2027-01-02T21:00 | MOSU@NMSU | Missouri State Bears ML +530 | `auto_pin_value+fade60+pin_hold` 2-6 (-43.5%) | pin_value, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2027-01-03T01:00 | COLO@OKST | Colorado Buffaloes ML +660 | `auto_pin_value+fade60+pin_hold` 2-6 (-43.5%) | pin_value, fade_public_85_100, fade_public_65 | yes |
| TRIAL | 2027-01-02T17:00 | TOWS@CAMP | Towson Tigers ML +116 | `fade_public_75_84` 4-10 (-38.5%) | money_level, money_delta, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2027-01-02T19:00 | WOF@UNCG | Wofford Terriers ML -108 | `fade_public_75_84` 4-10 (-38.5%) | money_moving, sharp_gap, consensus_gap, fade_public_65 | yes |
| TRIAL | 2027-01-02T19:00 | UTA@STET | Texas-Arlington Mavericks ML +102 | `fade_public_75_84` 4-10 (-38.5%) | justin_quiet_money, follow_move, rlm_ratio, money_moving, sharp_gap, fade_public_65 | yes |
| TRIAL | 2027-01-02T21:00 | UK@OKLA | Oklahoma Sooners ML -104 | `fade_public_75_84` 4-10 (-38.5%) | fade_public_65 | yes |
| TRIAL | 2027-01-03T01:00 | VAN@TENN | Tennessee Volunteers ML +126 | `fade_public_75_84` 4-10 (-38.5%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T17:00 | TTU@CIN | Texas Tech Red Raiders ML -100 | `fade_public_50_59` 0-6 (-100.0%) | justin_quiet_money, money_level, follow_move, rlm_ratio, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T19:00 | DREX@HAMP | Hampton Pirates ML -100 | `fade_public_50_59` 0-6 (-100.0%) | - | yes |
| TRIAL | 2027-01-02T21:00 | UNC@BC | North Carolina Tar Heels ML -111 | `fade_public_50_59` 0-6 (-100.0%) | money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T18:00 | CHAT@CIT | Chattanooga Mocs -6.5 (-110) | `pin_value` 348-304 (-0.3%) | - | yes |
| BENCH | 2027-01-02T19:00 | BUFF@KENT | Kent State Golden Flashes -6.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | WMU@AKR | Akron Zips -8.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | OHIO@BGSU | Ohio Bobcats +1.5 (-122) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-02T19:00 | DREX@HAMP | Hampton Pirates +1.5 (-110) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-02T19:00 | TROY@JMU | James Madison Dukes -9.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T19:30 | DAY@DAV | Davidson Wildcats -4.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T20:00 | USM@GASO | Georgia Southern Eagles -2.5 (-114) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T20:00 | TOL@CMU | Central Michigan Chippewas +4.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T20:30 | VT@WAKE | Virginia Tech Hokies +1.5 (-110) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-02T21:00 | TNTC@FUR | Furman Paladins +2.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T21:00 | MOSU@NMSU | Missouri State Bears +11.5 (-110) | `pin_value` 348-304 (-0.3%) | - | yes |
| BENCH | 2027-01-02T21:00 | SBON@SLU | Saint Louis Billikens -9.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-02T21:30 | SIUE@WIU | Western Illinois Leathernecks +5.5 (-114) | `pin_value` 348-304 (-0.3%) | follow_move |  |
| BENCH | 2027-01-02T21:30 | TNST@EIU | Eastern Illinois Panthers +12.5 (-120) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-02T22:00 | HAW@SJSU | Hawaii Warriors +2.5 (-115) | `pin_value` 348-304 (-0.3%) | follow_move |  |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Jacksonville State Gamecocks +7.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap |  |
| BENCH | 2027-01-02T23:00 | ALA@MSST | Alabama Crimson Tide -1.5 (-105) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-02T23:00 | NAU@IDST | Northern Arizona Lumberjacks -1.5 (-110) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-03T00:00 | SCU@PAC | Santa Clara Broncos -6.5 (-110) | `pin_value` 348-304 (-0.3%) | follow_move |  |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Tennessee Volunteers +3.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap | yes |
| BENCH | 2027-01-03T01:00 | ILL@WIS | Wisconsin Badgers +14.5 (-120) | `pin_value` 348-304 (-0.3%) | follow_move, consensus_gap | yes |
| BENCH | 2027-01-03T01:00 | GC@UCD | UC Davis Aggies +13.5 (-120) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-03T01:00 | PEPP@PORT | Pepperdine Waves -4.5 (-115) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-03T01:15 | NEV@WYO | Wyoming Cowboys +1.5 (-122) | `pin_value` 348-304 (-0.3%) | - |  |
| BENCH | 2027-01-03T02:00 | UCSD@LBSU | Long Beach State 49ers +2.5 (-120) | `pin_value` 348-304 (-0.3%) | consensus_gap |  |
| BENCH | 2027-01-03T03:00 | CSB@SAC | Cal State Bakersfield Roadrunners +2.5 (-112) | `pin_value` 348-304 (-0.3%) | consensus_gap |  |
| BENCH | 2027-01-02T21:00 | PRST@MONT | Over 147.5 (-110) | `pin_move` 452-415 (-0.5%) | follow_move | yes |
| BENCH | 2027-01-02T17:00 | HALL@XAV | Over 141.5 (-110) | `follow_move` 648-601 (-0.8%) | public_65, with_public_75_84, public_75, money_level | yes |
| BENCH | 2027-01-02T18:00 | USA@APP | Over 134.5 (-115) | `follow_move` 648-601 (-0.8%) | public_65, with_public_75_84, public_75, money_level | yes |
| BENCH | 2027-01-02T18:00 | VMI@WCU | Over 147.5 (-115) | `follow_move` 648-601 (-0.8%) | public_65, with_public_75_84, public_75, money_level | yes |
| BENCH | 2027-01-02T18:00 | COLG@LAF | Over 141.5 (-110) | `follow_move` 648-601 (-0.8%) | public_65, with_public_75_84, public_75, money_level | yes |
| BENCH | 2027-01-02T18:00 | NJIT@UMBC | Over 142.5 (-108) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T18:00 | LMC@LIU | Under 139.5 (-106) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | BUFF@KENT | Under 142.5 (-105) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | STON@HOF | Over 130.5 (-110) | `follow_move` 648-601 (-0.8%) | public_65, public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T19:00 | MTU@KENN | Over 147.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | EMU@M-OH | Over 144.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | DREX@HAMP | Over 135.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | EVAN@UNI | Over 149.5 (-115) | `follow_move` 648-601 (-0.8%) | public_65, with_public_75_84, public_75, money_level | yes |
| BENCH | 2027-01-02T19:00 | BUCK@NAVY | Under 130.5 (-108) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | HC@AMER | Over 143.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T19:00 | EKY@QUC | Over 165.5 (-106) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T20:00 | USM@GASO | Under 158.5 (-105) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T20:30 | FIU@SHSU | Under 162.5 (-105) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T20:30 | COOK@FAMU | Over 142.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | UK@OKLA | Over 146.5 (-110) | `follow_move` 648-601 (-0.8%) | public_65, with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T21:00 | CSN@UVU | Over 161.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T21:00 | MOSU@NMSU | Over 136.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | JOES@GW | Under 146.5 (-105) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T21:00 | ME@BRY | Under 130.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | JKST@ALCN | Under 153.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:00 | MVSU@ALST | Under 134.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T21:30 | USI@SEMO | Under 145.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T21:30 | DSU@COPP | Over 133.5 (-112) | `follow_move` 648-601 (-0.8%) | public_65, public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T22:00 | ETSU@SAM | Over 147.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Under 145.5 (-105) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T22:00 | ARMY@L-MD | Over 139.5 (-112) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T22:00 | SOU@TXSO | Under 158.5 (-114) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T22:00 | UNA@LIP | Under 160.5 (-108) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | UNF@TARL | Over 159.5 (-112) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T22:30 | GRAM@PV | Under 143.5 (-106) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T22:30 | AMCC@UTRGV | Under 140.5 (-108) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T23:00 | SMU@UVA | Under 148.5 (-105) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-03T00:00 | NE@UNCW | Over 156.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-03T00:00 | UCI@CSF | Over 160.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-03T00:00 | JAC@AC | Over 142.5 (-106) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Over 146.5 (-110) | `follow_move` 648-601 (-0.8%) | public_65, public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-03T01:00 | COLO@OKST | Under 154.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | ILL@WIS | Under 166.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | UNM@UTEP | Over 147.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | CP@CBU | Under 154.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-03T01:00 | FGCU@UALR | Over 153.5 (-105) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-03T01:30 | AUB@TXAM | Under 163.5 (-114) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-03T03:00 | BYU@ASU | Over 152.5 (-110) | `follow_move` 648-601 (-0.8%) | - | yes |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Over 143.5 (-110) | `follow_move` 648-601 (-0.8%) | public_65, public_75, with_public_85_100, money_level | yes |
| BENCH | 2027-01-03T03:00 | USD@SMC | Under 151.5 (-110) | `follow_move` 648-601 (-0.8%) | - |  |
| BENCH | 2027-01-02T17:00 | KSU@BAY | Baylor Bears ML -1450 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T17:00 | GT@SYR | Syracuse Orange ML -2000 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T17:00 | HALL@XAV | Xavier Musketeers ML -320 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T17:00 | RUTG@PUR | Purdue Boilermakers ML -385 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T17:00 | OSU@IOWA | Iowa Hawkeyes ML -162 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100 | yes |
| BENCH | 2027-01-02T17:00 | UNH@MASSL | UMass Lowell River Hawks ML -310 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, sharp_gap | yes |
| BENCH | 2027-01-02T17:30 | DUQ@VCU | VCU Rams ML -1450 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Ole Miss Rebels ML -500 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-02T18:00 | UL@GAST | Georgia State Panthers ML -265 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T18:00 | CHAT@CIT | Chattanooga Mocs ML -265 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T18:00 | VMI@WCU | Western Carolina Catamounts ML -385 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T18:00 | ULM@CCAR | Coastal Carolina Chanticleers ML -430 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T18:00 | COLG@LAF | Colgate Raiders ML -172 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T18:00 | NJIT@UMBC | UMBC Retrievers ML -182 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-02T19:00 | USC@IND | Indiana Hoosiers ML -295 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-02T19:00 | MIA@PITT | Miami (FL) Hurricanes ML -240 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | ORE@PSU | Oregon Ducks ML -132 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T19:00 | BUFF@KENT | Kent State Golden Flashes ML -295 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | MTU@KENN | Kennesaw State Owls ML -205 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T19:00 | WMU@AKR | Akron Zips ML -430 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | BALL@MASS | Massachusetts Minutemen ML -400 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | ELON@WM | William & Mary Tribe ML -465 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T19:00 | EMU@M-OH | Miami (OH) RedHawks ML -335 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | OHIO@BGSU | Bowling Green Falcons ML -113 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T19:00 | LT@ODU | Old Dominion Monarchs ML -150 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | TROY@JMU | James Madison Dukes ML -520 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | EVAN@UNI | Northern Iowa Panthers ML -210 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | UTSA@TEM | Temple Owls ML -650 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T19:00 | ECU@UAB | UAB Blazers ML -295 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-02T19:00 | BU@LEH | Boston University Terriers ML -188 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | UVM@BING | Vermont Catamounts ML -330 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | EKY@QUC | Queens Royals ML -720 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, consensus_gap | yes |
| BENCH | 2027-01-02T19:00 | NCCU@NORF | Norfolk State Spartans ML -330 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving | yes |
| BENCH | 2027-01-02T19:15 | CAL@DUKE | Duke Blue Devils ML -2300 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T20:00 | USM@GASO | Georgia Southern Eagles ML -142 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T20:00 | SIU@VALP | Valparaiso Beacons ML -230 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | LSU Tigers ML -900 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T20:30 | VT@WAKE | Wake Forest Demon Deacons ML -118 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, follow_move | yes |
| BENCH | 2027-01-02T20:30 | FIU@SHSU | Sam Houston Bearkats ML -137 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T21:00 | UTAH@UCF | UCF Knights ML -600 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T21:00 | MIZZ@ARK | Arkansas Razorbacks ML -300 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, consensus_gap | yes |
| BENCH | 2027-01-02T21:00 | NCAT@COFC | Charleston Cougars ML -820 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T21:00 | UCSB@UCRV | UC Santa Barbara Gauchos ML -320 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T21:00 | CSN@UVU | Utah Valley Wolverines ML -150 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T21:00 | FOR@LAS | Fordham Rams ML -188 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T21:00 | JOES@GW | George Washington Colonials ML -385 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T21:00 | SBON@SLU | Saint Louis Billikens ML -520 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, consensus_gap | yes |
| BENCH | 2027-01-02T21:00 | ME@BRY | Bryant Bulldogs ML -330 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-02T21:00 | UMES@MORG | Morgan State Bears ML -360 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving | yes |
| BENCH | 2027-01-02T21:00 | JKST@ALCN | Jackson State Tigers ML -220 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, follow_move | yes |
| BENCH | 2027-01-02T21:30 | IW@HCU | Houston Christian Huskies ML -320 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T21:30 | LSUNO@NWST | Northwestern State Demons ML -385 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T21:30 | SCST@HOW | Howard Bison ML -880 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T23:00 | STAN@LOU | Louisville Cardinals ML -950 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Houston Cougars ML -1000 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap, consensus_gap | yes |
| BENCH | 2027-01-03T01:00 | COLO@OKST | Oklahoma State Cowboys ML -1050 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-03T01:00 | ILL@WIS | Illinois Fighting Illini ML -1250 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-03T01:00 | UNM@UTEP | New Mexico Lobos ML -650 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move | yes |
| BENCH | 2027-01-03T01:30 | AUB@TXAM | Texas A&M Aggies ML -188 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level | yes |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Seattle Redhawks ML -670 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, money_moving, sharp_gap | yes |
| BENCH | 2027-01-03T03:00 | USD@SMC | Saint Mary's Gaels ML -1000 | `public_75` 101-29 (-0.3%) | public_65, with_public_85_100, money_level, follow_move, money_moving, sharp_gap | yes |
| BENCH | 2027-01-02T17:00 | TTU@CIN | Texas Tech Red Raiders +1.5 (-110) | `money_level` 686-642 (-1.8%) | follow_move, with_public_65_74, public_65 | yes |
| BENCH | 2027-01-02T17:00 | KSU@BAY | Baylor Bears -14.5 (-110) | `money_level` 686-642 (-1.8%) | with_public_65_74, public_65 | yes |
| BENCH | 2027-01-02T17:00 | GT@SYR | Syracuse Orange -16.5 (-104) | `money_level` 686-642 (-1.8%) | follow_move, money_moving, sharp_gap, with_public_65_74, public_65 | yes |
| BENCH | 2027-01-02T18:30 | WVU@KU | West Virginia Mountaineers +8.5 (-108) | `money_level` 686-642 (-1.8%) | money_moving, sharp_gap, with_public_50_59 | yes |
| BENCH | 2027-01-02T17:00 | OSU@IOWA | Ohio State Buckeyes +3.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T17:00 | UNH@MASSL | New Hampshire Wildcats +7.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T18:00 | CLEM@NCST | Clemson Tigers +7.5 (-102) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T18:00 | UL@GAST | Georgia State Panthers -6.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T18:00 | CHAT@CIT | The Citadel Bulldogs +6.5 (-110) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T18:00 | USA@APP | South Alabama Jaguars +5.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T18:00 | VMI@WCU | Western Carolina Catamounts -8.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T18:00 | ULM@CCAR | Louisiana-Monroe Warhawks +8.5 (-105) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T18:00 | COLG@LAF | Lafayette Leopards +3.5 (-102) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T18:00 | NJIT@UMBC | UMBC Retrievers -4.5 (-106) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T19:00 | MIA@PITT | Miami (FL) Hurricanes -5.5 (-115) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T19:00 | WASH@MICH | Washington Huskies +12.5 (-118) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | ORE@PSU | Oregon Ducks -2.5 (-104) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | BUFF@KENT | Buffalo Bulls +6.5 (-102) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | STON@HOF | Stony Brook Seawolves -3.5 (-115) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T19:00 | WMU@AKR | Western Michigan Broncos +8.5 (-102) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | LT@ODU | Louisiana Tech Bulldogs +2.5 (-102) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T19:00 | BUCK@NAVY | Navy Midshipmen -2.5 (-105) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T19:00 | HC@AMER | American Eagles -15.5 (-114) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T19:00 | UVM@BING | Binghamton Bearcats +7.5 (-104) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | PEAY@UWF | Austin Peay Governors -2.5 (-108) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T19:30 | DAY@DAV | Dayton Flyers +4.5 (-102) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T20:00 | USM@GASO | Southern Miss Golden Eagles +2.5 (-106) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T20:00 | TOL@CMU | Toledo Rockets -4.5 (-102) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T20:30 | FIU@SHSU | Florida International Golden Panthers +2.5 (-114) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T20:30 | COOK@FAMU | Florida A&M Rattlers +15.5 (-106) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T21:00 | UTAH@UCF | Utah Utes +10.5 (-105) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T21:00 | MIZZ@ARK | Arkansas Razorbacks -7.5 (-104) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T21:00 | NCAT@COFC | North Carolina A&T Aggies +11.5 (-102) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T21:00 | ARST@MRSH | Arkansas State Red Wolves -1.5 (-105) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T21:00 | CSN@UVU | Cal State Northridge Matadors +2.5 (-102) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T21:00 | SBON@SLU | St. Bonaventure Bonnies +9.5 (-102) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-02T21:00 | ME@BRY | Maine Black Bears +7.5 (-105) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T21:00 | UMES@MORG | Morgan State Bears -8.5 (-106) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T22:00 | SUU@IDHO | Southern Utah Thunderbirds +8.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T22:00 | ARMY@L-MD | Loyola (MD) Greyhounds +2.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T22:00 | SOU@TXSO | Texas Southern Tigers -3.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T22:00 | ARPB@AAMU | Arkansas-Pine Bluff Golden Lions +12.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T22:00 | UNF@TARL | North Florida Ospreys +3.5 (-108) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T22:30 | GRAM@PV | Prairie View A&M Panthers +3.5 (-106) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T23:00 | FLA@TEX | Florida Gators +1.5 (-115) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-02T23:00 | DEL@LIB | Delaware Fightin Blue Hens +10.5 (-115) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-03T00:00 | JAC@AC | Abilene Christian Wildcats -5.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-03T01:00 | VAN@TENN | Vanderbilt Commodores -3.5 (-102) | `follow_move` 525-501 (-1.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Houston Cougars -13.5 (-104) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-03T01:00 | UNM@UTEP | New Mexico Lobos -11.5 (-102) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-03T01:00 | UNCO@MTST | Montana State Bobcats -13.5 (-110) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-03T01:00 | FGCU@UALR | Florida Gulf Coast Eagles +2.5 (-106) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Loyola Marymount Lions +11.5 (-115) | `follow_move` 525-501 (-1.8%) | - |  |
| BENCH | 2027-01-03T03:00 | USD@SMC | Saint Mary's Gaels -12.5 (-120) | `follow_move` 525-501 (-1.8%) | consensus_gap |  |
| BENCH | 2027-01-02T17:00 | OSU@IOWA | Over 141.5 (-110) | `public_65` 62-58 (-2.0%) | with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T17:00 | UNH@MASSL | Over 138.5 (-114) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T17:30 | DUQ@VCU | Over 144.5 (-115) | `public_65` 62-58 (-2.0%) | with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T18:00 | UL@GAST | Over 131.5 (-110) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T19:00 | UTSA@TEM | Over 151.5 (-110) | `public_65` 62-58 (-2.0%) | with_public_75_84, public_75, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T19:00 | CCSU@CHS | Over 127.5 (-104) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T19:00 | UVM@BING | Over 135.5 (-112) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T19:00 | WAG@STNH | Over 127.5 (-112) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T19:00 | NCCU@NORF | Over 142.5 (-106) | `public_65` 62-58 (-2.0%) | with_public_75_84, public_75, money_level | yes |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | Over 149.5 (-114) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T21:00 | UCSB@UCRV | Over 141.5 (-110) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T21:00 | UMES@MORG | Over 135.5 (-112) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-02T21:30 | LSUNO@NWST | Over 136.5 (-114) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, sharp_gap, money_level, money_moving | yes |
| BENCH | 2027-01-03T01:00 | TCU@HOU | Over 143.5 (-112) | `public_65` 62-58 (-2.0%) | public_75, with_public_85_100, money_level | yes |
| BENCH | 2027-01-02T18:00 | ULM@CCAR | Coastal Carolina Chanticleers -8.5 (-115) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T19:00 | ORE@PSU | Penn State Nittany Lions +2.5 (-118) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T19:00 | EMU@M-OH | Miami (OH) RedHawks -7.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T19:00 | EVAN@UNI | Northern Iowa Panthers -4.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T19:00 | UTSA@TEM | Temple Owls -10.5 (-120) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T19:00 | UVM@BING | Vermont Catamounts -7.5 (-118) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T21:00 | UNC@BC | Boston College Eagles +1.5 (-122) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T21:00 | ARST@MRSH | Marshall Thundering Herd +1.5 (-115) | `consensus_gap` 119-109 (-2.9%) | - | yes |
| BENCH | 2027-01-02T22:00 | ETSU@SAM | Samford Bulldogs +1.5 (-124) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T23:00 | L-IL@RICH | Loyola (IL) Ramblers +1.5 (-122) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-03T00:00 | NE@UNCW | Northeastern Huskies +12.5 (-110) | `consensus_gap` 119-109 (-2.9%) | - |  |
| BENCH | 2027-01-02T22:00 | INST@ILST | Indiana State Sycamores ML +660 | `pin_value` 29-74 (-3.1%) | - |  |
| BENCH | 2027-01-03T01:00 | UND@UNLV | North Dakota Fighting Hawks ML +1100 | `pin_value` 29-74 (-3.1%) | consensus_gap | yes |
| BENCH | 2027-01-02T17:00 | UNH@MASSL | Under 138.5 (-106) | `fade_public_85_100` 25-25 (-4.2%) | sharp_gap, fade_public_65, money_moving | yes |
| BENCH | 2027-01-02T18:00 | UL@GAST | Under 131.5 (-110) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | LT@ODU | Under 132.5 (-110) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | WAG@STNH | Under 127.5 (-108) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:30 | DAY@DAV | Under 138.5 (-110) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | UCSB@UCRV | Under 141.5 (-110) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T21:30 | GMU@URI | Under 138.5 (-110) | `fade_public_85_100` 25-25 (-4.2%) | sharp_gap, fade_public_65, money_level, money_moving | yes |
| BENCH | 2027-01-02T21:30 | LSUNO@NWST | Under 136.5 (-106) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T21:30 | DSU@COPP | Under 133.5 (-108) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T23:00 | ALA@MSST | Under 167.5 (-110) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Under 143.5 (-110) | `fade_public_85_100` 25-25 (-4.2%) | fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | OSU@IOWA | Ohio State Buckeyes ML +136 | `justin_quiet_money` 11-25 (-5.8%) | money_level, money_delta, follow_move, pin_rlm, rlm_ratio, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | CHAT@CIT | The Citadel Bulldogs ML +215 | `justin_quiet_money` 11-25 (-5.8%) | follow_move, pin_rlm, rlm_ratio, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:30 | DAY@DAV | Dayton Flyers ML +164 | `justin_quiet_money` 11-25 (-5.8%) | money_delta, follow_move, justin_fade+line, rlm_ratio, rlm_quiet, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | UMES@MORG | Maryland-Eastern Shore Hawks ML +280 | `justin_quiet_money` 11-25 (-5.8%) | follow_move, rlm_ratio, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:30 | SCST@HOW | South Carolina State Bulldogs ML +590 | `justin_quiet_money` 11-25 (-5.8%) | follow_move, justin_fade+line, rlm_ratio, rlm_quiet, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | STON@HOF | Hofstra Pride ML +142 | `money_level` 935-397 (-5.3%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T20:30 | VT@WAKE | Virginia Tech Hokies ML -102 | `money_level` 935-397 (-5.3%) | pin_rlm, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | JKST@ALCN | Alcorn State Braves ML +184 | `money_level` 935-397 (-5.3%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | TOWS@CAMP | Under 139.5 (-105) | `fade_public_75_84` 20-21 (-5.9%) | fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | COLG@LAF | Under 141.5 (-110) | `fade_public_75_84` 20-21 (-5.9%) | sharp_gap, fade_public_65, money_moving | yes |
| BENCH | 2027-01-02T19:00 | UTSA@TEM | Under 151.5 (-110) | `fade_public_75_84` 20-21 (-5.9%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | NCCU@NORF | Under 142.5 (-114) | `fade_public_75_84` 20-21 (-5.9%) | sharp_gap, fade_public_65, money_moving | yes |
| BENCH | 2027-01-02T21:00 | TNTC@FUR | Over 172.5 (-110) | `fade_public_75_84` 20-21 (-5.9%) | fade_public_65 | yes |
| BENCH | 2027-01-02T17:30 | DUQ@VCU | Duquesne Dukes ML +860 | `money_delta` 144-316 (-6.2%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Georgia Bulldogs ML +385 | `money_delta` 144-316 (-6.2%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | ECU@UAB | East Carolina Pirates ML +240 | `money_delta` 144-316 (-6.2%) | money_moving, sharp_gap, consensus_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | MIZZ@ARK | Missouri Tigers ML +245 | `money_delta` 144-316 (-6.2%) | pin_rlm, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | UGA@MISS | Georgia Bulldogs +9.5 (-102) | `with_public_50_59` 32-35 (-8.9%) | - | yes |
| BENCH | 2027-01-02T19:00 | USC@IND | USC Trojans +6.5 (-102) | `with_public_50_59` 32-35 (-8.9%) | - | yes |
| BENCH | 2027-01-02T17:00 | UNH@MASSL | New Hampshire Wildcats ML +255 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | CLEM@NCST | Clemson Tigers ML +280 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | USA@APP | South Alabama Jaguars ML +184 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | COLG@LAF | Lafayette Leopards ML +142 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | LMC@LIU | LIU Sharks ML -122 | `follow_move` 618-619 (-7.8%) | consensus_gap |  |
| BENCH | 2027-01-02T19:00 | WASH@MICH | Washington Huskies ML +570 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | MTU@KENN | Middle Tennessee Blue Raiders ML +168 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | EMU@M-OH | Eastern Michigan Eagles ML +265 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | OHIO@BGSU | Ohio Bobcats ML -108 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | LT@ODU | Louisiana Tech Bulldogs ML +125 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | CCSU@CHS | Central Connecticut State Blue Devils ML -110 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-02T19:00 | BUCK@NAVY | Navy Midshipmen ML -130 | `follow_move` 618-619 (-7.8%) | consensus_gap |  |
| BENCH | 2027-01-02T19:00 | BU@LEH | Lehigh Mountain Hawks ML +155 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, money_moving, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | HC@AMER | Holy Cross Crusaders ML +1000 | `follow_move` 618-619 (-7.8%) | consensus_gap |  |
| BENCH | 2027-01-02T19:00 | UVM@BING | Binghamton Bearcats ML +265 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | WAG@STNH | Wagner Seahawks ML +102 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T19:00 | EKY@QUC | Eastern Kentucky Colonels ML +530 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | PEAY@UWF | Austin Peay Governors ML -134 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T20:00 | USM@GASO | Southern Miss Golden Eagles ML +120 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T20:30 | SCAR@LSU | South Carolina Gamecocks ML +610 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T20:30 | FIU@SHSU | Florida International Golden Panthers ML +114 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T20:30 | COOK@FAMU | Florida A&M Rattlers ML +920 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-02T21:00 | UTAH@UCF | Utah Utes ML +450 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | NCAT@COFC | North Carolina A&T Aggies ML +570 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | ARST@MRSH | Arkansas State Red Wolves ML -115 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T21:00 | CSN@UVU | Cal State Northridge Matadors ML +125 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | JOES@GW | Saint Joseph's (PA) Hawks ML +310 | `follow_move` 618-619 (-7.8%) | justin_fade+line, money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | ME@BRY | Maine Black Bears ML +265 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | MVSU@ALST | Alabama State Hornets ML -160 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-02T21:30 | TNST@EIU | Eastern Illinois Panthers ML +570 | `follow_move` 618-619 (-7.8%) | consensus_gap |  |
| BENCH | 2027-01-02T21:30 | UTM@LINW | Lindenwood Lions ML +215 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T21:30 | IW@HCU | Incarnate Word Cardinals ML +255 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:30 | LSUNO@NWST | New Orleans Privateers ML +310 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:30 | DSU@COPP | Delaware State Hornets ML -100 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | HAW@SJSU | Hawaii Warriors ML +112 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | SUU@IDHO | Southern Utah Thunderbirds ML +310 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | ETSU@SAM | Samford Bulldogs ML -110 | `follow_move` 618-619 (-7.8%) | consensus_gap |  |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Western Kentucky Hilltoppers ML -295 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | ARMY@L-MD | Loyola (MD) Greyhounds ML +114 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | SOU@TXSO | Southern University Jaguars ML +136 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | ARPB@AAMU | Arkansas-Pine Bluff Golden Lions ML +590 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-02T22:00 | UNA@LIP | North Alabama Lions ML +180 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:00 | UNF@TARL | North Florida Ospreys ML +140 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:30 | GRAM@PV | Prairie View A&M Panthers ML +138 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T22:30 | SELA@SFA | Southeastern Louisiana Lions ML +530 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-02T22:30 | AMCC@UTRGV | Texas A&M-CC Islanders ML +120 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T23:00 | SMU@UVA | Southern Methodist Mustangs ML +720 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-02T23:00 | DEL@LIB | Delaware Fightin Blue Hens ML +430 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-02T23:00 | NAU@IDST | Idaho State Bengals ML +104 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-02T23:00 | NICH@ETAM | Nicholls State Colonels ML +180 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T00:00 | DEN@SF | Denver Pioneers ML +360 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T00:00 | NE@UNCW | UNC Wilmington Seahawks ML -900 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T00:00 | UCI@CSF | Cal State Fullerton Titans ML +114 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T00:00 | JAC@AC | Jacksonville Dolphins ML +184 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-03T01:00 | GC@UCD | Grand Canyon Antelopes ML -1000 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | UND@UNLV | UNLV Rebels ML -2300 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | PEPP@PORT | Portland Pilots ML +164 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | UNCO@MTST | Montana State Bobcats ML -1100 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T01:00 | LAM@MCN | Lamar Cardinals ML +360 | `follow_move` 618-619 (-7.8%) | - |  |
| BENCH | 2027-01-03T01:00 | FGCU@UALR | Florida Gulf Coast Eagles ML +120 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T01:15 | NEV@WYO | Wyoming Cowboys ML -108 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T02:00 | UCSD@LBSU | UC San Diego Tritons ML -132 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T03:00 | BYU@ASU | Arizona State Sun Devils ML -108 | `follow_move` 618-619 (-7.8%) | - | yes |
| BENCH | 2027-01-03T03:00 | LMU@SEA | Loyola Marymount Lions ML +490 | `follow_move` 618-619 (-7.8%) | justin_fade+line, rlm_quiet, consensus_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-03T01:00 | UNM@UTEP | UTEP Miners ML +480 | `pin_rlm` 81-215 (-9.9%) | money_moving, sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | NJIT@UMBC | N.J.I.T. Highlanders ML +152 | `money_moving` 548-685 (-11.2%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T18:30 | WVU@KU | West Virginia Mountaineers ML +310 | `money_moving` 548-685 (-11.2%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | USC@IND | USC Trojans ML +235 | `money_moving` 548-685 (-11.2%) | sharp_gap, consensus_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | UTSA@TEM | UTSA Roadrunners ML +470 | `money_moving` 548-685 (-11.2%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:30 | GMU@URI | Rhode Island Rams ML +155 | `money_moving` 548-685 (-11.2%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T23:00 | UCLA@MD | Maryland Terrapins ML +180 | `money_moving` 548-685 (-11.2%) | sharp_gap, fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | WAG@STNH | Stonehill Skyhawks ML -122 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T19:00 | PEAY@UWF | West Florida Argonauts ML +114 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T19:15 | CAL@DUKE | California Bears ML +1100 | `consensus_gap` 359-294 (-12.3%) | fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | ARST@MRSH | Marshall Thundering Herd ML -104 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T21:30 | USI@SEMO | Southeast Missouri State Redhawks ML -385 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T21:30 | SIUE@WIU | SIU-Edwardsville Cougars ML -215 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T21:30 | UTM@LINW | Tennessee-Martin Skyhawks ML -265 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T21:30 | DSU@COPP | Coppin State Eagles ML -120 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:00 | HAW@SJSU | San Jose State Spartans ML -134 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:00 | UTU@EWU | Utah Tech Trailblazers ML +160 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T22:00 | SUU@IDHO | Idaho Vandals ML -385 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:00 | WKU@JVST | Jacksonville State Gamecocks ML +235 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:00 | ARMY@L-MD | Army Black Knights ML -137 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:00 | SOU@TXSO | Texas Southern Tigers ML -162 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:00 | UNA@LIP | Lipscomb Bisons ML -215 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:00 | UNF@TARL | Tarleton State Texans ML -166 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:30 | GRAM@PV | Grambling State Tigers ML -166 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T22:30 | AMCC@UTRGV | Texas Rio Grande Valley Vaqueros ML -142 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T23:00 | L-IL@RICH | Loyola (IL) Ramblers ML -108 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-02T23:00 | NAU@IDST | Northern Arizona Lumberjacks ML -122 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-02T23:00 | NICH@ETAM | East Texas A&M Lions ML -215 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T00:00 | DEN@SF | San Francisco Dons ML -465 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T00:00 | NE@UNCW | Northeastern Huskies ML +610 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T00:00 | UCI@CSF | UC Irvine Anteaters ML -137 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T01:00 | GC@UCD | UC Davis Aggies ML +660 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T01:00 | UNCO@MTST | Northern Colorado Bears ML +720 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T01:00 | CP@CBU | Cal Poly Mustangs ML -122 | `consensus_gap` 359-294 (-12.3%) | - |  |
| BENCH | 2027-01-03T01:00 | FGCU@UALR | Little Rock Trojans ML -142 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T02:00 | UCSD@LBSU | Long Beach State 49ers ML +110 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T03:00 | BYU@ASU | BYU Cougars ML -111 | `consensus_gap` 359-294 (-12.3%) | - | yes |
| BENCH | 2027-01-03T03:00 | USD@SMC | San Diego Toreros ML +660 | `consensus_gap` 359-294 (-12.3%) | fade_public_85_100, fade_public_65 | yes |
| BENCH | 2027-01-02T17:00 | GT@SYR | Georgia Tech Yellow Jackets ML +1060 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | UL@GAST | Louisiana Ragin' Cajuns ML +215 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | VMI@WCU | VMI Keydets ML +310 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T18:00 | ULM@CCAR | Louisiana-Monroe Warhawks ML +330 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | MIA@PITT | Pittsburgh Panthers ML +195 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | ORE@PSU | Penn State Nittany Lions ML +110 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | WMU@AKR | Western Michigan Broncos ML +330 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | ELON@WM | Elon Phoenix ML +360 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T19:00 | NCCU@NORF | North Carolina Central Eagles ML +265 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T20:00 | TOL@CMU | Central Michigan Chippewas ML +146 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T21:00 | UCSB@UCRV | UC Riverside Highlanders ML +255 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-02T23:00 | STAN@LOU | Stanford Cardinal ML +640 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |
| BENCH | 2027-01-03T01:00 | TCU@HOU | TCU Horned Frogs ML +660 | `fade_public_85_100` 25-91 (-29.3%) | fade_public_65 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
