# NCAAF methods, ranked

Generated 2026-12-31 23:14 UTC by `methods.py` from 114 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

100 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (10)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `pin_move` | Pinnacle moved this way | 43-23 (+13.3%) | +4.1u | 0-0 | 4-3 (-17.9%) | 6-1 (+30.0%) | 2026-11-21 |
| 2 | spread | `consensus_gap` | FanDuel better than the other books | 24-15 (+14.8%) | +6.1u | 0-0 | 4-3 (+6.7%) | 2-0 (+84.7%) | 2026-11-21 |
| 3 | spread | `money_level` | majority of the money | 62-48 (+7.6%) | +0.8u | 0-0 | 4-5 (-15.0%) | 4-5 (-15.8%) | 2026-11-21 |
| 4 | spread | `follow_move` | FanDuel moved this way | 52-40 (+7.6%) | +2.6u | 0-0 | 2-5 (-44.2%) | 3-3 (-5.9%) | 2026-11-21 |
| 5 | spread | `pin_move` | Pinnacle moved this way | 44-36 (+4.3%) | +2.7u | 0-0 | 1-5 (-67.5%) | 3-3 (-6.1%) | 2026-11-21 |
| 6 | spread | `sharp_gap` | money % above ticket % | 61-52 (+2.8%) | +2.7u | 0-0 | 4-5 (-15.0%) | 5-3 (+18.3%) | 2026-11-21 |
| 7 | spread | `money_moving` | money shifting this way | 61-52 (+2.8%) | +2.7u | 0-0 | 4-5 (-15.0%) | 5-3 (+18.3%) | 2026-11-21 |
| 8 | moneyline | `money_level` | majority of the money | 80-31 (+2.2%) | -2.2u COOLING | 0-0 | 6-3 (-6.3%) | 7-2 (+12.9%) | 2026-11-21 |
| 9 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 12-18 (+3.4%) | +3.9u | 0-0 | 3-0 (+107.4%) | 2-0 (+109.0%) | 2026-11-21 |
| 10 | moneyline | `follow_move` | FanDuel moved this way | 71-39 (+0.2%) | +4.7u | 0-0 | 7-2 (+18.2%) | 8-1 (+36.2%) | 2026-11-21 |

## TRIAL (70)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 11 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 3-0 (+132.7%) | +4.0u | 8-9 (+6.9%) | 2-0 (+114.0%) | 2-0 (+120.0%) | 2026-12-27 |
| 12 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 3-0 (+104.4%) | +3.1u | 10-19 (-7.4%) | 3-0 (+107.4%) | 3-0 (+103.0%) | 2026-12-27 |
| 13 | total | `mined_bigger_bets_other_side` | ticket % 10+ points above money %; Pinnacle at its highest limit | 4-1 (+53.3%) | +2.7u | 27-13 (+29.7%) | 5-2 (+37.4%) | 4-2 (+27.1%) | 2026-12-28 |
| 14 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 2-0 (+109.0%) | +2.2u | 5-9 (+0.3%) | 2-0 (+111.0%) | 2-0 (+109.0%) | 2026-12-27 |
| 15 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 2-0 (+91.8%) | +1.8u | 14-16 (-11.3%) | 2-4 (-34.3%) | 2-1 (+29.8%) | 2026-12-27 |
| 16 | spread | `old_strong` | 3 of the 5 original signals | 3-1 (+43.7%) | +1.8u | 3-5 (-29.2%) | 1-1 (-2.9%) | 0-0 | 2026-12-03 |
| 17 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 3-12 (+10.3%) | +1.5u | 0-0 | 0-3 (-100.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 18 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 5-3 (+18.2%) | +1.5u | 0-0 | 1-0 (+87.0%) | 0-0 | 2026-11-21 |
| 19 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 5-0 (+23.3%) | +1.2u | 64-13 (+10.6%) | 5-2 (-7.2%) | 5-1 (+2.8%) | 2026-12-27 |
| 20 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-0 (+118.0%) | +1.2u | 4-6 (+19.0%) | 2-0 (+111.0%) | 1-0 (+110.0%) | 2026-12-27 |
| 21 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-0 (+118.0%) | +1.2u | 7-16 (-9.0%) | 2-0 (+114.0%) | 1-0 (+110.0%) | 2026-12-27 |
| 22 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 5-1 (+15.0%) | +0.9u | 32-19 (+14.3%) | 5-2 (+3.7%) | 5-1 (+16.6%) | 2026-12-27 |
| 23 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-0 (+92.6%) | +0.9u | 6-9 (-23.5%) | 1-1 (-2.9%) | 0-1 (-100.0%) | 2026-12-27 |
| 24 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-0 (+92.6%) | +0.9u | 10-15 (-23.8%) | 1-1 (-2.9%) | 0-1 (-100.0%) | 2026-12-27 |
| 25 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 10-9 (-1.2%) | 4-0 (+94.0%) | 2-0 (+91.8%) | 2026-12-27 |
| 26 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 2-1 (+29.0%) | +0.9u | 16-16 (-4.9%) | 2-4 (-36.7%) | 2-1 (+28.4%) | 2026-12-27 |
| 27 | total | `with_public_60_64` | 60-64% of tickets on this side | 3-2 (+15.4%) | +0.8u | 13-9 (+12.9%) | 2-2 (-4.5%) | 2-1 (+28.7%) | 2026-12-27 |
| 28 | spread | `fade_public_65` | 65%+ of tickets on the other side | 2-1 (+24.3%) | +0.7u | 10-16 (-27.8%) | 4-0 (+94.0%) | 2-0 (+91.8%) | 2026-12-13 |
| 29 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 9-16 (+1.0%) | +2.6u | 0-0 | 2-0 (+114.0%) | 1-0 (+110.0%) | 2026-11-21 |
| 30 | spread | `with_public_50_59` | 50-59% of tickets on this side | 4-3 (+7.6%) | +0.5u | 26-19 (+11.2%) | 5-0 (+88.6%) | 3-1 (+39.3%) | 2026-12-27 |
| 31 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 9-20 (-1.0%) | +4.3u | 0-0 | 2-0 (+114.0%) | 2-0 (+109.0%) | 2026-11-21 |
| 32 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 8-7 (+0.2%) | +0.0u | 0-0 | 1-1 (-2.9%) | 0-0 | 2026-11-21 |
| 33 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-1 (-1.9%) | -0.0u | 10-12 (-12.4%) | 1-2 (-33.3%) | 1-1 (-6.9%) | 2026-12-27 |
| 34 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 1-1 (-2.4%) | -0.1u | 1-1 (-2.8%) | 1-0 (+92.6%) | 1-0 (+90.9%) | 2026-12-27 |
| 35 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 1-1 (-2.4%) | -0.1u | 8-16 (-36.1%) | 1-1 (-4.5%) | 1-1 (-4.5%) | 2026-12-27 |
| 36 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 12-6 (+45.9%) | 2-2 (-8.6%) | 0-0 | 2026-12-27 |
| 37 | spread | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 0-0 | 0-0 | 2026-12-27 |
| 39 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 16-7 (+33.3%) | 0-0 | 0-0 | 2026-12-27 |
| 40 | total | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 17-9 (+25.5%) | 0-0 | 0-0 | 2026-12-27 |
| 41 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 3-0 (+74.6%) | 0-0 | 0-0 | 2026-12-27 |
| 42 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 3-4 (+32.9%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 4-2 (+28.7%) | 0-0 | 0-0 | 2026-12-27 |
| 44 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 2-1 (+32.9%) | 1-0 (+94.3%) | 0-0 | 2026-12-27 |
| 45 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 2-1 (+28.4%) | 0-0 | 0-0 | 2026-12-27 |
| 51 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 3-4 (-18.1%) | 1-0 (+94.3%) | 0-0 | 2026-12-27 |
| 52 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 1-2 (-34.6%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 1-2 (-40.0%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 54 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 5-7 (-21.8%) | 1-0 (+94.3%) | 0-0 | 2026-12-27 |
| 55 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 1-4 (-61.8%) | 0-0 | 0-0 | 2026-12-27 |
| 56 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 0-3 (-100.0%) | 0-0 | 0-0 | 2026-12-27 |
| 57 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 7-16 (-41.9%) | 0-0 | 0-0 | 2026-12-27 |
| 58 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 1-8 (-79.8%) | 0-0 | 0-0 | 2026-12-27 |
| 59 | total | `public_65` | 65%+ of tickets on this side | 1-1 (-8.3%) | -0.2u | 33-17 (+26.8%) | 1-1 (-6.5%) | 1-1 (-2.4%) | 2026-12-27 |
| 60 | total | `with_public_65_74` | 65-74% of tickets on this side | 1-1 (-8.3%) | -0.2u | 16-8 (+28.1%) | 1-1 (-6.5%) | 1-1 (-2.4%) | 2026-12-27 |
| 61 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 1-1 (-28.7%) | -0.6u | 1-1 (+0.0%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 62 | moneyline | `old_strong` | 3 of the 5 original signals | 4-6 (-10.8%) | -1.1u | 3-5 (+16.2%) | 2-0 (+114.0%) | 2-0 (+109.0%) | 2026-12-03 |
| 63 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 2-3 (-21.7%) | -1.1u | 9-13 (-21.1%) | 2-2 (-3.2%) | 1-2 (-37.9%) | 2026-12-27 |
| 64 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 3-4 (-17.6%) | -1.2u | 19-26 (-19.2%) | 0-5 (-100.0%) | 1-3 (-54.2%) | 2026-12-27 |
| 65 | total | `with_public_50_59` | 50-59% of tickets on this side | 1-2 (-34.6%) | -1.0u | 16-16 (-4.5%) | 4-2 (+28.2%) | 1-2 (-37.4%) | 2026-12-27 |
| 66 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 1-2 (-35.8%) | -1.1u | 33-27 (+4.3%) | 2-3 (-21.9%) | 3-2 (+12.6%) | 2026-12-27 |
| 67 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 1-2 (-35.8%) | -1.1u | 26-21 (+4.5%) | 2-3 (-21.9%) | 3-1 (+40.8%) | 2026-12-27 |
| 68 | spread | `public_65` | 65%+ of tickets on this side | 0-1 (-100.0%) | -1.0u | 17-11 (+15.6%) | 0-4 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 69 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-1 (-100.0%) | -1.0u | 4-3 (+10.3%) | 0-2 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 70 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-1 (-100.0%) | -1.0u | 9-10 (-9.3%) | 0-4 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 71 | moneyline | `public_65` | 65%+ of tickets on this side | 5-3 (-22.9%) | -1.8u | 76-21 (+8.6%) | 5-3 (-18.8%) | 5-3 (-22.9%) | 2026-12-27 |
| 72 | moneyline | `public_75` | 75%+ of tickets on this side | 5-3 (-22.9%) | -1.8u | 73-21 (+6.4%) | 5-3 (-18.8%) | 5-3 (-22.9%) | 2026-12-27 |
| 73 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 7-9 (-17.1%) | -2.7u | 0-0 | 1-1 (-2.9%) | 0-0 | 2026-11-21 |
| 74 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 2-4 (-35.8%) | -2.1u | 30-34 (-10.2%) | 2-3 (-23.3%) | 2-1 (+29.3%) | 2026-12-27 |
| 75 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 1-3 (-51.9%) | -2.1u | 23-29 (-15.8%) | 1-3 (-51.8%) | 1-1 (-3.7%) | 2026-12-27 |
| 76 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-2 (-100.0%) | -2.0u | 16-14 (+1.9%) | 4-2 (+28.8%) | 1-2 (-36.4%) | 2026-12-27 |
| 77 | total | `consensus_gap` | FanDuel better than the other books | 7-10 (-21.5%) | -3.7u | 0-0 | 0-7 (-100.0%) | 2-0 (+86.9%) | 2026-11-21 |
| 78 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 0-3 (-100.0%) | -3.0u | 9-8 (-12.5%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 79 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-3 (-100.0%) | -3.0u | 9-20 (-40.9%) | 1-4 (-62.6%) | 0-1 (-100.0%) | 2026-12-27 |
| 80 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-3 (-100.0%) | -3.0u | 3-14 (-66.8%) | 0-3 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 81 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-5 (-100.0%) | -5.0u | 13-64 (-33.7%) | 2-5 (-31.4%) | 1-5 (-65.3%) | 2026-12-27 |
| 82 | total | `fade_public_65` | 65%+ of tickets on the other side | 3-11 (-58.5%) | -8.2u | 15-23 (-24.5%) | 1-1 (-4.5%) | 1-1 (-4.5%) | 2026-12-13 |
| 83 | total | `old_strong` | 3 of the 5 original signals | 0-8 (-100.0%) | -8.0u | 5-8 (-25.6%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-03 |
| 84 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 3-18 (-72.6%) | -14.2u | 0-0 | 1-1 (-8.4%) | 0-1 (-100.0%) | 2026-11-21 |
| 85 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 1-16 (-89.0%) | -15.1u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |

## BENCH (15)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 86 | total | `money_level` | majority of the money | 59-55 (-1.1%) | -2.9u | 0-0 | 4-5 (-14.6%) | 2-6 (-51.7%) | 2026-11-21 |
| 87 | spread | `money_delta` | big money swing this way | 24-22 (-0.6%) | -1.1u | 0-0 | 3-4 (-17.0%) | 3-3 (-3.0%) | 2026-11-21 |
| 88 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 29-26 (-1.8%) | +0.6u | 0-0 | 2-4 (-36.4%) | 3-2 (+11.8%) | 2026-11-21 |
| 89 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 14-16 (-10.1%) | -4.6u | 0-0 | 1-2 (-33.3%) | 1-1 (-6.9%) | 2026-11-21 |
| 90 | moneyline | `consensus_gap` | FanDuel better than the other books | 30-32 (-10.6%) | -2.2u | 0-0 | 1-8 (-75.6%) | 0-4 (-100.0%) | 2026-11-21 |
| 91 | moneyline | `money_delta` | big money swing this way | 12-30 (-14.7%) | -5.4u | 0-0 | 3-3 (+5.4%) | 3-3 (+4.8%) | 2026-11-21 |
| 92 | total | `pin_value` | FanDuel's number better than Pinnacle's | 23-28 (-14.3%) | -4.7u | 0-0 | 4-3 (+8.2%) | 3-3 (-4.8%) | 2026-11-21 |
| 93 | total | `pin_move` | Pinnacle moved this way | 34-44 (-16.5%) | -6.6u | 0-0 | 3-3 (-2.8%) | 3-3 (-4.1%) | 2026-11-21 |
| 94 | total | `money_moving` | money shifting this way | 50-63 (-15.5%) | -10.4u | 0-0 | 4-5 (-14.6%) | 3-5 (-27.9%) | 2026-11-21 |
| 95 | total | `sharp_gap` | money % above ticket % | 50-63 (-15.6%) | -10.4u | 0-0 | 4-5 (-14.6%) | 3-5 (-27.9%) | 2026-11-21 |
| 96 | total | `follow_move` | FanDuel moved this way | 42-58 (-19.5%) | -8.4u | 0-0 | 3-5 (-26.1%) | 2-5 (-45.5%) | 2026-11-21 |
| 97 | moneyline | `sharp_gap` | money % above ticket % | 35-73 (-21.6%) | -0.7u | 0-0 | 3-6 (-25.1%) | 4-4 (+4.9%) | 2026-11-21 |
| 98 | total | `money_delta` | big money swing this way | 17-28 (-27.5%) | -6.5u | 0-0 | 3-5 (-27.5%) | 3-3 (-5.0%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 39-70 (-22.8%) | -0.7u | 0-0 | 3-6 (-25.1%) | 4-4 (+4.9%) | 2026-11-21 |
| 100 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 8-22 (-33.4%) | -5.2u | 16-59 (-25.0%) | 3-5 (-12.8%) | 3-5 (-19.0%) | 2026-12-13 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 1-2 (-34.6%) | 16-16 (-4.5%) | 16-16 (-4.5%) | 16-16 (-4.9%) |
| total | 60-64% | 3-2 (+15.4%) | 13-9 (+12.9%) | 13-9 (+12.9%) | 9-13 (-21.1%) |
| total | 65-74% | 1-1 (-8.3%) | 16-8 (+28.1%) | 16-8 (+28.1%) | 8-16 (-36.1%) |
| total | 75-84% | 0-0 | 16-7 (+33.3%) | 16-7 (+33.3%) | 7-16 (-41.9%) |
| total | 85-100% | 0-0 | 1-2 (-34.6%) | 1-2 (-34.6%) | 2-1 (+28.4%) |
| spread | 50-59% | 4-3 (+7.6%) | 26-19 (+11.2%) | 26-19 (+11.2%) | 19-26 (-19.2%) |
| spread | 60-64% | 0-2 (-100.0%) | 16-14 (+1.9%) | 16-14 (+1.9%) | 14-16 (-11.3%) |
| spread | 65-74% | 0-1 (-100.0%) | 9-10 (-9.3%) | 9-10 (-9.3%) | 10-9 (-1.2%) |
| spread | 75-84% | 0-0 | 8-1 (+68.1%) | 8-1 (+68.1%) | 1-8 (-79.8%) |
| spread | 85-100% | 0-0 | 0-0 | 0-0 | 0-0 |
| moneyline | 50-59% | 1-1 (-28.7%) | 1-1 (+0.0%) | 1-1 (+0.0%) | 1-1 (-2.8%) |
| moneyline | 60-64% | 0-0 | 1-2 (-40.0%) | 1-2 (-40.0%) | 2-1 (+32.9%) |
| moneyline | 65-74% | 0-0 | 3-0 (+74.6%) | 3-0 (+74.6%) | 0-3 (-100.0%) |
| moneyline | 75-84% | 0-3 (-100.0%) | 9-8 (-12.5%) | 9-8 (-12.5%) | 8-9 (+6.9%) |
| moneyline | 85-100% | 5-0 (+23.3%) | 64-13 (+10.6%) | 64-13 (+10.6%) | 13-64 (-33.7%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Baylor Bears ML +140 | `pin_move` 43-23 (+13.3%) | rlm_ratio, follow_move, justin_quiet_money, justin_quiet_money+pin, justin_fade+line+pin, justin_fade+line, rlm_quiet, pin_rlm, old_strong, fade_public_85_100, sharp_gap, money_moving, fade_public_65 | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes ML +320 | `pin_move` 43-23 (+13.3%) | rlm_ratio, follow_move, justin_quiet_money, justin_quiet_money+pin, justin_fade+line+pin, justin_fade+line, pin_holding, rlm_quiet, pin_rlm, pin_holding+good_number, justin_fade+line+pin+limit, old_strong, fade_public_85_100, consensus_gap, sharp_gap, money_moving, fade_public_65 | yes |
| LEAD | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons ML +140 | `pin_move` 43-23 (+13.3%) | fade_public_75_84, pin_rlm, sharp_gap, money_moving, fade_public_65 | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers ML +108 | `pin_move` 43-23 (+13.3%) | rlm_ratio, follow_move, justin_quiet_money, justin_quiet_money+pin, pin_holding, rlm_quiet, pin_rlm, old_strong, fade_public_85_100, sharp_gap, money_moving, fade_public_65 | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Memphis Tigers ML -450 | `pin_move` 43-23 (+13.3%) | money_level, follow_move, with_public_85_100, pin_holding, public_65, public_75 | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs +11.5 (-114) | `consensus_gap` 24-15 (+14.8%) | fade_public_50_59, pin_value | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats +10.5 (-120) | `consensus_gap` 24-15 (+14.8%) | fade_public_50_59 | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | LSU Tigers -6.5 (-120) | `consensus_gap` 24-15 (+14.8%) | money_level, sharp_gap, money_moving, public_65, with_public_65_74 | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Missouri Tigers -3.5 (-110) | `money_level` 62-48 (+7.6%) | sharp_gap, money_moving, with_public_60_64 | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish -10.5 (-100) | `money_level` 62-48 (+7.6%) | sharp_gap, money_moving, fade_public_50_59, money_delta | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | BYU Cougars +17.5 (-112) | `money_level` 62-48 (+7.6%) | sharp_gap, money_moving, with_public_50_59 | yes |
| LEAD | 2027-01-02T01:00 | TEX@WF | Texas Longhorns -3.5 (-105) | `money_level` 62-48 (+7.6%) | sharp_gap, money_moving, fade_public_65_74, fade_public_65, money_delta | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners -2.5 (-105) | `money_level` 62-48 (+7.6%) | public_65, with_public_65_74 | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Memphis Tigers -11.5 (-106) | `money_level` 62-48 (+7.6%) | follow_move, pin_move, sharp_gap, money_moving, with_public_50_59, pin_holding | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison -10.5 (-100) | `money_level` 62-48 (+7.6%) | pin_move, sharp_gap, money_moving, with_public_50_59, pin_holding, pin_holding+good_number | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Baylor Bears +3.5 (-110) | `follow_move` 52-40 (+7.6%) | pin_move, fade_public_60_64, old_strong, rlm_quiet, justin_fade+line+pin, justin_fade+line, money_delta | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs -17.5 (-108) | `follow_move` 52-40 (+7.6%) | fade_public_50_59, money_delta | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers +2.5 (-115) | `follow_move` 52-40 (+7.6%) | pin_move, sharp_gap, money_moving, old_strong, pin_rlm, justin_quiet_money+pin, justin_quiet_money, fade_public_65_74, fade_public_65, rlm_quiet, justin_fade+line+pin, justin_fade+line, pin_holding, pin_holding+good_number, rlm_ratio | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones +6.5 (-100) | `follow_move` 52-40 (+7.6%) | fade_public_65_74, fade_public_65, rlm_quiet, justin_fade+line, money_delta | yes |
| COOLING | 2027-01-01T00:30 | BAY@MIZ | Missouri Tigers ML -170 | `money_level` 80-31 (+2.2%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish ML -420 | `money_level` 80-31 (+2.2%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs ML -1050 | `money_level` 80-31 (+2.2%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-02T01:00 | TEX@WF | Texas Longhorns ML -170 | `money_level` 80-31 (+2.2%) | public_65, public_75, with_public_75_84, consensus_gap | yes |
| COOLING | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners ML -130 | `money_level` 80-31 (+2.2%) | with_public_85_100, public_65, public_75, consensus_gap | yes |
| COOLING | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats ML +300 | `money_level` 80-31 (+2.2%) | rlm_ratio, follow_move, justin_quiet_money, fade_public_85_100, money_delta, sharp_gap, money_moving, fade_public_65 | yes |
| COOLING | 2027-01-03T00:30 | ISU@LSU | LSU Tigers ML -260 | `money_level` 80-31 (+2.2%) | follow_move, with_public_85_100, public_65, public_75, consensus_gap | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | BYU Cougars ML +660 | `rlm_ratio` 12-18 (+3.4%) | follow_move, justin_quiet_money, justin_fade+line, rlm_quiet, fade_public_85_100, consensus_gap, sharp_gap, money_moving, fade_public_65 | yes |
| TRIAL | 2027-01-01T00:30 | BAY@MIZ | Under 46.5 (-112) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | fade_public_75_84, fade_public_65, pin_value, pin_move | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Under 44.5 (-116) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | fade_public_65_74, consensus_gap, fade_public_65, pin_value, money_delta | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Over 43.5 (-110) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | with_public_60_64, pin_value | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Under 54.5 (-104) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | with_public_50_59, pin_holding, pin_move, follow_move | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison ML -385 | `with_public_85_100` 5-0 (+23.3%) | public_65, public_75, consensus_gap | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Over 54.5 (-116) | `fade_public_50_59` 2-1 (+29.0%) | consensus_gap, money_level, pin_value, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Under 52.5 (-106) | `fade_public_50_59` 2-1 (+29.0%) | - | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes +10.5 (-120) | `with_public_50_59` 4-3 (+7.6%) | - | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | Under 49.5 (-104) | `fade_public_65_74` 1-1 (-2.4%) | fade_public_65 | yes |
| TRIAL | 2027-01-01T00:30 | BAY@MIZ | Over 46.5 (-108) | `with_public_75_84` 0-0 | public_75, public_65, money_level, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | Over 44.5 (-105) | `with_public_75_84` 0-0 | public_75, public_65, money_level, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Over 38.5 (-106) | `public_75` 0-0 | with_public_85_100, public_65, pin_holding, pin_holding+good_number, money_level, pin_move, follow_move | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Under 38.5 (-114) | `fade_public_85_100` 0-0 | fade_public_65, money_moving, sharp_gap, money_delta | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | Under 44.5 (-115) | `fade_public_75_84` 0-0 | pin_holding, pin_holding+good_number, fade_public_65, pin_value, pin_move | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Over 44.5 (-104) | `public_65` 1-1 (-8.3%) | with_public_65_74, money_level, pin_move, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | Over 49.5 (-116) | `public_65` 1-1 (-8.3%) | with_public_65_74, money_level, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Under 43.5 (-110) | `fade_public_60_64` 2-3 (-21.7%) | pin_holding, justin_quiet_money, justin_quiet_money+pin, old_strong, rlm_ratio, pin_rlm, money_level, pin_move, money_moving, sharp_gap, follow_move, money_delta | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Over 52.5 (-114) | `with_public_50_59` 1-2 (-34.6%) | money_level, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons +3.5 (-115) | `public_65` 0-1 (-100.0%) | with_public_65_74 | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs ML +340 | `fade_public_85_100` 0-5 (-100.0%) | consensus_gap, money_delta, sharp_gap, money_moving, fade_public_65 | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones ML +210 | `fade_public_85_100` 0-5 (-100.0%) | money_delta, sharp_gap, money_moving, fade_public_65 | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
