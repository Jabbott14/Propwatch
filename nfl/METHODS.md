# NFL methods, ranked

Generated 2026-12-27 18:34 UTC by `methods.py` from 122 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

96 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (10)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | total | `pin_move` | Pinnacle moved this way | 46-20 (+32.6%) | -1.2u COOLING | 14-13 (-1.1%) | 0-0 | 0-0 | 2026-11-21 |
| 2 | total | `follow_move` | FanDuel moved this way | 39-19 (+28.1%) | +0.7u | 10-9 (+0.8%) | 0-0 | 0-0 | 2026-11-21 |
| 3 | total | `sharp_gap` | money % above ticket % | 44-29 (+15.1%) | +6.6u | 21-22 (-6.9%) | 0-0 | 0-0 | 2026-11-21 |
| 4 | total | `rlm` | line moved against the public | 20-11 (+22.5%) | +2.6u | 4-5 (-16.0%) | 0-0 | 0-0 | 2026-11-21 |
| 5 | moneyline | `consensus_gap` | FanDuel better than the other books | 26-46-1 (+8.5%) | +2.2u | 13-30 (-32.1%) | 0-0 | 0-0 | 2026-11-21 |
| 6 | total | `pin_value` | FanDuel's number better than Pinnacle's | 20-14 (+10.4%) | +2.5u | 12-11 (-2.2%) | 0-0 | 0-0 | 2026-11-21 |
| 7 | total | `money_level` | majority of the money | 44-35 (+6.2%) | -2.9u COOLING | 23-19 (+5.1%) | 0-0 | 0-0 | 2026-11-21 |
| 8 | total | `money_moving` | money shifting this way | 42-34 (+5.0%) | +2.6u | 15-18 (-13.1%) | 0-0 | 0-0 | 2026-11-21 |
| 9 | spread | `sharp_gap` | money % above ticket % | 37-32-1 (+3.0%) | +0.8u | 17-25 (-23.6%) | 0-0 | 0-0 | 2026-11-21 |
| 10 | moneyline | `money_level` | majority of the money | 53-25-1 (+0.6%) | -2.1u COOLING | 35-7 (+22.3%) | 0-0 | 0-0 | 2026-11-21 |

## TRIAL (70)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 11 | spread | `fade_public_65` | 65%+ of tickets on the other side | 13-6 (+32.0%) | +6.1u | 14-30 (-38.6%) | 0-0 | 0-0 | 2026-12-13 |
| 12 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 18-10 (+22.3%) | +0.8u | 3-4 (-19.3%) | 0-0 | 0-0 | 2026-11-21 |
| 13 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 8-3 (+36.9%) | +4.1u | 3-1 (+42.2%) | 0-0 | 0-0 | 2026-11-21 |
| 14 | moneyline | `money_delta` | big money swing this way | 8-14 (+18.6%) | +2.6u | 4-5 (+6.7%) | 0-0 | 0-0 | 2026-11-21 |
| 15 | moneyline | `old_strong` | 3 of the 5 original signals | 9-13 (+18.4%) | +6.0u | 4-25 (-66.8%) | 0-0 | 0-0 | 2026-12-03 |
| 16 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 8-4 (+25.5%) | +3.1u | 3-1 (+42.2%) | 0-0 | 0-0 | 2026-11-21 |
| 17 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 7-19 (+10.3%) | +0.4u | 2-7 (-62.2%) | 0-0 | 0-0 | 2026-11-21 |
| 18 | total | `old_strong` | 3 of the 5 original signals | 10-8 (+4.6%) | +0.8u | 14-8 (+21.4%) | 0-0 | 0-0 | 2026-12-03 |
| 19 | spread | `old_strong` | 3 of the 5 original signals | 8-8 (-2.4%) | -0.4u | 4-21-1 (-68.7%) | 0-0 | 0-0 | 2026-12-03 |
| 20 | total | `auto_pin_move+money_level+pin_hold` | Pinnacle moved this way; majority of the money; Pinnacle's move is holding | 0-0 | +0.0u | 25-9 (+40.4%) | 0-0 | 0-0 | 2026-12-27 |
| 21 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-0 | +0.0u | 46-23 (+26.9%) | 0-0 | 0-0 | 2026-12-27 |
| 22 | total | `auto_follow_move+money_level` | FanDuel moved this way; majority of the money | 0-0 | +0.0u | 26-11 (+34.5%) | 0-0 | 0-0 | 2026-12-27 |
| 23 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 39-19 (+27.4%) | 0-0 | 0-0 | 2026-12-27 |
| 24 | spread | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 19-7 (+39.3%) | 0-0 | 0-0 | 2026-12-27 |
| 25 | total | `auto_pin_move+money_level+full_limit` | Pinnacle moved this way; majority of the money; Pinnacle at full limit | 0-0 | +0.0u | 31-15 (+28.6%) | 0-0 | 0-0 | 2026-12-27 |
| 26 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 14-6 (+33.5%) | 0-0 | 0-0 | 2026-12-27 |
| 27 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 13-7 (+23.6%) | 0-0 | 0-0 | 2026-12-27 |
| 28 | spread | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 5-1 (+58.7%) | 0-0 | 0-0 | 2026-12-27 |
| 29 | total | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 12-7 (+21.5%) | 0-0 | 0-0 | 2026-12-27 |
| 30 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 17-11 (+15.8%) | 0-0 | 0-0 | 2026-12-27 |
| 31 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 8-4 (+27.6%) | 0-0 | 0-0 | 2026-12-27 |
| 32 | spread | `public_65` | 65%+ of tickets on this side | 0-0 | +0.0u | 36-27 (+9.0%) | 0-0 | 0-0 | 2026-12-27 |
| 33 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 12-7-1 (+18.7%) | 0-0 | 0-0 | 2026-12-27 |
| 34 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 4-1 (+53.0%) | 0-0 | 0-0 | 2026-12-27 |
| 35 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 2-1 (+81.3%) | 0-0 | 0-0 | 2026-12-27 |
| 36 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 19-14 (+9.7%) | 0-0 | 0-0 | 2026-12-27 |
| 37 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 20-16 (+5.4%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | total | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 23-19 (+4.3%) | 0-0 | 0-0 | 2026-12-27 |
| 39 | moneyline | `public_65` | 65%+ of tickets on this side | 0-0 | +0.0u | 82-30-1 (+2.0%) | 0-0 | 0-0 | 2026-12-27 |
| 40 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 20-17 (+4.4%) | 0-0 | 0-0 | 2026-12-27 |
| 41 | moneyline | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 76-26-1 (+1.7%) | 0-0 | 0-0 | 2026-12-27 |
| 42 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 61-18 (+1.9%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | total | `public_65` | 65%+ of tickets on this side | 0-0 | +0.0u | 48-43 (+0.7%) | 0-0 | 0-0 | 2026-12-27 |
| 44 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 6-4 (+5.6%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 15-8-1 (+0.9%) | 0-0 | 0-0 | 2026-12-27 |
| 46 | total | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 25-24 (-2.4%) | 0-0 | 0-0 | 2026-12-27 |
| 47 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 19-18 (-2.2%) | 0-0 | 0-0 | 2026-12-27 |
| 48 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 2-2 (-2.8%) | 0-0 | 0-0 | 2026-12-27 |
| 50 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 2-2 (-13.3%) | 0-0 | 0-0 | 2026-12-27 |
| 51 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 4-6 (-9.8%) | 0-0 | 0-0 | 2026-12-27 |
| 52 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 18-19 (-7.3%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 24-25 (-7.1%) | 0-0 | 0-0 | 2026-12-27 |
| 54 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 8-15-1 (-14.2%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 1-2 (-51.9%) | 0-0 | 0-0 | 2026-12-27 |
| 56 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 17-20 (-12.4%) | 0-0 | 0-0 | 2026-12-27 |
| 57 | spread | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 16-20 (-15.9%) | 0-0 | 0-0 | 2026-12-27 |
| 58 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 10-24 (-19.2%) | 0-0 | 0-0 | 2026-12-27 |
| 59 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 1-4 (-62.6%) | 0-0 | 0-0 | 2026-12-27 |
| 60 | total | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 4-8 (-35.5%) | 0-0 | 0-0 | 2026-12-27 |
| 61 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 7-12-1 (-28.5%) | 0-0 | 0-0 | 2026-12-27 |
| 62 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 7-12 (-29.7%) | 0-0 | 0-0 | 2026-12-27 |
| 63 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-0 | +0.0u | 27-29 (-20.0%) | 0-0 | 0-0 | 2026-12-27 |
| 64 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 22-31 (-20.7%) | 0-0 | 0-0 | 2026-12-27 |
| 65 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 1-5 (-68.5%) | 0-0 | 0-0 | 2026-12-27 |
| 66 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 18-61 (-21.0%) | 0-0 | 0-0 | 2026-12-27 |
| 67 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-0 | +0.0u | 26-39 (-23.4%) | 0-0 | 0-0 | 2026-12-27 |
| 68 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 9-17 (-32.6%) | 0-0 | 0-0 | 2026-12-27 |
| 69 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 12-22-1 (-31.1%) | 0-0 | 0-0 | 2026-12-27 |
| 70 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 12-35 (-28.4%) | 0-0 | 0-0 | 2026-12-27 |
| 71 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 6-14 (-42.1%) | 0-0 | 0-0 | 2026-12-27 |
| 72 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 5-14 (-48.7%) | 0-0 | 0-0 | 2026-12-27 |
| 73 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 10-22 (-42.0%) | 0-0 | 0-0 | 2026-12-27 |
| 74 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 3-18 (-67.7%) | 0-0 | 0-0 | 2026-12-27 |
| 75 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 6-17 (-7.5%) | +1.3u | 2-7 (-52.9%) | 0-0 | 0-0 | 2026-11-21 |
| 76 | spread | `consensus_gap` | FanDuel better than the other books | 8-10-1 (-16.5%) | -3.0u | 5-3 (+14.1%) | 0-0 | 0-0 | 2026-11-21 |
| 77 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 4-7 (-29.0%) | -3.2u | 0-2 (-100.0%) | 0-0 | 0-0 | 2026-11-21 |
| 78 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 11-17-1 (-23.0%) | -4.4u | 1-9 (-81.3%) | 0-0 | 0-0 | 2026-11-21 |
| 79 | spread | `rlm` | line moved against the public | 11-17-1 (-23.0%) | -4.4u | 1-11 (-84.4%) | 0-0 | 0-0 | 2026-11-21 |
| 80 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 3-7 (-41.9%) | -4.2u | 0-6 (-100.0%) | 0-0 | 0-0 | 2026-11-21 |
| 81 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 4-13 (-36.1%) | -6.1u | 3-7 (-28.6%) | 0-0 | 0-0 | 2026-11-21 |

## BENCH (15)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 82 | moneyline | `money_moving` | money shifting this way | 33-39-1 (-2.4%) | +9.4u | 14-19 (-24.9%) | 0-0 | 0-0 | 2026-11-21 |
| 83 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 9-21-1 (-3.3%) | +0.9u | 21-61 (-24.2%) | 0-0 | 0-0 | 2026-12-13 |
| 84 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 10-20 (-4.1%) | +6.0u | 2-15 (-71.2%) | 0-0 | 0-0 | 2026-11-21 |
| 85 | spread | `money_delta` | big money swing this way | 15-15 (-4.5%) | +1.0u | 3-14 (-66.5%) | 0-0 | 0-0 | 2026-11-21 |
| 86 | total | `fade_public_65` | 65%+ of tickets on the other side | 15-15 (-5.3%) | +0.8u | 28-33 (-12.6%) | 0-0 | 0-0 | 2026-12-13 |
| 87 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 18-18 (-5.8%) | -3.1u | 16-3 (+57.6%) | 0-0 | 0-0 | 2026-11-21 |
| 88 | moneyline | `rlm` | line moved against the public | 10-22 (-10.1%) | +6.0u | 4-16 (-51.0%) | 0-0 | 0-0 | 2026-11-21 |
| 89 | total | `money_delta` | big money swing this way | 14-16 (-11.4%) | -1.1u | 4-7 (-30.2%) | 0-0 | 0-0 | 2026-11-21 |
| 90 | moneyline | `sharp_gap` | money % above ticket % | 28-45-1 (-11.3%) | +8.1u | 21-19 (-7.0%) | 0-0 | 0-0 | 2026-11-21 |
| 91 | moneyline | `follow_move` | FanDuel moved this way | 37-38-1 (-11.6%) | -2.5u | 17-18 (-20.4%) | 0-0 | 0-0 | 2026-11-21 |
| 92 | spread | `follow_move` | FanDuel moved this way | 28-35-1 (-14.2%) | -4.7u | 16-21 (-17.1%) | 0-0 | 0-0 | 2026-11-21 |
| 93 | spread | `money_level` | majority of the money | 34-43-1 (-16.4%) | -8.7u | 25-17 (+13.4%) | 0-0 | 0-0 | 2026-11-21 |
| 94 | moneyline | `pin_move` | Pinnacle moved this way | 26-36 (-20.8%) | -5.7u | 15-11 (-8.0%) | 0-0 | 0-0 | 2026-11-21 |
| 95 | spread | `pin_move` | Pinnacle moved this way | 25-37 (-22.4%) | -4.8u | 8-10 (-15.3%) | 0-0 | 0-0 | 2026-11-21 |
| 96 | spread | `money_moving` | money shifting this way | 29-44-1 (-23.8%) | -4.9u | 10-21 (-39.0%) | 0-0 | 0-0 | 2026-11-21 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 0-0 | 4-8 (-35.5%) | 0-1 (-100.0%) | 8-4 (+27.6%) |
| total | 60-64% | 0-0 | 12-7 (+21.5%) | 8-2 (+53.8%) | 7-12 (-29.7%) |
| total | 65-74% | 0-0 | 25-24 (-2.4%) | 17-17 (-4.5%) | 24-25 (-7.1%) |
| total | 75-84% | 0-0 | 19-18 (-2.2%) | 16-15 (-1.8%) | 18-19 (-7.3%) |
| total | 85-100% | 0-0 | 4-1 (+53.0%) | 2-1 (+24.6%) | 1-4 (-62.6%) |
| spread | 50-59% | 0-0 | 16-20 (-15.9%) | 10-12 (-13.3%) | 20-16 (+5.4%) |
| spread | 60-64% | 0-0 | 12-7-1 (+18.7%) | 8-6-1 (+7.4%) | 7-12-1 (-28.5%) |
| spread | 65-74% | 0-0 | 17-20 (-12.4%) | 5-17 (-56.6%) | 20-17 (+4.4%) |
| spread | 75-84% | 0-0 | 14-6 (+33.5%) | 9-5 (+21.9%) | 6-14 (-42.1%) |
| spread | 85-100% | 0-0 | 5-1 (+58.7%) | 3-1 (+42.6%) | 1-5 (-68.5%) |
| moneyline | 50-59% | 0-0 | 2-2 (-13.3%) | 1-2 (-44.1%) | 2-2 (-2.8%) |
| moneyline | 60-64% | 0-0 | 1-2 (-51.9%) | 0-2 (-100.0%) | 2-1 (+81.3%) |
| moneyline | 65-74% | 0-0 | 6-4 (+5.6%) | 4-2 (+14.9%) | 4-6 (-9.8%) |
| moneyline | 75-84% | 0-0 | 15-8-1 (+0.9%) | 11-4-1 (+12.9%) | 8-15-1 (-14.2%) |
| moneyline | 85-100% | 0-0 | 61-18 (+1.9%) | 35-16 (-11.2%) | 18-61 (-21.0%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-28T01:20 | Jacksonville Jaguars @ Dallas Cowboys | Over 56.5 (-112) | `pin_move` 46-20 (+32.6%) | follow_move, sharp_gap, money_level, auto_pin_move+money_level+pin_hold, pin_holding, auto_follow_move+money_level, pin_holding+good_number, auto_pin_move+money_level+full_limit, public_65, with_public_65_74 | yes |
| COOLING | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Over 50.5 (-105) | `pin_move` 46-20 (+32.6%) | follow_move, sharp_gap, money_level, money_moving, auto_pin_move+money_level+pin_hold, pin_holding, auto_follow_move+money_level, public_65, with_public_65_74 | yes |
| LEAD | 2026-12-27T21:25 | San Francisco 49ers @ Kansas City Chiefs | Under 47.5 (-116) | `follow_move` 39-19 (+28.1%) | rlm, pin_value, rlm_quiet, old_strong, justin_fade+line, fade_public_65_74, fade_public_65 | yes |
| LEAD | 2026-12-27T21:05 | Tennessee Titans @ Las Vegas Raiders | Over 51.5 (-115) | `sharp_gap` 44-29 (+15.1%) | money_level, with_public_60_64 | yes |
| LEAD | 2026-12-27T21:25 | San Francisco 49ers @ Kansas City Chiefs | Over 47.5 (-104) | `sharp_gap` 44-29 (+15.1%) | money_level, money_moving, public_65, with_public_65_74 | yes |
| LEAD | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Under 50.5 (-115) | `pin_value` 20-14 (+10.4%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2026-12-27T21:05 | Tennessee Titans @ Las Vegas Raiders | Under 51.5 (-105) | `money_moving` 42-34 (+5.0%) | fade_public_60_64 | yes |
| LEAD | 2026-12-28T01:20 | Jacksonville Jaguars @ Dallas Cowboys | Under 56.5 (-108) | `money_moving` 42-34 (+5.0%) | fade_public_65_74, fade_public_65 | yes |
| LEAD | 2026-12-27T21:05 | Tennessee Titans @ Las Vegas Raiders | Tennessee Titans +3 (-112) | `sharp_gap` 37-32-1 (+3.0%) | pin_value, money_level, money_moving | yes |
| LEAD | 2026-12-27T21:25 | San Francisco 49ers @ Kansas City Chiefs | Kansas City Chiefs +2.5 (+100) | `sharp_gap` 37-32-1 (+3.0%) | fade_public_50_59, pin_holding+good_number, pin_holding, money_delta, follow_move, money_level, pin_move, money_moving | yes |
| LEAD | 2026-12-28T01:20 | Jacksonville Jaguars @ Dallas Cowboys | Dallas Cowboys +3.5 (-120) | `sharp_gap` 37-32-1 (+3.0%) | fade_public_50_59, money_level | yes |
| LEAD | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Detroit Lions -5.5 (-120) | `sharp_gap` 37-32-1 (+3.0%) | with_public_60_64, pin_value, money_level, money_moving | yes |
| COOLING | 2026-12-27T21:05 | Tennessee Titans @ Las Vegas Raiders | Las Vegas Raiders ML -154 | `money_level` 53-25-1 (+0.6%) | public_65, public_75, with_public_75_84, pin_holding, pin_holding+good_number, money_moving, sharp_gap, pin_move | yes |
| COOLING | 2026-12-27T21:25 | San Francisco 49ers @ Kansas City Chiefs | San Francisco 49ers ML -162 | `money_level` 53-25-1 (+0.6%) | public_65, public_75, with_public_75_84 | yes |
| COOLING | 2026-12-28T01:20 | Jacksonville Jaguars @ Dallas Cowboys | Jacksonville Jaguars ML -184 | `money_level` 53-25-1 (+0.6%) | public_65, public_75, with_public_85_100, money_moving | yes |
| COOLING | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Detroit Lions ML -295 | `money_level` 53-25-1 (+0.6%) | public_65, public_75, with_public_85_100, money_moving | yes |
| TRIAL | 2026-12-27T21:25 | San Francisco 49ers @ Kansas City Chiefs | Kansas City Chiefs ML +136 | `money_delta` 8-14 (+18.6%) | old_strong, pin_value, fade_public_75_84, justin_fade+line+pin, pin_holding, justin_fade+line, pin_holding+good_number, justin_fade+line+pin+limit, pin_rlm, rlm_ratio, money_moving, fade_public_65, rlm_quiet, rlm, sharp_gap, follow_move, pin_move | yes |
| TRIAL | 2026-12-27T21:05 | Tennessee Titans @ Las Vegas Raiders | Tennessee Titans ML +130 | `old_strong` 9-13 (+18.4%) | fade_public_75_84, justin_fade+line, fade_public_65, rlm_quiet, rlm, follow_move | yes |
| TRIAL | 2026-12-28T01:20 | Jacksonville Jaguars @ Dallas Cowboys | Dallas Cowboys ML +154 | `old_strong` 9-13 (+18.4%) | justin_fade+line+pin, pin_holding, fade_public_85_100, justin_fade+line, justin_fade+line+pin+limit, pin_rlm, rlm_ratio, fade_public_65, rlm_quiet, rlm, sharp_gap, follow_move, pin_move | yes |
| TRIAL | 2026-12-29T01:15 | New York Giants @ Detroit Lions | New York Giants ML +240 | `old_strong` 9-13 (+18.4%) | pin_value, fade_public_85_100, justin_fade+line, rlm_ratio, fade_public_65, rlm_quiet, rlm, sharp_gap, follow_move | yes |
| TRIAL | 2026-12-29T01:15 | New York Giants @ Detroit Lions | New York Giants +5.5 (+100) | `old_strong` 8-8 (-2.4%) | fade_public_60_64, justin_fade+line+pin, justin_fade+line, rlm_quiet, rlm, money_delta, follow_move, pin_move | yes |
| TRIAL | 2026-12-27T21:25 | San Francisco 49ers @ Kansas City Chiefs | San Francisco 49ers -2.5 (-120) | `with_public_50_59` 0-0 | - | yes |
| TRIAL | 2026-12-28T01:20 | Jacksonville Jaguars @ Dallas Cowboys | Jacksonville Jaguars -3.5 (+100) | `with_public_50_59` 0-0 | money_moving | yes |
| BENCH | 2026-12-27T21:05 | Tennessee Titans @ Las Vegas Raiders | Las Vegas Raiders -3 (-108) | `follow_move` 28-35-1 (-14.2%) | - | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).

## Props (forward, from their own grader)

| signal | when | record | ROI |
|---|---|---|---|
| fd_move | early | 67-43 | +16.5% |
| pin_value | early | 3-1 | +41.2% |
| fd_juice | close | 368-286 | +0.2% |
| fd_juice | early | 32-26 | -0.4% |
| fd_move | close | 659-626 | -2.3% |
| td_steam | close | 27-70 | -4.8% |
| pin_lead | close | 75-75 | -6.3% |
| td_steam | early | 0-1 | -100.0% |
| pin_price | early | 1-3 | -50.5% |
| pin_value | close | 281-311 | -11.6% |
| pin_price | close | 78-215 | -23.2% |

## Halves, quarters, team totals (forward, from their own grader)

| signal | when | record | ROI |
|---|---|---|---|
| follow_move | early | 26-15 | +15.1% |
| follow_move | close | 311-257 | +4.8% |
| pin_price | early | 15-23 | -6.6% |
| fd_juice | close | 104-100 | -6.4% |
| pin_value | early | 59-58 | -6.9% |
| fd_juice | early | 8-10 | -16.2% |
| pin_price | close | 19-33 | -16.7% |
| pin_value | close | 81-95 | -14.3% |
