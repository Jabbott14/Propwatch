# NFL methods, ranked

Generated 2026-12-30 20:47 UTC by `methods.py` from 132 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

102 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (11)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | total | `pin_move` | Pinnacle moved this way | 48-23 (+28.6%) | -3.0u COOLING | 14-13 (-1.1%) | 2-3 (-22.4%) | 2-3 (-22.4%) | 2026-11-21 |
| 2 | total | `follow_move` | FanDuel moved this way | 42-22 (+25.0%) | -1.2u COOLING | 10-9 (+0.8%) | 3-3 (-4.3%) | 3-3 (-4.3%) | 2026-11-21 |
| 3 | total | `rlm` | line moved against the public | 22-11 (+26.7%) | +2.6u | 4-5 (-16.0%) | 2-0 (+89.4%) | 2-0 (+89.4%) | 2026-11-21 |
| 4 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 20-10 (+26.9%) | +2.7u | 3-4 (-19.3%) | 2-0 (+89.4%) | 2-0 (+89.4%) | 2026-11-21 |
| 5 | total | `sharp_gap` | money % above ticket % | 48-34 (+11.8%) | +0.9u | 21-22 (-6.9%) | 3-6 (-35.2%) | 3-5 (-27.1%) | 2026-11-21 |
| 6 | moneyline | `consensus_gap` | FanDuel better than the other books | 26-46-1 (+8.5%) | +2.2u | 13-30 (-32.1%) | 0-0 | 0-0 | 2026-11-21 |
| 7 | spread | `sharp_gap` | money % above ticket % | 41-35-3 (+3.6%) | +1.0u | 17-25 (-23.6%) | 5-3-1 (+20.9%) | 4-3-1 (+10.6%) | 2026-11-21 |
| 8 | moneyline | `money_level` | majority of the money | 61-27-1 (+3.3%) | +5.1u | 35-7 (+22.3%) | 7-3 (+3.4%) | 7-3 (+3.5%) | 2026-11-21 |
| 9 | total | `money_moving` | money shifting this way | 46-39 (+2.9%) | +2.7u | 15-18 (-13.1%) | 6-4 (+16.3%) | 5-4 (+7.9%) | 2026-11-21 |
| 10 | total | `fade_public_65` | 65%+ of tickets on the other side | 21-17 (+5.2%) | +4.7u | 28-33 (-12.6%) | 7-2 (+49.2%) | 6-2 (+44.4%) | 2026-12-13 |
| 11 | total | `money_delta` | big money swing this way | 19-16 (+3.5%) | +2.8u | 4-7 (-30.2%) | 4-0 (+92.1%) | 4-0 (+93.5%) | 2026-11-21 |

## TRIAL (75)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 12 | spread | `fade_public_65` | 65%+ of tickets on the other side | 14-6-2 (+35.1%) | +5.2u | 14-30 (-38.6%) | 1-1-1 (-2.9%) | 1-0-2 (+94.3%) | 2026-12-13 |
| 13 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 9-3 (+41.5%) | +5.0u | 3-1 (+42.2%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-11-21 |
| 14 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 10-4 (+34.8%) | +4.9u | 3-1 (+42.2%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-11-21 |
| 15 | moneyline | `old_strong` | 3 of the 5 original signals | 10-15 (+12.3%) | +1.6u | 4-25 (-66.8%) | 1-3 (-41.0%) | 1-2 (-25.3%) | 2026-12-03 |
| 16 | moneyline | `public_75` | 75%+ of tickets on this side | 7-1 (+29.9%) | +2.4u | 76-26-1 (+1.7%) | 7-1 (+29.3%) | 7-1 (+29.4%) | 2026-12-27 |
| 17 | total | `old_strong` | 3 of the 5 original signals | 12-8 (+13.3%) | +2.6u | 14-8 (+21.4%) | 2-0 (+89.4%) | 2-0 (+89.4%) | 2026-12-03 |
| 18 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 7-19 (+10.3%) | +0.4u | 2-7 (-62.2%) | 1-2 (-21.3%) | 0-1 (-100.0%) | 2026-11-21 |
| 19 | moneyline | `money_delta` | big money swing this way | 11-18 (+8.8%) | -0.4u | 4-5 (+6.7%) | 3-2 (+14.7%) | 3-2 (+12.3%) | 2026-11-21 |
| 20 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 2-0 (+90.1%) | +1.8u | 27-26 (-3.1%) | 3-0 (+88.6%) | 2-0 (+89.4%) | 2026-12-27 |
| 21 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 5-1 (+28.5%) | +1.7u | 27-29 (-20.0%) | 5-1 (+35.5%) | 4-1 (+27.2%) | 2026-12-27 |
| 22 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 4-2-2 (+27.5%) | +1.6u | 26-39 (-23.4%) | 5-1-1 (+60.6%) | 4-1-2 (+53.4%) | 2026-12-27 |
| 23 | moneyline | `public_65` | 65%+ of tickets on this side | 7-2 (+15.4%) | +1.4u | 82-30-1 (+2.0%) | 7-2 (+14.9%) | 7-2 (+15.0%) | 2026-12-27 |
| 24 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+95.2%) | +0.9u | 7-12 (-29.7%) | 2-0 (+91.1%) | 1-0 (+95.2%) | 2026-12-27 |
| 25 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 1-0 (+92.6%) | +0.9u | 8-4 (+27.6%) | 1-0 (+87.0%) | 1-0 (+92.6%) | 2026-12-27 |
| 26 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-0 (+89.3%) | +0.9u | 17-10 (+19.3%) | 0-0 | 0-0 | 2026-12-27 |
| 27 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-0 (+89.3%) | +0.9u | 19-14 (+9.7%) | 1-0 (+86.2%) | 1-0 (+86.2%) | 2026-12-27 |
| 28 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 2-0 (+43.8%) | +0.9u | 63-18 (+2.8%) | 2-0 (+44.1%) | 2-0 (+42.8%) | 2026-12-27 |
| 29 | spread | `with_public_60_64` | 60-64% of tickets on this side | 1-0 (+87.0%) | +0.9u | 13-7-1 (+22.1%) | 1-0 (+83.3%) | 0-0 | 2026-12-27 |
| 30 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 3-2-2 (+15.1%) | +0.8u | 22-31 (-20.7%) | 5-1-1 (+60.6%) | 4-1-2 (+53.4%) | 2026-12-27 |
| 31 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 8-18 (-3.7%) | +5.0u | 2-7 (-52.9%) | 2-1 (+37.3%) | 2-1 (+33.3%) | 2026-11-21 |
| 32 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 1-1 (+1.0%) | +0.0u | 8-17-1 (-21.0%) | 1-1 (+18.0%) | 1-1 (+12.0%) | 2026-12-27 |
| 33 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-1 (+1.0%) | +0.0u | 7-21 (-35.7%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 34 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-1 (+1.0%) | +0.0u | 5-17 (-47.0%) | 0-0 | 0-0 | 2026-12-27 |
| 35 | total | `public_75` | 75%+ of tickets on this side | 1-1 (-3.7%) | -0.1u | 23-19 (+4.3%) | 1-1 (-2.4%) | 1-1 (-2.4%) | 2026-12-27 |
| 36 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 14-6-1 (+33.5%) | 0-0 | 0-0 | 2026-12-27 |
| 37 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 16-9 (+21.2%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 13-7 (+23.6%) | 0-0 | 0-0 | 2026-12-27 |
| 39 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 17-11 (+15.8%) | 0-0 | 0-0 | 2026-12-27 |
| 40 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 4-1 (+53.0%) | 0-0 | 0-0 | 2026-12-27 |
| 41 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 2-1 (+81.3%) | 0-0 | 0-0 | 2026-12-27 |
| 42 | spread | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 5-2 (+36.0%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 20-17 (+4.4%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 44 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 3-2 (+11.5%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 20-19 (-2.3%) | 0-0 | 0-0 | 2026-12-27 |
| 46 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 5-6 (-2.0%) | 0-0 | 0-0 | 2026-12-27 |
| 47 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 6-5 (-4.0%) | 0-0 | 0-0 | 2026-12-27 |
| 49 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 19-20 (-7.0%) | 0-0 | 0-0 | 2026-12-27 |
| 50 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 2-3 (-30.6%) | 0-0 | 0-0 | 2026-12-27 |
| 51 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 1-2 (-51.9%) | 0-0 | 0-0 | 2026-12-27 |
| 52 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 17-20 (-12.4%) | 1-0 (+87.0%) | 0-0 | 2026-12-27 |
| 53 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 2-5 (-45.2%) | 0-0 | 0-0 | 2026-12-27 |
| 54 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 1-4 (-62.6%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 9-17 (-32.6%) | 0-1-1 (-100.0%) | 0-0 | 2026-12-27 |
| 56 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 12-22-1 (-31.1%) | 0-1-1 (-100.0%) | 0-0 | 2026-12-27 |
| 57 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 6-14-1 (-42.1%) | 0-0 | 0-0 | 2026-12-27 |
| 58 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 5-14 (-48.7%) | 0-0 | 0-0 | 2026-12-27 |
| 59 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 1-1 (-5.4%) | -0.1u | 21-18 (+2.1%) | 1-2 (-33.3%) | 1-2 (-36.4%) | 2026-12-27 |
| 60 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-1 (-5.4%) | -0.1u | 9-16-1 (-29.9%) | 0-0 | 0-0 | 2026-12-27 |
| 61 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-1 (-5.4%) | -0.1u | 14-24-1 (-28.5%) | 0-0 | 0-0 | 2026-12-27 |
| 62 | spread | `with_public_50_59` | 50-59% of tickets on this side | 1-1 (-8.3%) | -0.2u | 18-21 (-12.4%) | 2-1 (+27.8%) | 2-1 (+27.8%) | 2026-12-27 |
| 63 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 1-1 (-16.2%) | -0.3u | 17-8-1 (+5.4%) | 1-1 (-17.5%) | 1-1 (-16.2%) | 2026-12-27 |
| 64 | spread | `old_strong` | 3 of the 5 original signals | 8-9-1 (-8.1%) | -1.4u | 4-21-1 (-68.7%) | 0-1-1 (-100.0%) | 0-0 | 2026-12-03 |
| 65 | spread | `public_75` | 75%+ of tickets on this side | 0-1-1 (-100.0%) | -1.0u | 19-7 (+39.3%) | 0-1-1 (-100.0%) | 0-1-1 (-100.0%) | 2026-12-27 |
| 66 | total | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 12-7 (+21.5%) | 0-2 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 67 | spread | `public_65` | 65%+ of tickets on this side | 0-1-2 (-100.0%) | -1.0u | 36-27 (+9.0%) | 1-1-1 (-6.5%) | 0-1-2 (-100.0%) | 2026-12-27 |
| 68 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-1 (-100.0%) | -1.0u | 10-24 (-19.2%) | 1-1 (+18.0%) | 1-1 (+12.0%) | 2026-12-27 |
| 69 | total | `with_public_50_59` | 50-59% of tickets on this side | 0-1 (-100.0%) | -1.0u | 4-8 (-35.5%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 70 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 7-13-1 (-32.1%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 71 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-1 (-100.0%) | -1.0u | 10-22 (-42.0%) | 3-0 (+86.1%) | 1-0 (+57.5%) | 2026-12-27 |
| 72 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-1 (-100.0%) | -1.0u | 3-18 (-67.7%) | 1-1 (+18.0%) | 1-1 (+12.0%) | 2026-12-27 |
| 73 | spread | `consensus_gap` | FanDuel better than the other books | 8-10-1 (-16.5%) | -3.0u | 5-3 (+14.1%) | 0-0 | 0-0 | 2026-11-21 |
| 74 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 1-3 (-51.9%) | -2.1u | 46-23 (+26.9%) | 1-3 (-51.8%) | 1-3 (-51.8%) | 2026-12-27 |
| 75 | total | `auto_follow_move+money_level` | FanDuel moved this way; majority of the money | 1-3 (-52.3%) | -2.1u | 26-11 (+34.5%) | 1-3 (-51.2%) | 1-3 (-51.2%) | 2026-12-27 |
| 76 | total | `auto_pin_move+money_level+full_limit` | Pinnacle moved this way; majority of the money; Pinnacle at full limit | 1-3 (-52.3%) | -2.1u | 31-15 (+28.6%) | 1-3 (-51.2%) | 1-3 (-51.2%) | 2026-12-27 |
| 77 | total | `with_public_65_74` | 65-74% of tickets on this side | 0-2 (-100.0%) | -2.0u | 26-27 (-6.2%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 78 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-2 (-100.0%) | -2.0u | 18-63 (-22.9%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 79 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-2 (-100.0%) | -2.0u | 12-35 (-28.4%) | 1-3 (-41.0%) | 1-2 (-25.3%) | 2026-12-27 |
| 80 | total | `auto_pin_move+money_level+pin_hold` | Pinnacle moved this way; majority of the money; Pinnacle's move is holding | 0-3 (-100.0%) | -3.0u | 25-9 (+40.4%) | 0-3 (-100.0%) | 0-3 (-100.0%) | 2026-12-27 |
| 81 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-3 (-100.0%) | -3.0u | 39-19 (+27.4%) | 0-3 (-100.0%) | 0-3 (-100.0%) | 2026-12-27 |
| 82 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 4-8 (-34.9%) | -4.2u | 0-2 (-100.0%) | 0-0 | 0-0 | 2026-11-21 |
| 83 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 11-17-2 (-23.0%) | -3.4u | 1-9 (-81.3%) | 0-1-1 (-100.0%) | 0-0 | 2026-11-21 |
| 84 | total | `public_65` | 65%+ of tickets on this side | 2-6 (-52.1%) | -4.2u | 48-43 (+0.7%) | 2-7 (-56.6%) | 2-6 (-51.2%) | 2026-12-27 |
| 85 | spread | `rlm` | line moved against the public | 11-18-2 (-25.7%) | -3.4u | 1-11 (-84.4%) | 0-1-1 (-100.0%) | 0-0 | 2026-11-21 |
| 86 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 5-14 (-32.2%) | -6.1u | 3-7 (-28.6%) | 1-2 (-21.3%) | 1-1 (+12.0%) | 2026-11-21 |
| 87 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 3-8 (-47.1%) | -5.2u | 0-6 (-100.0%) | 0-0 | 0-0 | 2026-11-21 |

## BENCH (15)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 88 | total | `money_level` | majority of the money | 46-43 (-1.4%) | -6.7u | 23-19 (+5.1%) | 2-8 (-61.0%) | 2-8 (-61.0%) | 2026-11-21 |
| 89 | total | `pin_value` | FanDuel's number better than Pinnacle's | 21-19 (-1.5%) | -1.2u | 12-11 (-2.2%) | 2-5 (-46.7%) | 1-5 (-69.0%) | 2026-11-21 |
| 90 | moneyline | `money_moving` | money shifting this way | 39-43-1 (-2.3%) | +7.4u | 14-19 (-24.9%) | 7-3 (+8.9%) | 7-3 (+14.7%) | 2026-11-21 |
| 91 | spread | `money_delta` | big money swing this way | 17-18-2 (-7.4%) | -3.0u | 3-14 (-66.5%) | 2-4-1 (-35.4%) | 2-3-2 (-24.3%) | 2026-11-21 |
| 92 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 18-19-1 (-8.4%) | -3.9u | 16-3 (+57.6%) | 1-1 (-8.4%) | 0-0 | 2026-11-21 |
| 93 | moneyline | `follow_move` | FanDuel moved this way | 44-40-1 (-8.2%) | -2.2u | 17-18 (-20.4%) | 6-3 (+8.9%) | 7-2 (+22.0%) | 2026-11-21 |
| 94 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 10-22 (-10.1%) | +3.3u | 2-15 (-71.2%) | 1-3 (-41.0%) | 1-2 (-25.3%) | 2026-11-21 |
| 95 | moneyline | `rlm` | line moved against the public | 11-24 (-12.0%) | +1.6u | 4-16 (-51.0%) | 1-3 (-41.0%) | 1-2 (-25.3%) | 2026-11-21 |
| 96 | spread | `follow_move` | FanDuel moved this way | 31-36-3 (-10.7%) | -2.6u | 16-21 (-17.1%) | 4-1-1 (+56.4%) | 3-0-2 (+93.4%) | 2026-11-21 |
| 97 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 11-28-1 (-15.9%) | -5.8u | 21-61 (-24.2%) | 2-7 (-54.2%) | 2-7 (-55.6%) | 2026-12-13 |
| 98 | moneyline | `pin_move` | Pinnacle moved this way | 32-37 (-15.1%) | -1.5u | 15-11 (-8.0%) | 7-1 (+41.3%) | 6-1 (+37.0%) | 2026-11-21 |
| 99 | spread | `money_level` | majority of the money | 38-47-3 (-15.3%) | -2.8u | 25-17 (+13.4%) | 5-4-1 (+6.6%) | 4-3-2 (+9.6%) | 2026-11-21 |
| 100 | moneyline | `sharp_gap` | money % above ticket % | 30-52-1 (-16.4%) | +3.0u | 21-19 (-7.0%) | 3-7 (-42.3%) | 3-7 (-43.3%) | 2026-11-21 |
| 101 | spread | `pin_move` | Pinnacle moved this way | 29-39-2 (-18.0%) | -2.9u | 8-10 (-15.3%) | 4-2-1 (+29.4%) | 4-1-2 (+53.4%) | 2026-11-21 |
| 102 | spread | `money_moving` | money shifting this way | 34-47-3 (-19.5%) | -0.9u | 10-21 (-39.0%) | 6-3-1 (+29.5%) | 5-3-2 (+21.6%) | 2026-11-21 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 0-1 (-100.0%) | 4-8 (-35.5%) | 0-1 (-100.0%) | 8-4 (+27.6%) |
| total | 60-64% | 0-1 (-100.0%) | 12-7 (+21.5%) | 8-2 (+53.8%) | 7-12 (-29.7%) |
| total | 65-74% | 0-2 (-100.0%) | 26-27 (-6.2%) | 18-20 (-9.5%) | 27-26 (-3.1%) |
| total | 75-84% | 0-0 | 20-19 (-2.3%) | 17-16 (-1.9%) | 19-20 (-7.0%) |
| total | 85-100% | 0-0 | 4-1 (+53.0%) | 2-1 (+24.6%) | 1-4 (-62.6%) |
| spread | 50-59% | 1-1 (-8.3%) | 18-21 (-12.4%) | 12-13 (-8.2%) | 21-18 (+2.1%) |
| spread | 60-64% | 1-0 (+87.0%) | 13-7-1 (+22.1%) | 9-6-1 (+12.7%) | 7-13-1 (-32.1%) |
| spread | 65-74% | 0-0 | 17-20 (-12.4%) | 5-17 (-56.6%) | 20-17 (+4.4%) |
| spread | 75-84% | 0-0 | 14-6-1 (+33.5%) | 9-5-1 (+21.9%) | 6-14-1 (-42.1%) |
| spread | 85-100% | 0-0 | 5-2 (+36.0%) | 3-2 (+14.1%) | 2-5 (-45.2%) |
| moneyline | 50-59% | 0-0 | 2-3 (-30.6%) | 1-3 (-58.1%) | 3-2 (+11.5%) |
| moneyline | 60-64% | 0-0 | 1-2 (-51.9%) | 0-2 (-100.0%) | 2-1 (+81.3%) |
| moneyline | 65-74% | 0-0 | 6-5 (-4.0%) | 4-3 (-1.5%) | 5-6 (-2.0%) |
| moneyline | 75-84% | 1-1 (-16.2%) | 17-8-1 (+5.4%) | 13-4-1 (+18.1%) | 8-17-1 (-21.0%) |
| moneyline | 85-100% | 2-0 (+43.8%) | 63-18 (+2.8%) | 37-16 (-9.4%) | 18-63 (-22.9%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2027-01-01T01:15 | Baltimore Ravens @ Cincinnati Bengals | Over 51.5 (-115) | `pin_move` 48-23 (+28.6%) | sharp_gap, money_moving, fade_public_65, money_delta, pin_rlm, fade_public_65_74, pin_holding, auto_pin_move+money_level+pin_hold, pin_holding+good_number, money_level | yes |
| COOLING | 2027-01-02T21:30 | Washington Commanders @ Jacksonville Jaguars | Under 43.5 (-108) | `pin_move` 48-23 (+28.6%) | follow_move, with_public_60_64, pin_holding | yes |
| COOLING | 2027-01-03T01:00 | Kansas City Chiefs @ Los Angeles Chargers | Under 43.5 (-105) | `pin_move` 48-23 (+28.6%) | pin_holding, with_public_65_74, public_65 | yes |
| COOLING | 2027-01-03T18:00 | Indianapolis Colts @ Cleveland Browns | Over 40.5 (-120) | `pin_move` 48-23 (+28.6%) | follow_move, rlm, sharp_gap, pin_rlm, rlm_ratio, old_strong, fade_public_60_64, justin_quiet_money, justin_quiet_money+pin, pin_holding, auto_follow_move+money_level, auto_pin_move+money_level+pin_hold, pin_holding+good_number, money_level, pin_value | yes |
| COOLING | 2027-01-03T18:00 | Minnesota Vikings @ New York Jets | Under 38.5 (-115) | `pin_move` 48-23 (+28.6%) | money_moving, with_public_60_64, pin_holding, auto_pin_move+money_level+pin_hold, pin_holding+good_number, money_level, pin_value | yes |
| COOLING | 2027-01-03T18:00 | Buffalo Bills @ Miami Dolphins | Under 43.5 (+100) | `pin_move` 48-23 (+28.6%) | sharp_gap, money_moving, with_public_50_59, pin_holding, auto_pin_move+money_level+pin_hold, money_level | yes |
| COOLING | 2027-01-03T21:25 | Detroit Lions @ Chicago Bears | Under 49.5 (-110) | `pin_move` 48-23 (+28.6%) | follow_move, sharp_gap, fade_public_50_59, justin_quiet_money, justin_quiet_money+pin, pin_holding, auto_follow_move+money_level, auto_pin_move+money_level+pin_hold, pin_holding+good_number, money_level | yes |
| COOLING | 2027-01-03T21:25 | Philadelphia Eagles @ San Francisco 49ers | Under 40.5 (-105) | `pin_move` 48-23 (+28.6%) | sharp_gap, money_moving, with_public_50_59, pin_holding, auto_pin_move+money_level+pin_hold, money_level | yes |
| COOLING | 2027-01-05T01:15 | Houston Texans @ Green Bay Packers | Under 42.5 (-115) | `pin_move` 48-23 (+28.6%) | sharp_gap, money_moving, with_public_60_64, pin_holding, auto_pin_move+money_level+pin_hold, pin_holding+good_number, money_level, pin_value | yes |
| COOLING | 2027-01-03T18:00 | Minnesota Vikings @ New York Jets | Over 38.5 (-105) | `follow_move` 42-22 (+25.0%) | rlm, sharp_gap, rlm_ratio, fade_public_60_64, justin_quiet_money | yes |
| COOLING | 2027-01-03T18:00 | New York Giants @ Dallas Cowboys | Over 53.5 (-110) | `follow_move` 42-22 (+25.0%) | rlm, rlm_quiet, sharp_gap, fade_public_65, rlm_ratio, old_strong, justin_quiet_money, justin_fade+line, fade_public_75_84 | yes |
| COOLING | 2027-01-03T21:25 | Philadelphia Eagles @ San Francisco 49ers | Over 40.5 (-115) | `follow_move` 42-22 (+25.0%) | rlm_quiet, money_delta, fade_public_50_59, pin_value | yes |
| LEAD | 2027-01-02T21:30 | Washington Commanders @ Jacksonville Jaguars | Over 43.5 (-112) | `sharp_gap` 48-34 (+11.8%) | money_moving, money_delta, fade_public_60_64, money_level, pin_value | yes |
| LEAD | 2027-01-03T01:00 | Kansas City Chiefs @ Los Angeles Chargers | Over 43.5 (-115) | `sharp_gap` 48-34 (+11.8%) | money_moving, fade_public_65, money_delta, fade_public_65_74, money_level, pin_value | yes |
| LEAD | 2027-01-03T18:00 | New Orleans Saints @ Atlanta Falcons | Over 44.5 (-115) | `sharp_gap` 48-34 (+11.8%) | fade_public_65, fade_public_65_74, pin_value | yes |
| LEAD | 2027-01-03T18:00 | Pittsburgh Steelers @ Tennessee Titans | Under 38.5 (-115) | `sharp_gap` 48-34 (+11.8%) | money_moving, fade_public_60_64, money_level | yes |
| LEAD | 2027-01-03T18:00 | Los Angeles Rams @ Tampa Bay Buccaneers | Over 40.5 (-110) | `sharp_gap` 48-34 (+11.8%) | fade_public_65, fade_public_65_74, money_level | yes |
| LEAD | 2027-01-03T18:00 | Seattle Seahawks @ Carolina Panthers | Under 45.5 (-112) | `sharp_gap` 48-34 (+11.8%) | fade_public_60_64 | yes |
| LEAD | 2027-01-03T21:05 | Las Vegas Raiders @ Arizona Cardinals | Over 46.5 (-112) | `sharp_gap` 48-34 (+11.8%) | money_moving, fade_public_65, fade_public_75_84 | yes |
| LEAD | 2027-01-04T01:20 | Denver Broncos @ New England Patriots | Under 38.5 (-105) | `sharp_gap` 48-34 (+11.8%) | money_moving, with_public_65_74, public_65, money_level | yes |
| LEAD | 2027-01-02T21:30 | Washington Commanders @ Jacksonville Jaguars | Washington Commanders ML +245 | `consensus_gap` 26-46-1 (+8.5%) | pin_rlm, fade_public_85_100, money_moving, fade_public_65, pin_move, sharp_gap | yes |
| LEAD | 2027-01-03T01:00 | Kansas City Chiefs @ Los Angeles Chargers | Los Angeles Chargers ML +340 | `consensus_gap` 26-46-1 (+8.5%) | pin_value, fade_public_85_100, fade_public_65 | yes |
| LEAD | 2027-01-03T21:25 | Philadelphia Eagles @ San Francisco 49ers | Philadelphia Eagles ML +1100 | `consensus_gap` 26-46-1 (+8.5%) | pin_value, pin_rlm, fade_public_85_100, fade_public_65, sharp_gap | yes |
| LEAD | 2027-01-04T01:20 | Denver Broncos @ New England Patriots | Denver Broncos ML -152 | `consensus_gap` 26-46-1 (+8.5%) | money_level, public_75, public_65, with_public_85_100 | yes |
| LEAD | 2027-01-01T01:15 | Baltimore Ravens @ Cincinnati Bengals | Cincinnati Bengals -10.5 (-112) | `sharp_gap` 41-35-3 (+3.6%) | pin_holding, pin_holding+good_number, with_public_65_74, public_65, pin_value, follow_move, money_level, pin_move | yes |
| LEAD | 2027-01-02T21:30 | Washington Commanders @ Jacksonville Jaguars | Washington Commanders +6.5 (-110) | `sharp_gap` 41-35-3 (+3.6%) | with_public_50_59, follow_move, money_level | yes |
| LEAD | 2027-01-03T01:00 | Kansas City Chiefs @ Los Angeles Chargers | Kansas City Chiefs -7.5 (-105) | `sharp_gap` 41-35-3 (+3.6%) | with_public_75_84, public_75, public_65, money_level | yes |
| LEAD | 2027-01-03T18:00 | Indianapolis Colts @ Cleveland Browns | Cleveland Browns -4.5 (-115) | `sharp_gap` 41-35-3 (+3.6%) | with_public_65_74, public_65, money_level, money_moving | yes |
| LEAD | 2027-01-03T18:00 | Minnesota Vikings @ New York Jets | Minnesota Vikings -4.5 (+100) | `sharp_gap` 41-35-3 (+3.6%) | pin_holding, pin_holding+good_number, with_public_50_59, money_level, pin_move | yes |
| LEAD | 2027-01-03T18:00 | New York Giants @ Dallas Cowboys | New York Giants +2.5 (+100) | `sharp_gap` 41-35-3 (+3.6%) | with_public_60_64, follow_move, money_level | yes |
| LEAD | 2027-01-03T18:00 | New Orleans Saints @ Atlanta Falcons | Atlanta Falcons +2.5 (+100) | `sharp_gap` 41-35-3 (+3.6%) | fade_public_65, fade_public_65_74, justin_fade+line, justin_quiet_money, old_strong, rlm_quiet, rlm, follow_move | yes |
| LEAD | 2027-01-03T18:00 | Buffalo Bills @ Miami Dolphins | Buffalo Bills -16.5 (-115) | `sharp_gap` 41-35-3 (+3.6%) | pin_holding, pin_holding+good_number, with_public_65_74, public_65, pin_value, money_level, pin_move | yes |
| LEAD | 2027-01-03T18:00 | Pittsburgh Steelers @ Tennessee Titans | Pittsburgh Steelers -2.5 (-110) | `sharp_gap` 41-35-3 (+3.6%) | with_public_50_59, follow_move, money_level | yes |
| LEAD | 2027-01-03T18:00 | Los Angeles Rams @ Tampa Bay Buccaneers | Los Angeles Rams -3.5 (-115) | `sharp_gap` 41-35-3 (+3.6%) | with_public_65_74, public_65, money_level, money_moving | yes |
| LEAD | 2027-01-03T18:00 | Seattle Seahawks @ Carolina Panthers | Seattle Seahawks -3.5 (-105) | `sharp_gap` 41-35-3 (+3.6%) | fade_public_50_59, money_level | yes |
| LEAD | 2027-01-03T21:05 | Las Vegas Raiders @ Arizona Cardinals | Las Vegas Raiders -5.5 (-112) | `sharp_gap` 41-35-3 (+3.6%) | with_public_75_84, public_75, public_65, money_level, money_moving | yes |
| LEAD | 2027-01-03T21:25 | Detroit Lions @ Chicago Bears | Detroit Lions +5.5 (-105) | `sharp_gap` 41-35-3 (+3.6%) | with_public_75_84, public_75, public_65, money_level | yes |
| LEAD | 2027-01-03T21:25 | Philadelphia Eagles @ San Francisco 49ers | Philadelphia Eagles +17.5 (-120) | `sharp_gap` 41-35-3 (+3.6%) | fade_public_65, fade_public_65_74, consensus_gap, money_moving | yes |
| LEAD | 2027-01-04T01:20 | Denver Broncos @ New England Patriots | New England Patriots +3 (-120) | `sharp_gap` 41-35-3 (+3.6%) | fade_public_65, pin_holding, pin_holding+good_number, fade_public_65_74, justin_quiet_money+pin, justin_quiet_money, old_strong, consensus_gap, pin_rlm, rlm, rlm_ratio, pin_value, follow_move, pin_move | yes |
| LEAD | 2027-01-05T01:15 | Houston Texans @ Green Bay Packers | Houston Texans +3.5 (-110) | `sharp_gap` 41-35-3 (+3.6%) | fade_public_65, pin_holding, pin_holding+good_number, fade_public_65_74, pin_rlm, money_delta, money_level, pin_move, money_moving | yes |
| LEAD | 2027-01-01T01:15 | Baltimore Ravens @ Cincinnati Bengals | Cincinnati Bengals ML -670 | `money_level` 61-27-1 (+3.3%) | public_75, pin_holding, public_65, with_public_85_100, follow_move, pin_move | yes |
| LEAD | 2027-01-02T21:30 | Washington Commanders @ Jacksonville Jaguars | Jacksonville Jaguars ML -300 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100 | yes |
| LEAD | 2027-01-03T01:00 | Kansas City Chiefs @ Los Angeles Chargers | Kansas City Chiefs ML -430 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100, follow_move, sharp_gap | yes |
| LEAD | 2027-01-03T18:00 | Indianapolis Colts @ Cleveland Browns | Cleveland Browns ML -255 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100, money_moving, follow_move | yes |
| LEAD | 2027-01-03T18:00 | Minnesota Vikings @ New York Jets | Minnesota Vikings ML -198 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100, pin_move, sharp_gap | yes |
| LEAD | 2027-01-03T18:00 | New York Giants @ Dallas Cowboys | Dallas Cowboys ML -152 | `money_level` 61-27-1 (+3.3%) | public_65, with_public_65_74, money_moving | yes |
| LEAD | 2027-01-03T18:00 | New Orleans Saints @ Atlanta Falcons | New Orleans Saints ML -148 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_75_84, sharp_gap | yes |
| LEAD | 2027-01-03T18:00 | Buffalo Bills @ Miami Dolphins | Buffalo Bills ML -2000 | `money_level` 61-27-1 (+3.3%) | public_75, pin_holding, public_65, with_public_85_100, follow_move, pin_move | yes |
| LEAD | 2027-01-03T18:00 | Pittsburgh Steelers @ Tennessee Titans | Pittsburgh Steelers ML -136 | `money_level` 61-27-1 (+3.3%) | public_75, pin_holding, public_65, with_public_75_84, money_moving, follow_move, pin_move, sharp_gap | yes |
| LEAD | 2027-01-03T18:00 | Los Angeles Rams @ Tampa Bay Buccaneers | Los Angeles Rams ML -200 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100, money_moving, sharp_gap | yes |
| LEAD | 2027-01-03T18:00 | Seattle Seahawks @ Carolina Panthers | Seattle Seahawks ML -188 | `money_level` 61-27-1 (+3.3%) | public_75, pin_holding, public_65, with_public_85_100, pin_holding+good_number, money_moving, follow_move, pin_move, sharp_gap | yes |
| LEAD | 2027-01-03T21:05 | Las Vegas Raiders @ Arizona Cardinals | Las Vegas Raiders ML -275 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100, money_moving, sharp_gap | yes |
| LEAD | 2027-01-03T21:25 | Detroit Lions @ Chicago Bears | Detroit Lions ML +215 | `money_level` 61-27-1 (+3.3%) | pin_value, money_delta, fade_public_75_84, money_moving, fade_public_65, sharp_gap | yes |
| LEAD | 2027-01-03T21:25 | Philadelphia Eagles @ San Francisco 49ers | San Francisco 49ers ML -2200 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100, money_moving | yes |
| LEAD | 2027-01-05T01:15 | Houston Texans @ Green Bay Packers | Green Bay Packers ML -198 | `money_level` 61-27-1 (+3.3%) | public_75, public_65, with_public_85_100, sharp_gap | yes |
| LEAD | 2027-01-03T18:00 | Indianapolis Colts @ Cleveland Browns | Under 40.5 (+100) | `money_moving` 46-39 (+2.9%) | with_public_60_64 | yes |
| LEAD | 2027-01-03T18:00 | New York Giants @ Dallas Cowboys | Under 53.5 (-110) | `money_moving` 46-39 (+2.9%) | public_75, with_public_75_84, public_65, money_level | yes |
| LEAD | 2027-01-03T18:00 | New Orleans Saints @ Atlanta Falcons | Under 44.5 (-105) | `money_moving` 46-39 (+2.9%) | with_public_65_74, public_65, money_level | yes |
| LEAD | 2027-01-03T18:00 | Los Angeles Rams @ Tampa Bay Buccaneers | Under 40.5 (-110) | `money_moving` 46-39 (+2.9%) | with_public_65_74, public_65 | yes |
| LEAD | 2027-01-03T18:00 | Seattle Seahawks @ Carolina Panthers | Over 45.5 (-108) | `money_moving` 46-39 (+2.9%) | with_public_60_64 | yes |
| LEAD | 2027-01-03T21:25 | Detroit Lions @ Chicago Bears | Over 49.5 (-110) | `money_moving` 46-39 (+2.9%) | with_public_50_59 | yes |
| LEAD | 2027-01-04T01:20 | Denver Broncos @ New England Patriots | Over 38.5 (-115) | `fade_public_65` 21-17 (+5.2%) | fade_public_65_74 | yes |
| LEAD | 2027-01-03T18:00 | Buffalo Bills @ Miami Dolphins | Over 43.5 (-120) | `money_delta` 19-16 (+3.5%) | fade_public_50_59, pin_value | yes |
| TRIAL | 2027-01-01T01:15 | Baltimore Ravens @ Cincinnati Bengals | Baltimore Ravens +10.5 (-108) | `fade_public_65` 14-6-2 (+35.1%) | fade_public_65_74, money_moving | yes |
| TRIAL | 2027-01-03T01:00 | Kansas City Chiefs @ Los Angeles Chargers | Los Angeles Chargers +7.5 (-115) | `fade_public_65` 14-6-2 (+35.1%) | justin_fade+line+pin, justin_fade+line, fade_public_75_84, old_strong, rlm_quiet, rlm, follow_move, pin_move, money_moving | yes |
| TRIAL | 2027-01-03T18:00 | Indianapolis Colts @ Cleveland Browns | Indianapolis Colts +4.5 (-105) | `fade_public_65` 14-6-2 (+35.1%) | pin_holding, pin_holding+good_number, fade_public_65_74, pin_move | yes |
| TRIAL | 2027-01-03T18:00 | Buffalo Bills @ Miami Dolphins | Miami Dolphins +16.5 (-105) | `fade_public_65` 14-6-2 (+35.1%) | fade_public_65_74, justin_fade+line, old_strong, rlm_quiet, rlm, money_delta, follow_move, money_moving | yes |
| TRIAL | 2027-01-03T18:00 | Los Angeles Rams @ Tampa Bay Buccaneers | Tampa Bay Buccaneers +3.5 (-105) | `fade_public_65` 14-6-2 (+35.1%) | fade_public_65_74 | yes |
| TRIAL | 2027-01-03T21:05 | Las Vegas Raiders @ Arizona Cardinals | Arizona Cardinals +5.5 (-108) | `fade_public_65` 14-6-2 (+35.1%) | fade_public_75_84 | yes |
| TRIAL | 2027-01-03T21:25 | Detroit Lions @ Chicago Bears | Chicago Bears -5.5 (-115) | `fade_public_65` 14-6-2 (+35.1%) | pin_holding, pin_holding+good_number, justin_fade+line+pin, justin_fade+line, fade_public_75_84, old_strong, rlm_quiet, rlm, follow_move, pin_move, money_moving | yes |
| TRIAL | 2027-01-03T18:00 | Minnesota Vikings @ New York Jets | New York Jets ML +166 | `old_strong` 10-15 (+12.3%) | fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, rlm, fade_public_65 | yes |
| TRIAL | 2027-01-03T18:00 | New York Giants @ Dallas Cowboys | New York Giants ML +128 | `old_strong` 10-15 (+12.3%) | pin_holding, fade_public_65_74, justin_fade+line+pin, justin_fade+line, follow_move, rlm_quiet, rlm, fade_public_65, pin_move | yes |
| TRIAL | 2027-01-03T18:00 | New Orleans Saints @ Atlanta Falcons | Atlanta Falcons ML +126 | `old_strong` 10-15 (+12.3%) | pin_holding, fade_public_75_84, justin_fade+line+pin, pin_holding+good_number, justin_fade+line, money_moving, follow_move, rlm_quiet, rlm, fade_public_65, pin_move | yes |
| TRIAL | 2027-01-03T18:00 | Los Angeles Rams @ Tampa Bay Buccaneers | Tampa Bay Buccaneers ML +168 | `old_strong` 10-15 (+12.3%) | fade_public_85_100, justin_fade+line, follow_move, rlm_quiet, rlm, fade_public_65 | yes |
| TRIAL | 2027-01-04T01:20 | Denver Broncos @ New England Patriots | New England Patriots ML +128 | `old_strong` 10-15 (+12.3%) | money_delta, pin_holding, pin_rlm, justin_quiet_money, justin_quiet_money+pin, justin_fade+line+pin, pin_holding+good_number, fade_public_85_100, justin_fade+line, rlm_ratio, money_moving, follow_move, rlm_quiet, rlm, fade_public_65, pin_move, sharp_gap | yes |
| TRIAL | 2027-01-03T21:25 | Detroit Lions @ Chicago Bears | Chicago Bears ML -260 | `public_75` 7-1 (+29.9%) | pin_holding, public_65, with_public_75_84, follow_move, pin_move | yes |
| TRIAL | 2027-01-01T01:15 | Baltimore Ravens @ Cincinnati Bengals | Baltimore Ravens ML +490 | `pin_value` 7-19 (+10.3%) | fade_public_85_100, money_moving, fade_public_65, sharp_gap | yes |
| TRIAL | 2027-01-03T18:00 | Indianapolis Colts @ Cleveland Browns | Indianapolis Colts ML +205 | `pin_value` 7-19 (+10.3%) | pin_holding, pin_holding+good_number, fade_public_85_100, fade_public_65, pin_move | yes |
| TRIAL | 2027-01-03T18:00 | Buffalo Bills @ Miami Dolphins | Miami Dolphins ML +1100 | `pin_value` 7-19 (+10.3%) | fade_public_85_100, money_moving, fade_public_65, sharp_gap | yes |
| TRIAL | 2027-01-05T01:15 | Houston Texans @ Green Bay Packers | Houston Texans ML +166 | `pin_holding` 5-1 (+28.5%) | pin_holding+good_number, fade_public_85_100, fade_public_65, pin_move | yes |
| TRIAL | 2027-01-03T18:00 | New Orleans Saints @ Atlanta Falcons | New Orleans Saints -2.5 (-120) | `pin_holding` 4-2-2 (+27.5%) | pin_holding+good_number, with_public_65_74, public_65, pin_value, money_level, pin_move, money_moving | yes |
| TRIAL | 2027-01-03T18:00 | Pittsburgh Steelers @ Tennessee Titans | Tennessee Titans +2.5 (-110) | `pin_holding` 4-2-2 (+27.5%) | pin_holding+good_number, fade_public_50_59, money_delta, pin_value, pin_move, money_moving | yes |
| TRIAL | 2027-01-05T01:15 | Houston Texans @ Green Bay Packers | Over 42.5 (-105) | `fade_public_60_64` 1-0 (+95.2%) | - | yes |
| TRIAL | 2027-01-03T18:00 | Pittsburgh Steelers @ Tennessee Titans | Tennessee Titans ML +116 | `fade_public_75_84` 1-1 (+1.0%) | fade_public_65 | yes |
| TRIAL | 2027-01-03T21:05 | Las Vegas Raiders @ Arizona Cardinals | Under 46.5 (-108) | `public_75` 1-1 (-3.7%) | with_public_75_84, public_65, money_level | yes |
| TRIAL | 2027-01-03T21:25 | Philadelphia Eagles @ San Francisco 49ers | San Francisco 49ers -17.5 (+100) | `with_public_65_74` 0-0 | public_65, follow_move, money_level | yes |
| TRIAL | 2027-01-04T01:20 | Denver Broncos @ New England Patriots | Denver Broncos -3 (+100) | `with_public_65_74` 0-0 | public_65, money_level, money_moving | yes |
| TRIAL | 2027-01-05T01:15 | Houston Texans @ Green Bay Packers | Green Bay Packers -3.5 (-110) | `with_public_65_74` 0-0 | public_65 | yes |
| TRIAL | 2027-01-02T21:30 | Washington Commanders @ Jacksonville Jaguars | Jacksonville Jaguars -6.5 (-110) | `fade_public_50_59` 1-1 (-5.4%) | money_delta, pin_value, money_moving | yes |
| TRIAL | 2027-01-03T18:00 | Minnesota Vikings @ New York Jets | New York Jets +4.5 (-120) | `fade_public_50_59` 1-1 (-5.4%) | money_delta, money_moving | yes |
| TRIAL | 2027-01-03T18:00 | Seattle Seahawks @ Carolina Panthers | Carolina Panthers +3.5 (-115) | `with_public_50_59` 1-1 (-8.3%) | money_moving | yes |
| TRIAL | 2027-01-03T18:00 | Pittsburgh Steelers @ Tennessee Titans | Over 38.5 (-105) | `with_public_60_64` 0-1 (-100.0%) | - | yes |
| TRIAL | 2027-01-03T18:00 | New York Giants @ Dallas Cowboys | Dallas Cowboys -2.5 (-120) | `fade_public_60_64` 0-1 (-100.0%) | pin_value, money_moving | yes |
| TRIAL | 2027-01-01T01:15 | Baltimore Ravens @ Cincinnati Bengals | Under 51.5 (-105) | `with_public_65_74` 0-2 (-100.0%) | public_65 | yes |
| TRIAL | 2027-01-03T18:00 | Seattle Seahawks @ Carolina Panthers | Carolina Panthers ML +158 | `fade_public_85_100` 0-2 (-100.0%) | fade_public_65 | yes |
| TRIAL | 2027-01-03T21:05 | Las Vegas Raiders @ Arizona Cardinals | Arizona Cardinals ML +225 | `fade_public_85_100` 0-2 (-100.0%) | fade_public_65 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).

## Props (forward, from their own grader)

| signal | when | record | ROI |
|---|---|---|---|
| fd_move | early | 72-54 | +9.4% |
| pin_value | early | 3-1 | +41.2% |
| fd_juice | early | 38-29 | +2.4% |
| fd_juice | close | 438-341 | +0.2% |
| fd_move | close | 792-750 | -2.0% |
| pin_lead | close | 90-83 | -2.2% |
| td_steam | early | 0-1 | -100.0% |
| td_steam | close | 30-82 | -10.3% |
| pin_price | early | 1-3 | -50.5% |
| pin_value | close | 344-371 | -10.3% |
| pin_price | close | 94-254 | -23.7% |

## Halves, quarters, team totals (forward, from their own grader)

| signal | when | record | ROI |
|---|---|---|---|
| follow_move | early | 26-15 | +15.1% |
| follow_move | close | 334-280 | +3.7% |
| fd_juice | close | 118-116 | -7.0% |
| pin_value | early | 67-67 | -7.9% |
| pin_price | early | 16-26 | -10.7% |
| fd_juice | early | 8-10 | -16.2% |
| pin_value | close | 89-107 | -15.8% |
| pin_price | close | 19-35 | -19.8% |
