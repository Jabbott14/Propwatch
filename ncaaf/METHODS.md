# NCAAF methods, ranked

Generated 2027-01-01 07:00 UTC by `methods.py` from 116 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

100 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (9)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `pin_move` | Pinnacle moved this way | 43-24 (+11.6%) | +1.5u | 0-0 | 4-4 (-28.2%) | 6-2 (+13.7%) | 2026-11-21 |
| 2 | spread | `consensus_gap` | FanDuel better than the other books | 24-15 (+14.8%) | +6.1u | 0-0 | 5-3 (+16.3%) | 2-0 (+84.7%) | 2026-11-21 |
| 3 | spread | `follow_move` | FanDuel moved this way | 54-40 (+9.3%) | +6.4u | 0-0 | 3-6 (-36.3%) | 5-3 (+18.5%) | 2026-11-21 |
| 4 | spread | `money_level` | majority of the money | 63-49 (+7.3%) | +2.7u | 0-0 | 5-6 (-13.8%) | 5-6 (-13.6%) | 2026-11-21 |
| 5 | spread | `pin_move` | Pinnacle moved this way | 45-36 (+5.4%) | +2.7u | 0-0 | 1-6 (-72.1%) | 4-3 (+7.7%) | 2026-11-21 |
| 6 | moneyline | `money_level` | majority of the money | 82-31 (+3.0%) | -1.9u COOLING | 0-0 | 8-3 (+9.7%) | 9-2 (+19.7%) | 2026-11-21 |
| 7 | spread | `sharp_gap` | money % above ticket % | 62-53 (+2.6%) | +2.7u | 0-0 | 5-6 (-13.8%) | 6-4 (+13.9%) | 2026-11-21 |
| 8 | spread | `money_moving` | money shifting this way | 62-53 (+2.6%) | +2.7u | 0-0 | 5-6 (-13.8%) | 6-4 (+13.9%) | 2026-11-21 |
| 9 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 12-19 (+0.1%) | +0.8u | 0-0 | 3-1 (+55.6%) | 2-1 (+39.3%) | 2026-11-21 |

## TRIAL (69)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 10 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 3-1 (+74.5%) | +3.0u | 8-9 (+6.9%) | 2-1 (+42.7%) | 2-1 (+46.7%) | 2026-12-27 |
| 11 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 3-0 (+90.4%) | +2.7u | 14-16 (-11.3%) | 3-5 (-26.8%) | 3-2 (+16.0%) | 2026-12-27 |
| 12 | total | `mined_bigger_bets_other_side` | ticket % 10+ points above money %; Pinnacle at its highest limit | 4-1 (+53.3%) | +2.7u | 27-13 (+29.7%) | 5-3 (+20.2%) | 4-3 (+8.9%) | 2026-12-28 |
| 13 | spread | `old_strong` | 3 of the 5 original signals | 4-1 (+52.5%) | +2.6u | 3-5 (-29.2%) | 1-2 (-35.2%) | 1-0 (+90.9%) | 2026-12-03 |
| 14 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 3-1 (+53.3%) | +2.1u | 10-19 (-7.4%) | 4-1 (+63.3%) | 3-1 (+52.2%) | 2026-12-27 |
| 15 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 6-0 (+29.6%) | +1.8u | 64-13 (+10.6%) | 6-2 (+2.2%) | 6-1 (+10.8%) | 2026-12-27 |
| 16 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 3-12 (+10.3%) | +1.5u | 0-0 | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 17 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 5-3 (+18.2%) | +1.5u | 0-0 | 1-1 (-6.5%) | 0-0 | 2026-11-21 |
| 18 | spread | `with_public_50_59` | 50-59% of tickets on this side | 5-3 (+17.5%) | +1.4u | 26-19 (+11.2%) | 6-0 (+88.9%) | 3-1 (+39.3%) | 2026-12-27 |
| 19 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 2-1 (+39.3%) | +1.2u | 5-9 (+0.3%) | 2-1 (+40.7%) | 2-1 (+39.3%) | 2026-12-27 |
| 20 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 9-7 (+5.7%) | +0.9u | 0-0 | 1-2 (-35.2%) | 1-0 (+90.9%) | 2026-11-21 |
| 21 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 5-1 (+15.0%) | +0.9u | 32-19 (+14.3%) | 5-2 (+3.7%) | 5-1 (+16.6%) | 2026-12-27 |
| 22 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-0 (+92.6%) | +0.9u | 6-9 (-23.5%) | 1-2 (-35.2%) | 0-1 (-100.0%) | 2026-12-27 |
| 23 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-0 (+92.6%) | +0.9u | 10-15 (-23.8%) | 1-2 (-35.2%) | 0-1 (-100.0%) | 2026-12-27 |
| 24 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 10-9 (-1.2%) | 4-2 (+29.4%) | 2-0 (+91.8%) | 2026-12-27 |
| 25 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-0 (+87.7%) | +0.9u | 3-4 (-18.1%) | 1-1 (-2.9%) | 1-0 (+90.9%) | 2026-12-27 |
| 26 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-0 (+87.7%) | +0.9u | 5-7 (-21.8%) | 1-1 (-2.9%) | 1-0 (+90.9%) | 2026-12-27 |
| 27 | total | `with_public_60_64` | 60-64% of tickets on this side | 3-2 (+15.4%) | +0.8u | 13-9 (+12.9%) | 3-2 (+13.8%) | 2-1 (+28.7%) | 2026-12-27 |
| 28 | spread | `fade_public_65` | 65%+ of tickets on the other side | 2-1 (+24.3%) | +0.7u | 10-16 (-27.8%) | 4-2 (+29.4%) | 2-0 (+91.8%) | 2026-12-13 |
| 29 | total | `public_65` | 65%+ of tickets on this side | 2-1 (+23.7%) | +0.7u | 33-17 (+26.8%) | 2-1 (+26.0%) | 2-1 (+29.3%) | 2026-12-27 |
| 30 | total | `with_public_65_74` | 65-74% of tickets on this side | 2-1 (+23.7%) | +0.7u | 16-8 (+28.1%) | 1-1 (-6.5%) | 1-1 (-2.4%) | 2026-12-27 |
| 31 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-1 (+9.0%) | +0.2u | 4-6 (+19.0%) | 2-1 (+40.7%) | 1-1 (+5.0%) | 2026-12-27 |
| 32 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-1 (+9.0%) | +0.2u | 7-16 (-9.0%) | 2-1 (+42.7%) | 1-1 (+5.0%) | 2026-12-27 |
| 33 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 9-17 (-2.9%) | +2.6u | 0-0 | 2-1 (+42.7%) | 1-1 (+5.0%) | 2026-11-21 |
| 34 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-1 (-1.9%) | -0.0u | 10-12 (-12.4%) | 1-3 (-50.0%) | 1-1 (-6.9%) | 2026-12-27 |
| 35 | total | `with_public_50_59` | 50-59% of tickets on this side | 2-2 (-3.2%) | -0.1u | 16-16 (-4.5%) | 5-2 (+36.6%) | 2-2 (-5.8%) | 2026-12-27 |
| 36 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 2-2 (-3.3%) | -0.1u | 16-16 (-4.9%) | 2-5 (-45.8%) | 2-2 (-3.7%) | 2026-12-27 |
| 37 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 1-1 (-2.4%) | -0.1u | 1-1 (-2.8%) | 2-0 (+93.5%) | 1-0 (+90.9%) | 2026-12-27 |
| 38 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 12-6 (+45.9%) | 2-2 (-8.6%) | 0-0 | 2026-12-27 |
| 39 | spread | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 1-0 (+83.3%) | 0-0 | 2026-12-27 |
| 40 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 1-0 (+83.3%) | 0-0 | 2026-12-27 |
| 41 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 16-7 (+33.3%) | 1-0 (+90.9%) | 1-0 (+92.6%) | 2026-12-27 |
| 42 | total | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 17-9 (+25.5%) | 1-0 (+90.9%) | 1-0 (+92.6%) | 2026-12-27 |
| 43 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 3-0 (+74.6%) | 1-0 (+60.2%) | 0-0 | 2026-12-27 |
| 44 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 3-4 (+32.9%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 4-2 (+28.7%) | 0-0 | 0-0 | 2026-12-27 |
| 46 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 2-1 (+32.9%) | 1-1 (-2.9%) | 0-0 | 2026-12-27 |
| 47 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 2-1 (+28.4%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 1-2 (-34.6%) | 0-0 | 0-0 | 2026-12-27 |
| 54 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 1-2 (-40.0%) | 1-1 (-20.6%) | 0-0 | 2026-12-27 |
| 55 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 1-4 (-61.8%) | 0-0 | 0-0 | 2026-12-27 |
| 56 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 0-3 (-100.0%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 57 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 7-16 (-41.9%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 58 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 1-8 (-79.8%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 59 | moneyline | `public_65` | 65%+ of tickets on this side | 7-3 (-8.7%) | -0.9u | 76-21 (+8.6%) | 7-3 (-2.2%) | 7-3 (-8.2%) | 2026-12-27 |
| 60 | moneyline | `public_75` | 75%+ of tickets on this side | 7-3 (-8.7%) | -0.9u | 73-21 (+6.4%) | 7-3 (-4.0%) | 7-3 (-8.2%) | 2026-12-27 |
| 61 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 1-1 (-28.7%) | -0.6u | 1-1 (+0.0%) | 0-2 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 62 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 2-3 (-21.7%) | -1.1u | 9-13 (-21.1%) | 2-3 (-22.6%) | 1-2 (-37.9%) | 2026-12-27 |
| 63 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 1-2 (-34.9%) | -1.1u | 8-16 (-36.1%) | 1-1 (-4.5%) | 1-1 (-4.5%) | 2026-12-27 |
| 64 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 1-2 (-35.8%) | -1.1u | 33-27 (+4.3%) | 2-4 (-34.9%) | 3-2 (+12.6%) | 2026-12-27 |
| 65 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 1-2 (-35.8%) | -1.1u | 26-21 (+4.5%) | 2-4 (-34.9%) | 3-1 (+40.8%) | 2026-12-27 |
| 66 | spread | `public_65` | 65%+ of tickets on this side | 0-1 (-100.0%) | -1.0u | 17-11 (+15.6%) | 2-4 (-36.9%) | 0-2 (-100.0%) | 2026-12-27 |
| 67 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-1 (-100.0%) | -1.0u | 4-3 (+10.3%) | 0-3 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 68 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-1 (-100.0%) | -1.0u | 9-10 (-9.3%) | 2-4 (-36.9%) | 0-2 (-100.0%) | 2026-12-27 |
| 69 | moneyline | `old_strong` | 3 of the 5 original signals | 4-7 (-18.9%) | -2.1u | 3-5 (+16.2%) | 2-1 (+42.7%) | 2-1 (+39.3%) | 2026-12-03 |
| 70 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 7-9 (-17.1%) | -2.7u | 0-0 | 1-2 (-35.2%) | 0-0 | 2026-11-21 |
| 71 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 3-5 (-27.9%) | -2.2u | 19-26 (-19.2%) | 0-6 (-100.0%) | 1-3 (-54.2%) | 2026-12-27 |
| 72 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 2-4 (-35.8%) | -2.1u | 30-34 (-10.2%) | 2-3 (-23.3%) | 2-1 (+29.3%) | 2026-12-27 |
| 73 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 1-3 (-51.9%) | -2.1u | 23-29 (-15.8%) | 1-3 (-51.8%) | 1-1 (-3.7%) | 2026-12-27 |
| 74 | total | `consensus_gap` | FanDuel better than the other books | 7-10 (-21.5%) | -3.7u | 0-0 | 1-8 (-78.8%) | 2-0 (+86.9%) | 2026-11-21 |
| 75 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 1-3 (-66.2%) | -2.6u | 9-8 (-12.5%) | 1-2 (-52.5%) | 1-2 (-52.5%) | 2026-12-27 |
| 76 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-3 (-100.0%) | -3.0u | 16-14 (+1.9%) | 5-3 (+19.5%) | 2-3 (-23.3%) | 2026-12-27 |
| 77 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-3 (-100.0%) | -3.0u | 3-14 (-66.8%) | 0-3 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 78 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-4 (-100.0%) | -4.0u | 9-20 (-40.9%) | 1-5 (-68.8%) | 0-2 (-100.0%) | 2026-12-27 |
| 79 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-6 (-100.0%) | -6.0u | 13-64 (-33.7%) | 2-6 (-40.0%) | 1-6 (-70.3%) | 2026-12-27 |
| 80 | total | `fade_public_65` | 65%+ of tickets on the other side | 3-12 (-61.3%) | -9.2u | 15-23 (-24.5%) | 1-2 (-36.4%) | 1-2 (-36.4%) | 2026-12-13 |
| 81 | total | `old_strong` | 3 of the 5 original signals | 0-8 (-100.0%) | -8.0u | 5-8 (-25.6%) | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-12-03 |
| 82 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 3-19 (-73.9%) | -14.2u | 0-0 | 1-2 (-38.9%) | 0-2 (-100.0%) | 2026-11-21 |
| 83 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 1-16 (-89.0%) | -15.1u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |

## BENCH (17)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 84 | moneyline | `follow_move` | FanDuel moved this way | 72-40 (-0.3%) | +2.8u | 0-0 | 8-3 (+14.4%) | 9-2 (+24.4%) | 2026-11-21 |
| 85 | total | `money_level` | majority of the money | 60-56 (-1.2%) | -2.9u | 0-0 | 5-6 (-12.8%) | 3-7 (-42.1%) | 2026-11-21 |
| 86 | spread | `money_delta` | big money swing this way | 25-23 (-0.9%) | -2.9u | 0-0 | 3-6 (-35.4%) | 4-3 (+10.4%) | 2026-11-21 |
| 87 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 29-26 (-1.8%) | +0.6u | 0-0 | 3-4 (-19.3%) | 3-2 (+11.8%) | 2026-11-21 |
| 88 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 9-21 (-4.3%) | +4.3u | 0-0 | 2-1 (+42.7%) | 2-1 (+39.3%) | 2026-11-21 |
| 89 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 14-16 (-10.1%) | -4.6u | 0-0 | 1-3 (-50.0%) | 1-1 (-6.9%) | 2026-11-21 |
| 90 | moneyline | `consensus_gap` | FanDuel better than the other books | 30-32 (-10.6%) | -2.2u | 0-0 | 2-9 (-64.7%) | 2-4 (-49.8%) | 2026-11-21 |
| 91 | moneyline | `money_delta` | big money swing this way | 12-30 (-14.7%) | -5.4u | 0-0 | 3-3 (+5.4%) | 3-3 (+4.8%) | 2026-11-21 |
| 92 | total | `pin_value` | FanDuel's number better than Pinnacle's | 23-29 (-16.0%) | -4.7u | 0-0 | 4-4 (-5.3%) | 3-4 (-18.4%) | 2026-11-21 |
| 93 | total | `money_moving` | money shifting this way | 51-64 (-15.4%) | -10.4u | 0-0 | 5-6 (-12.8%) | 4-6 (-23.0%) | 2026-11-21 |
| 94 | total | `sharp_gap` | money % above ticket % | 51-64 (-15.4%) | -10.4u | 0-0 | 5-6 (-12.8%) | 4-6 (-23.0%) | 2026-11-21 |
| 95 | total | `pin_move` | Pinnacle moved this way | 34-45 (-17.5%) | -8.5u | 0-0 | 3-4 (-16.6%) | 3-4 (-17.8%) | 2026-11-21 |
| 96 | total | `follow_move` | FanDuel moved this way | 42-59 (-20.3%) | -10.3u | 0-0 | 3-7 (-40.9%) | 3-6 (-36.2%) | 2026-11-21 |
| 97 | moneyline | `sharp_gap` | money % above ticket % | 35-75 (-23.1%) | -2.1u | 0-0 | 4-7 (-21.0%) | 5-5 (-1.9%) | 2026-11-21 |
| 98 | total | `money_delta` | big money swing this way | 17-29 (-29.1%) | -6.5u | 0-0 | 3-6 (-35.6%) | 3-4 (-18.6%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 39-72 (-24.2%) | -2.1u | 0-0 | 4-7 (-21.0%) | 5-5 (-1.9%) | 2026-11-21 |
| 100 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 8-24 (-37.6%) | -5.2u | 16-59 (-25.0%) | 3-7 (-30.2%) | 3-7 (-35.2%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 2-2 (-3.2%) | 16-16 (-4.5%) | 16-16 (-4.5%) | 16-16 (-4.9%) |
| total | 60-64% | 3-2 (+15.4%) | 13-9 (+12.9%) | 13-9 (+12.9%) | 9-13 (-21.1%) |
| total | 65-74% | 2-1 (+23.7%) | 16-8 (+28.1%) | 16-8 (+28.1%) | 8-16 (-36.1%) |
| total | 75-84% | 0-0 | 16-7 (+33.3%) | 16-7 (+33.3%) | 7-16 (-41.9%) |
| total | 85-100% | 0-0 | 1-2 (-34.6%) | 1-2 (-34.6%) | 2-1 (+28.4%) |
| spread | 50-59% | 5-3 (+17.5%) | 26-19 (+11.2%) | 26-19 (+11.2%) | 19-26 (-19.2%) |
| spread | 60-64% | 0-3 (-100.0%) | 16-14 (+1.9%) | 16-14 (+1.9%) | 14-16 (-11.3%) |
| spread | 65-74% | 0-1 (-100.0%) | 9-10 (-9.3%) | 9-10 (-9.3%) | 10-9 (-1.2%) |
| spread | 75-84% | 0-0 | 8-1 (+68.1%) | 8-1 (+68.1%) | 1-8 (-79.8%) |
| spread | 85-100% | 0-0 | 0-0 | 0-0 | 0-0 |
| moneyline | 50-59% | 1-1 (-28.7%) | 1-1 (+0.0%) | 1-1 (+0.0%) | 1-1 (-2.8%) |
| moneyline | 60-64% | 0-0 | 1-2 (-40.0%) | 1-2 (-40.0%) | 2-1 (+32.9%) |
| moneyline | 65-74% | 0-0 | 3-0 (+74.6%) | 3-0 (+74.6%) | 0-3 (-100.0%) |
| moneyline | 75-84% | 1-3 (-66.2%) | 9-8 (-12.5%) | 9-8 (-12.5%) | 8-9 (+6.9%) |
| moneyline | 85-100% | 6-0 (+29.6%) | 64-13 (+10.6%) | 64-13 (+10.6%) | 13-64 (-33.7%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes ML +320 | `pin_move` 43-24 (+11.6%) | rlm_ratio, justin_quiet_money, justin_quiet_money+pin, pin_holding, justin_fade+line+pin, justin_fade+line, rlm_quiet, pin_holding+good_number, justin_fade+line+pin+limit, old_strong, fade_public_85_100, follow_move, pin_rlm, consensus_gap, sharp_gap, money_moving, fade_public_65 | yes |
| LEAD | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons ML +138 | `pin_move` 43-24 (+11.6%) | fade_public_75_84, justin_quiet_money, justin_quiet_money+pin, justin_fade+line+pin, justin_fade+line, rlm_quiet, old_strong, follow_move, sharp_gap, money_moving, fade_public_65 | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers ML +110 | `pin_move` 43-24 (+11.6%) | rlm_ratio, justin_quiet_money, justin_quiet_money+pin, pin_holding, justin_fade+line+pin, justin_fade+line, rlm_quiet, old_strong, fade_public_85_100, follow_move, pin_rlm, sharp_gap, money_moving, fade_public_65 | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Memphis Tigers ML -465 | `pin_move` 43-24 (+11.6%) | money_level, with_public_85_100, pin_holding, public_65, public_75, follow_move | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs +11.5 (-114) | `consensus_gap` 24-15 (+14.8%) | fade_public_50_59, pin_value | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats +10.5 (-120) | `consensus_gap` 24-15 (+14.8%) | fade_public_50_59 | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | LSU Tigers -6.5 (-120) | `consensus_gap` 24-15 (+14.8%) | money_level, sharp_gap, money_moving, with_public_60_64 | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs -17.5 (-108) | `follow_move` 54-40 (+9.3%) | fade_public_50_59, money_delta | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers +2.5 (-115) | `follow_move` 54-40 (+9.3%) | pin_move, old_strong, rlm_quiet, fade_public_65_74, justin_fade+line+pin, justin_fade+line, fade_public_65, pin_holding, pin_holding+good_number | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Memphis Tigers -11.5 (-106) | `follow_move` 54-40 (+9.3%) | money_level, pin_move, sharp_gap, money_moving, with_public_50_59, pin_holding | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones +6.5 (-100) | `follow_move` 54-40 (+9.3%) | fade_public_60_64, rlm_quiet, justin_fade+line, money_delta | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish -10.5 (-100) | `money_level` 63-49 (+7.3%) | sharp_gap, money_moving, fade_public_50_59, money_delta | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | BYU Cougars +17.5 (-112) | `money_level` 63-49 (+7.3%) | sharp_gap, money_moving, with_public_50_59 | yes |
| LEAD | 2027-01-02T01:00 | TEX@WF | Texas Longhorns -3.5 (-105) | `money_level` 63-49 (+7.3%) | sharp_gap, money_moving, fade_public_65_74, fade_public_65, money_delta | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners -2.5 (-105) | `money_level` 63-49 (+7.3%) | sharp_gap, money_moving, public_65, with_public_65_74 | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison -10.5 (-100) | `money_level` 63-49 (+7.3%) | pin_move, sharp_gap, money_moving, with_public_50_59, pin_holding, pin_holding+good_number | yes |
| COOLING | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish ML -420 | `money_level` 82-31 (+3.0%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs ML -1100 | `money_level` 82-31 (+3.0%) | with_public_85_100, public_65, public_75, follow_move | yes |
| COOLING | 2027-01-02T01:00 | TEX@WF | Texas Longhorns ML -166 | `money_level` 82-31 (+3.0%) | public_65, public_75, with_public_75_84, consensus_gap | yes |
| COOLING | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners ML -132 | `money_level` 82-31 (+3.0%) | with_public_85_100, public_65, public_75, consensus_gap | yes |
| COOLING | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats ML +285 | `money_level` 82-31 (+3.0%) | rlm_ratio, justin_quiet_money, fade_public_85_100, follow_move, money_delta, sharp_gap, money_moving, fade_public_65 | yes |
| COOLING | 2027-01-03T00:30 | ISU@LSU | LSU Tigers ML -260 | `money_level` 82-31 (+3.0%) | with_public_85_100, public_65, public_75, follow_move, consensus_gap | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Over 43.5 (-110) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | with_public_60_64, pin_value | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Under 54.5 (-110) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | with_public_50_59, pin_holding, pin_move, follow_move | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison ML -365 | `with_public_85_100` 6-0 (+29.6%) | public_65, public_75, consensus_gap | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes +10.5 (-120) | `with_public_50_59` 5-3 (+17.5%) | - | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | Over 49.5 (-116) | `with_public_60_64` 3-2 (+15.4%) | money_level, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Over 44.5 (-104) | `public_65` 2-1 (+23.7%) | with_public_65_74, money_level, money_moving, sharp_gap, pin_move, follow_move | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Over 38.5 (-106) | `public_65` 2-1 (+23.7%) | public_75, with_public_85_100, pin_holding, pin_holding+good_number, money_level, pin_move, follow_move | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | Over 43.5 (-112) | `public_65` 2-1 (+23.7%) | with_public_65_74, consensus_gap, money_level, pin_value, money_moving, sharp_gap | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Over 54.5 (-110) | `fade_public_50_59` 2-2 (-3.3%) | money_level, pin_value, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Under 38.5 (-114) | `fade_public_85_100` 0-0 | fade_public_65, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | Under 49.5 (-104) | `fade_public_60_64` 2-3 (-21.7%) | - | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Under 43.5 (-110) | `fade_public_60_64` 2-3 (-21.7%) | pin_holding, justin_quiet_money+pin, justin_quiet_money, old_strong, rlm_ratio, pin_rlm, money_level, money_moving, sharp_gap, pin_move, follow_move, money_delta | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Under 44.5 (-116) | `fade_public_65_74` 1-2 (-34.9%) | fade_public_65, pin_value, money_delta | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | Under 43.5 (-108) | `fade_public_65_74` 1-2 (-34.9%) | pin_holding, fade_public_65, pin_move | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons +3.5 (-115) | `public_65` 0-1 (-100.0%) | with_public_65_74 | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | BYU Cougars ML +680 | `fade_public_85_100` 0-6 (-100.0%) | consensus_gap, sharp_gap, money_moving, fade_public_65 | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs ML +350 | `fade_public_85_100` 0-6 (-100.0%) | consensus_gap, money_delta, sharp_gap, money_moving, fade_public_65 | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones ML +210 | `fade_public_85_100` 0-6 (-100.0%) | money_delta, sharp_gap, money_moving, fade_public_65 | yes |
| BENCH | 2027-01-03T00:30 | ISU@LSU | Over 52.5 (-114) | `money_level` 60-56 (-1.2%) | money_moving, sharp_gap, follow_move |  |

## What the search added this run

No search this run (trial slots or weekly quota full).
