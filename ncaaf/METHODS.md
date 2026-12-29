# NCAAF methods, ranked

Generated 2026-12-29 18:21 UTC by `methods.py` from 106 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

100 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (7)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | spread | `consensus_gap` | FanDuel better than the other books | 22-13 (+17.4%) | +9.9u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 2 | moneyline | `pin_move` | Pinnacle moved this way | 38-22 (+11.5%) | -2.6u COOLING | 0-0 | 1-0 (+19.2%) | 1-0 (+19.2%) | 2026-11-21 |
| 3 | spread | `follow_move` | FanDuel moved this way | 48-38 (+6.3%) | +4.6u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 4 | spread | `money_level` | majority of the money | 56-46 (+4.8%) | -5.0u COOLING | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 5 | moneyline | `money_level` | majority of the money | 76-28 (+4.3%) | -1.1u COOLING | 0-0 | 1-0 (+19.2%) | 1-0 (+19.2%) | 2026-11-21 |
| 6 | spread | `pin_move` | Pinnacle moved this way | 40-34 (+2.5%) | -3.0u COOLING | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 7 | total | `money_level` | majority of the money | 56-50 (+1.0%) | +5.0u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |

## TRIAL (73)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 8 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 3-12 (+10.3%) | +1.5u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 9 | total | `with_public_60_64` | 60-64% of tickets on this side | 1-0 (+95.2%) | +0.9u | 13-9 (+12.9%) | 0-0 | 0-0 | 2026-12-27 |
| 10 | total | `mined_bigger_bets_other_side` | ticket % 10+ points above money %; Pinnacle at its highest limit | 1-0 (+92.6%) | +0.9u | 27-13 (+29.7%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-12-28 |
| 11 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 1-0 (+92.6%) | +0.9u | 16-16 (-4.9%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-12-27 |
| 12 | spread | `with_public_50_59` | 50-59% of tickets on this side | 1-0 (+90.9%) | +0.9u | 26-19 (+11.2%) | 0-0 | 0-0 | 2026-12-27 |
| 13 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 10-9 (-1.2%) | 1-0 (+90.9%) | 1-0 (+90.9%) | 2026-12-27 |
| 14 | spread | `old_strong` | 3 of the 5 original signals | 2-1 (+27.4%) | +0.8u | 3-5 (-29.2%) | 0-0 | 0-0 | 2026-12-03 |
| 15 | spread | `fade_public_65` | 65%+ of tickets on the other side | 2-1 (+24.3%) | +0.7u | 10-16 (-27.8%) | 1-0 (+90.9%) | 1-0 (+90.9%) | 2026-12-13 |
| 16 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 4-3 (+7.6%) | +0.5u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 17 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 8-7 (+0.2%) | +0.0u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 18 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 1-0 (+42.6%) | +0.4u | 1-1 (+0.0%) | 0-0 | 0-0 | 2026-12-27 |
| 19 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 1-0 (+19.2%) | +0.2u | 32-19 (+14.3%) | 1-0 (+19.2%) | 1-0 (+19.2%) | 2026-12-27 |
| 20 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 1-0 (+19.2%) | +0.2u | 64-13 (+10.6%) | 1-0 (+19.2%) | 1-0 (+19.2%) | 2026-12-27 |
| 21 | moneyline | `public_65` | 65%+ of tickets on this side | 1-0 (+19.2%) | +0.2u | 76-21 (+8.6%) | 1-0 (+19.2%) | 1-0 (+19.2%) | 2026-12-27 |
| 22 | moneyline | `public_75` | 75%+ of tickets on this side | 1-0 (+19.2%) | +0.2u | 73-21 (+6.4%) | 1-0 (+19.2%) | 1-0 (+19.2%) | 2026-12-27 |
| 23 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 8-16 (-3.9%) | +0.4u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 24 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 10-18 (-4.1%) | +1.8u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 25 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 1-1 (-3.7%) | -0.1u | 30-34 (-10.2%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-12-27 |
| 26 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 1-1 (-3.7%) | -0.1u | 23-29 (-15.8%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-12-27 |
| 27 | total | `public_65` | 65%+ of tickets on this side | 0-0 | +0.0u | 33-17 (+26.8%) | 0-0 | 0-0 | 2026-12-27 |
| 28 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 12-6 (+45.9%) | 0-0 | 0-0 | 2026-12-27 |
| 29 | spread | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 0-0 | 0-0 | 2026-12-27 |
| 30 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 0-0 | 0-0 | 2026-12-27 |
| 31 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 16-7 (+33.3%) | 0-0 | 0-0 | 2026-12-27 |
| 32 | total | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 16-8 (+28.1%) | 0-0 | 0-0 | 2026-12-27 |
| 33 | total | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 17-9 (+25.5%) | 0-0 | 0-0 | 2026-12-27 |
| 34 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 3-0 (+74.6%) | 0-0 | 0-0 | 2026-12-27 |
| 35 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 3-4 (+32.9%) | 0-0 | 0-0 | 2026-12-27 |
| 36 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-0 | +0.0u | 33-27 (+4.3%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 37 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 4-6 (+19.0%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 4-2 (+28.7%) | 0-0 | 0-0 | 2026-12-27 |
| 39 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 26-21 (+4.5%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 40 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 8-9 (+6.9%) | 0-0 | 0-0 | 2026-12-27 |
| 41 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 2-1 (+32.9%) | 0-0 | 0-0 | 2026-12-27 |
| 42 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 16-14 (+1.9%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 2-1 (+28.4%) | 0-0 | 0-0 | 2026-12-27 |
| 44 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 4-3 (+10.3%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 5-9 (+0.3%) | 0-0 | 0-0 | 2026-12-27 |
| 51 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-0 | +0.0u | 10-19 (-7.4%) | 0-0 | 0-0 | 2026-12-27 |
| 52 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 7-16 (-9.0%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 3-4 (-18.1%) | 0-0 | 0-0 | 2026-12-27 |
| 54 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 1-2 (-34.6%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 9-8 (-12.5%) | 0-0 | 0-0 | 2026-12-27 |
| 56 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 1-2 (-40.0%) | 0-0 | 0-0 | 2026-12-27 |
| 57 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 10-12 (-12.4%) | 0-0 | 0-0 | 2026-12-27 |
| 58 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 14-16 (-11.3%) | 0-0 | 0-0 | 2026-12-27 |
| 59 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 5-7 (-21.8%) | 0-0 | 0-0 | 2026-12-27 |
| 60 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 6-9 (-23.5%) | 0-0 | 0-0 | 2026-12-27 |
| 61 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 1-4 (-61.8%) | 0-0 | 0-0 | 2026-12-27 |
| 62 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 0-3 (-100.0%) | 0-0 | 0-0 | 2026-12-27 |
| 63 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-0 | +0.0u | 10-15 (-23.8%) | 0-0 | 0-0 | 2026-12-27 |
| 64 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 8-16 (-36.1%) | 0-0 | 0-0 | 2026-12-27 |
| 65 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 7-16 (-41.9%) | 0-0 | 0-0 | 2026-12-27 |
| 66 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 1-8 (-79.8%) | 0-0 | 0-0 | 2026-12-27 |
| 67 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 13-14 (-7.4%) | -2.7u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 68 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 7-20 (-9.1%) | +0.1u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 69 | spread | `public_65` | 65%+ of tickets on this side | 0-1 (-100.0%) | -1.0u | 17-11 (+15.6%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 70 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 1-1 (-2.8%) | 0-0 | 0-0 | 2026-12-27 |
| 71 | total | `with_public_50_59` | 50-59% of tickets on this side | 0-1 (-100.0%) | -1.0u | 16-16 (-4.5%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 72 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-1 (-100.0%) | -1.0u | 9-10 (-9.3%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 73 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 9-13 (-21.1%) | 0-0 | 0-0 | 2026-12-27 |
| 74 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 19-26 (-19.2%) | 0-0 | 0-0 | 2026-12-27 |
| 75 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-1 (-100.0%) | -1.0u | 9-20 (-40.9%) | 0-0 | 0-0 | 2026-12-27 |
| 76 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 13-64 (-33.7%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 77 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-1 (-100.0%) | -1.0u | 3-14 (-66.8%) | 0-0 | 0-0 | 2026-12-27 |
| 78 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 6-9 (-24.4%) | -3.7u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 79 | moneyline | `old_strong` | 3 of the 5 original signals | 2-6 (-40.8%) | -3.3u | 3-5 (+16.2%) | 0-0 | 0-0 | 2026-12-03 |
| 80 | total | `consensus_gap` | FanDuel better than the other books | 6-10 (-28.4%) | -4.5u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 81 | total | `old_strong` | 3 of the 5 original signals | 0-6 (-100.0%) | -6.0u | 5-8 (-25.6%) | 0-0 | 0-0 | 2026-12-03 |
| 82 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 5-18 (-43.5%) | -7.0u | 16-59 (-25.0%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-13 |
| 83 | total | `fade_public_65` | 65%+ of tickets on the other side | 2-10 (-67.9%) | -8.2u | 15-23 (-24.5%) | 0-0 | 0-0 | 2026-12-13 |
| 84 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 3-17 (-71.3%) | -14.2u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 85 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 1-15 (-88.4%) | -14.1u | 0-0 | 0-0 | 0-0 | 2026-11-21 |

## BENCH (15)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 86 | spread | `sharp_gap` | money % above ticket % | 55-50 (-0.3%) | -3.1u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 87 | spread | `money_moving` | money shifting this way | 55-50 (-0.3%) | -3.1u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 88 | moneyline | `follow_move` | FanDuel moved this way | 64-38 (-2.8%) | +2.5u | 0-0 | 1-0 (+19.2%) | 1-0 (+19.2%) | 2026-11-21 |
| 89 | spread | `money_delta` | big money swing this way | 21-20 (-2.8%) | -1.2u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 90 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 27-25 (-3.3%) | +0.5u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 91 | moneyline | `money_delta` | big money swing this way | 11-28 (-13.3%) | +1.6u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 92 | total | `pin_move` | Pinnacle moved this way | 33-39 (-12.2%) | -2.7u | 0-0 | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-11-21 |
| 93 | moneyline | `consensus_gap` | FanDuel better than the other books | 27-30 (-13.6%) | -6.8u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 94 | total | `money_moving` | money shifting this way | 48-57 (-12.7%) | -6.6u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 95 | total | `sharp_gap` | money % above ticket % | 48-57 (-12.8%) | -6.6u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 96 | total | `pin_value` | FanDuel's number better than Pinnacle's | 21-26 (-15.2%) | -4.8u | 0-0 | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-11-21 |
| 97 | total | `follow_move` | FanDuel moved this way | 40-52 (-16.7%) | -6.5u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 98 | moneyline | `sharp_gap` | money % above ticket % | 32-68 (-21.5%) | +0.2u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 99 | total | `money_delta` | big money swing this way | 15-25 (-28.3%) | -6.7u | 0-0 | 0-0 | 0-0 | 2026-11-21 |
| 100 | moneyline | `money_moving` | money shifting this way | 36-65 (-22.7%) | +0.2u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 0-1 (-100.0%) | 16-16 (-4.5%) | 16-16 (-4.5%) | 16-16 (-4.9%) |
| total | 60-64% | 1-0 (+95.2%) | 13-9 (+12.9%) | 13-9 (+12.9%) | 9-13 (-21.1%) |
| total | 65-74% | 0-0 | 16-8 (+28.1%) | 16-8 (+28.1%) | 8-16 (-36.1%) |
| total | 75-84% | 0-0 | 16-7 (+33.3%) | 16-7 (+33.3%) | 7-16 (-41.9%) |
| total | 85-100% | 0-0 | 1-2 (-34.6%) | 1-2 (-34.6%) | 2-1 (+28.4%) |
| spread | 50-59% | 1-0 (+90.9%) | 26-19 (+11.2%) | 26-19 (+11.2%) | 19-26 (-19.2%) |
| spread | 60-64% | 0-0 | 16-14 (+1.9%) | 16-14 (+1.9%) | 14-16 (-11.3%) |
| spread | 65-74% | 0-1 (-100.0%) | 9-10 (-9.3%) | 9-10 (-9.3%) | 10-9 (-1.2%) |
| spread | 75-84% | 0-0 | 8-1 (+68.1%) | 8-1 (+68.1%) | 1-8 (-79.8%) |
| spread | 85-100% | 0-0 | 0-0 | 0-0 | 0-0 |
| moneyline | 50-59% | 1-0 (+42.6%) | 1-1 (+0.0%) | 1-1 (+0.0%) | 1-1 (-2.8%) |
| moneyline | 60-64% | 0-0 | 1-2 (-40.0%) | 1-2 (-40.0%) | 2-1 (+32.9%) |
| moneyline | 65-74% | 0-0 | 3-0 (+74.6%) | 3-0 (+74.6%) | 0-3 (-100.0%) |
| moneyline | 75-84% | 0-0 | 9-8 (-12.5%) | 9-8 (-12.5%) | 8-9 (+6.9%) |
| moneyline | 85-100% | 1-0 (+19.2%) | 64-13 (+10.6%) | 64-13 (+10.6%) | 13-64 (-33.7%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2026-12-29T22:30 | OKST@CLEM | Oklahoma State Cowboys +3.5 (-120) | `consensus_gap` 22-13 (+17.4%) | with_public_50_59, pin_value | yes |
| LEAD | 2026-12-30T16:30 | LOU@AUB | Auburn Tigers -13.5 (-115) | `consensus_gap` 22-13 (+17.4%) | follow_move, money_level, pin_move, pin_holding, pin_holding+good_number, with_public_60_64, sharp_gap, money_moving | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Missouri Tigers -2.5 (-120) | `consensus_gap` 22-13 (+17.4%) | money_level, public_75, with_public_75_84, public_65, pin_value | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish -9.5 (-124) | `consensus_gap` 22-13 (+17.4%) | money_level, fade_public_50_59, sharp_gap, money_moving, money_delta, pin_value | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats +10.5 (-120) | `consensus_gap` 22-13 (+17.4%) | fade_public_60_64 | yes |
| COOLING | 2026-12-29T19:00 | ECU@SC | South Carolina Gamecocks ML -630 | `pin_move` 38-22 (+11.5%) | money_level, pin_holding, with_public_85_100, public_65, public_75, follow_move | yes |
| COOLING | 2026-12-29T22:30 | OKST@CLEM | Clemson Tigers ML -156 | `pin_move` 38-22 (+11.5%) | money_level, pin_holding, public_65, public_75, with_public_75_84, follow_move, consensus_gap | yes |
| COOLING | 2026-12-30T02:00 | HOU@ORE | Oregon Ducks ML -194 | `pin_move` 38-22 (+11.5%) | money_level, pin_holding, with_public_85_100, public_65, public_75, pin_holding+good_number, follow_move, sharp_gap, money_moving | yes |
| COOLING | 2026-12-30T16:30 | LOU@AUB | Auburn Tigers ML -550 | `pin_move` 38-22 (+11.5%) | money_level, pin_holding, with_public_85_100, public_65, public_75, follow_move | yes |
| COOLING | 2026-12-30T20:00 | PSU@UK | Kentucky Wildcats ML -205 | `pin_move` 38-22 (+11.5%) | money_level, pin_holding, with_public_85_100, public_65, public_75, pin_holding+good_number, follow_move | yes |
| COOLING | 2026-12-31T17:00 | FLA@NEB | Nebraska Cornhuskers ML +114 | `pin_move` 38-22 (+11.5%) | pin_holding, rlm_quiet, rlm_ratio, pin_holding+good_number, justin_fade+line+pin, justin_quiet_money+pin, justin_quiet_money, justin_fade+line, pin_rlm, fade_public_85_100, old_strong, fade_public_65, follow_move, money_delta, sharp_gap, money_moving | yes |
| COOLING | 2027-01-01T00:30 | BAY@MIZ | Baylor Bears ML +122 | `pin_move` 38-22 (+11.5%) | rlm_quiet, rlm_ratio, justin_fade+line+pin, justin_quiet_money+pin, justin_quiet_money, justin_fade+line, pin_rlm, fade_public_85_100, old_strong, fade_public_65, follow_move, sharp_gap, money_moving | yes |
| COOLING | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes ML +340 | `pin_move` 38-22 (+11.5%) | pin_value, pin_rlm, fade_public_85_100, fade_public_65, sharp_gap, money_moving | yes |
| COOLING | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons ML +136 | `pin_move` 38-22 (+11.5%) | pin_holding, rlm_quiet, justin_fade+line+pin+limit, justin_fade+line+pin, fade_public_75_84, justin_quiet_money+pin, justin_quiet_money, justin_fade+line, old_strong, fade_public_65, follow_move, sharp_gap, money_moving | yes |
| COOLING | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers ML +116 | `pin_move` 38-22 (+11.5%) | money_level, pin_holding, rlm_ratio, justin_quiet_money+pin, justin_quiet_money, pin_rlm, fade_public_85_100, old_strong, fade_public_65, follow_move, money_delta, sharp_gap, money_moving | yes |
| COOLING | 2027-01-02T20:30 | MEM@LT | Memphis Tigers ML -400 | `pin_move` 38-22 (+11.5%) | money_level, pin_holding, with_public_85_100, public_65, public_75, pin_holding+good_number, follow_move | yes |
| LEAD | 2026-12-29T19:00 | ECU@SC | South Carolina Gamecocks -13.5 (-120) | `follow_move` 48-38 (+6.3%) | money_level, pin_move, with_public_60_64, pin_value | yes |
| LEAD | 2026-12-29T22:30 | OKST@CLEM | Clemson Tigers -3.5 (-100) | `follow_move` 48-38 (+6.3%) | money_level, pin_move, pin_holding, justin_quiet_money+pin, justin_quiet_money, fade_public_50_59, sharp_gap, money_moving, money_delta | yes |
| LEAD | 2026-12-30T20:00 | PSU@UK | Kentucky Wildcats -5.5 (-110) | `follow_move` 48-38 (+6.3%) | money_level, pin_move, pin_holding, pin_holding+good_number, public_65, with_public_65_74, sharp_gap, money_moving, pin_value | yes |
| LEAD | 2026-12-31T19:00 | SMU@UCLA | UCLA Bruins -7.5 (-114) | `follow_move` 48-38 (+6.3%) | money_level, with_public_60_64, sharp_gap, money_moving | yes |
| LEAD | 2026-12-31T20:45 | USC@MISS | Ole Miss Rebels -3.5 (-105) | `follow_move` 48-38 (+6.3%) | money_level, with_public_60_64, sharp_gap, money_moving | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Baylor Bears +2.5 (-100) | `follow_move` 48-38 (+6.3%) | pin_move, old_strong, fade_public_65, pin_rlm, justin_quiet_money+pin, justin_quiet_money, fade_public_75_84, rlm_ratio, sharp_gap, money_moving, money_delta | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes +9.5 (+104) | `follow_move` 48-38 (+6.3%) | pin_move, with_public_50_59 | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs -17.5 (-108) | `follow_move` 48-38 (+6.3%) | rlm_quiet, fade_public_60_64, justin_fade+line | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers +2.5 (-110) | `follow_move` 48-38 (+6.3%) | money_level, pin_move, fade_public_65_74, old_strong, fade_public_65, pin_rlm, pin_holding, pin_holding+good_number, justin_quiet_money+pin, justin_quiet_money, rlm_ratio, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Memphis Tigers -10.5 (-104) | `follow_move` 48-38 (+6.3%) | money_level, pin_move, pin_holding, with_public_60_64, sharp_gap, money_moving | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones +6.5 (-106) | `follow_move` 48-38 (+6.3%) | fade_public_65, rlm_quiet, justin_fade+line, fade_public_75_84, money_delta | yes |
| COOLING | 2026-12-30T02:00 | HOU@ORE | Oregon Ducks -4.5 (-105) | `money_level` 56-46 (+4.8%) | pin_move, pin_holding, pin_holding+good_number, with_public_60_64 | yes |
| COOLING | 2026-12-31T00:30 | MIA@UTAH | Utah Utes +1.5 (-120) | `money_level` 56-46 (+4.8%) | with_public_50_59, sharp_gap, money_moving | yes |
| COOLING | 2026-12-31T17:00 | FLA@NEB | Florida Gators -2.5 (-114) | `money_level` 56-46 (+4.8%) | public_65, with_public_65_74, sharp_gap, money_moving | yes |
| COOLING | 2027-01-01T21:00 | BYU@UGA | BYU Cougars +17.5 (-112) | `money_level` 56-46 (+4.8%) | with_public_60_64, sharp_gap, money_moving | yes |
| COOLING | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons +3.5 (-115) | `money_level` 56-46 (+4.8%) | pin_move, public_75, with_public_75_84, pin_holding, pin_holding+good_number, public_65, pin_value | yes |
| COOLING | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison -10.5 (-100) | `money_level` 56-46 (+4.8%) | pin_move, pin_holding, pin_holding+good_number, with_public_60_64, sharp_gap, money_moving | yes |
| COOLING | 2027-01-03T00:30 | ISU@LSU | LSU Tigers -6.5 (-114) | `money_level` 56-46 (+4.8%) | public_75, with_public_75_84, public_65, sharp_gap, money_moving | yes |
| COOLING | 2026-12-31T00:30 | MIA@UTAH | Utah Utes ML -108 | `money_level` 76-28 (+4.3%) | rlm_ratio, justin_quiet_money, fade_public_50_59, follow_move, money_delta, sharp_gap, money_moving | yes |
| COOLING | 2026-12-31T17:00 | FLA@NEB | Florida Gators ML -137 | `money_level` 76-28 (+4.3%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2026-12-31T19:00 | SMU@UCLA | UCLA Bruins ML -315 | `money_level` 76-28 (+4.3%) | with_public_85_100, public_65, public_75, follow_move | yes |
| COOLING | 2026-12-31T20:45 | USC@MISS | Ole Miss Rebels ML -170 | `money_level` 76-28 (+4.3%) | with_public_50_59, follow_move, sharp_gap, money_moving | yes |
| COOLING | 2027-01-01T00:30 | BAY@MIZ | Missouri Tigers ML -146 | `money_level` 76-28 (+4.3%) | with_public_85_100, public_65, public_75, consensus_gap | yes |
| COOLING | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish ML -450 | `money_level` 76-28 (+4.3%) | with_public_85_100, public_65, public_75, follow_move | yes |
| COOLING | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs ML -1100 | `money_level` 76-28 (+4.3%) | with_public_85_100, public_65, public_75, follow_move | yes |
| COOLING | 2027-01-02T01:00 | TEX@WF | Texas Longhorns ML -164 | `money_level` 76-28 (+4.3%) | public_65, public_75, with_public_75_84, consensus_gap | yes |
| COOLING | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats ML +290 | `money_level` 76-28 (+4.3%) | rlm_ratio, justin_quiet_money, fade_public_85_100, fade_public_65, follow_move, money_delta, sharp_gap, money_moving | yes |
| COOLING | 2027-01-03T00:30 | ISU@LSU | LSU Tigers ML -250 | `money_level` 76-28 (+4.3%) | with_public_85_100, public_65, public_75, follow_move, consensus_gap | yes |
| LEAD | 2026-12-29T19:00 | ECU@SC | Over 47.5 (-105) | `money_level` 56-50 (+1.0%) | with_public_60_64, pin_holding, pin_move, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2026-12-29T22:30 | OKST@CLEM | Under 49.5 (-106) | `money_level` 56-50 (+1.0%) | fade_public_50_59, money_moving, sharp_gap, money_delta | yes |
| LEAD | 2026-12-30T02:00 | HOU@ORE | Over 60.5 (-110) | `money_level` 56-50 (+1.0%) | fade_public_50_59, pin_holding, justin_quiet_money, justin_quiet_money+pin, pin_move, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2026-12-30T16:30 | LOU@AUB | Over 49.5 (-110) | `money_level` 56-50 (+1.0%) | with_public_60_64, money_moving, sharp_gap, pin_value | yes |
| LEAD | 2026-12-30T20:00 | PSU@UK | Over 44.5 (-115) | `money_level` 56-50 (+1.0%) | public_65, with_public_65_74, pin_value | yes |
| LEAD | 2026-12-31T00:30 | MIA@UTAH | Over 61.5 (-105) | `money_level` 56-50 (+1.0%) | fade_public_50_59, justin_quiet_money, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2026-12-31T17:00 | FLA@NEB | Over 47.5 (-105) | `money_level` 56-50 (+1.0%) | with_public_50_59, follow_move | yes |
| LEAD | 2026-12-31T19:00 | SMU@UCLA | Over 48.5 (-110) | `money_level` 56-50 (+1.0%) | with_public_60_64, money_moving, sharp_gap | yes |
| LEAD | 2026-12-31T20:45 | USC@MISS | Over 66.5 (-105) | `money_level` 56-50 (+1.0%) | fade_public_60_64, justin_quiet_money, rlm_ratio, money_moving, sharp_gap, follow_move, money_delta | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Over 42.5 (-110) | `money_level` 56-50 (+1.0%) | public_65, with_public_75_84, public_75, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Over 43.5 (-110) | `money_level` 56-50 (+1.0%) | pin_holding, pin_holding+good_number, public_65, with_public_65_74, pin_move, money_moving, sharp_gap, pin_value | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | Over 50.5 (-106) | `money_level` 56-50 (+1.0%) | with_public_50_59, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2027-01-02T01:00 | TEX@WF | Under 44.5 (-110) | `money_level` 56-50 (+1.0%) | pin_holding, pin_holding+good_number, with_public_50_59, pin_move, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Over 37.5 (-110) | `money_level` 56-50 (+1.0%) | public_65, with_public_75_84, public_75, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Over 55.5 (-114) | `money_level` 56-50 (+1.0%) | fade_public_50_59, money_moving, sharp_gap, pin_value, money_delta | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | Over 44.5 (-110) | `money_level` 56-50 (+1.0%) | public_65, with_public_75_84, public_75, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | Over 52.5 (-114) | `money_level` 56-50 (+1.0%) | fade_public_50_59, justin_quiet_money, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2026-12-30T16:30 | LOU@AUB | Louisville Cardinals ML +400 | `pin_value` 3-12 (+10.3%) | fade_public_85_100, fade_public_65, consensus_gap, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-31T20:45 | USC@MISS | Under 66.5 (-115) | `with_public_60_64` 1-0 (+95.2%) | - | yes |
| TRIAL | 2026-12-29T19:00 | ECU@SC | Under 47.5 (-115) | `mined_bigger_bets_other_side` 1-0 (+92.6%) | fade_public_60_64, pin_value, money_delta | yes |
| TRIAL | 2026-12-29T22:30 | OKST@CLEM | Over 49.5 (-114) | `mined_bigger_bets_other_side` 1-0 (+92.6%) | with_public_50_59, consensus_gap, pin_move, pin_value | yes |
| TRIAL | 2026-12-30T02:00 | HOU@ORE | Under 60.5 (-110) | `mined_bigger_bets_other_side` 1-0 (+92.6%) | with_public_50_59, pin_value | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Over 44.5 (-110) | `mined_bigger_bets_other_side` 1-0 (+92.6%) | fade_public_50_59 | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Under 55.5 (-106) | `mined_bigger_bets_other_side` 1-0 (+92.6%) | pin_holding, with_public_50_59, pin_move, follow_move | yes |
| TRIAL | 2026-12-31T17:00 | FLA@NEB | Under 47.5 (-115) | `fade_public_50_59` 1-0 (+92.6%) | pin_value, money_delta | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | Under 50.5 (-114) | `fade_public_50_59` 1-0 (+92.6%) | consensus_gap | yes |
| TRIAL | 2026-12-30T20:00 | PSU@UK | Penn State Nittany Lions +5.5 (-110) | `fade_public_65_74` 1-0 (+90.9%) | fade_public_65 | yes |
| TRIAL | 2026-12-31T17:00 | FLA@NEB | Nebraska Cornhuskers +2.5 (-106) | `fade_public_65_74` 1-0 (+90.9%) | fade_public_65 | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Texas Longhorns -3.5 (-105) | `fade_public_65` 2-1 (+24.3%) | fade_public_75_84, sharp_gap, money_moving, money_delta | yes |
| TRIAL | 2026-12-31T00:30 | MIA@UTAH | Miami (FL) Hurricanes ML -111 | `with_public_50_59` 1-0 (+42.6%) | - | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners ML -140 | `with_public_85_100` 1-0 (+19.2%) | public_65, public_75, consensus_gap | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison ML -375 | `with_public_85_100` 1-0 (+19.2%) | public_65, public_75, consensus_gap | yes |
| TRIAL | 2026-12-30T16:30 | LOU@AUB | Under 49.5 (-110) | `pin_holding` 1-1 (-3.7%) | justin_fade+line+pin, justin_fade+line, rlm_quiet, fade_public_60_64, old_strong, pin_move, follow_move | yes |
| TRIAL | 2026-12-30T20:00 | PSU@UK | Under 44.5 (-105) | `pin_holding` 1-1 (-3.7%) | justin_fade+line+pin, justin_fade+line, fade_public_65_74, rlm_quiet, justin_quiet_money, justin_quiet_money+pin, old_strong, fade_public_65, pin_move, money_moving, sharp_gap, follow_move, money_delta | yes |
| TRIAL | 2026-12-29T22:30 | OKST@CLEM | Oklahoma State Cowboys ML +130 | `fade_public_75_84` 0-0 | fade_public_65, money_delta, sharp_gap, money_moving | yes |
| TRIAL | 2027-01-01T00:30 | BAY@MIZ | Under 42.5 (-110) | `justin_fade+line+pin` 0-0 | justin_fade+line, fade_public_75_84, rlm_quiet, old_strong, fade_public_65, pin_move, follow_move | yes |
| TRIAL | 2026-12-31T19:00 | SMU@UCLA | Under 48.5 (-110) | `justin_fade+line` 0-0 | rlm_quiet, fade_public_60_64, follow_move, money_delta | yes |
| TRIAL | 2026-12-29T19:00 | ECU@SC | East Carolina Pirates +13.5 (-100) | `fade_public_60_64` 0-0 | money_delta | yes |
| TRIAL | 2026-12-30T02:00 | HOU@ORE | Houston Cougars +4.5 (-115) | `fade_public_60_64` 0-0 | sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T16:30 | LOU@AUB | Louisville Cardinals +13.5 (-105) | `fade_public_60_64` 0-0 | - | yes |
| TRIAL | 2026-12-31T19:00 | SMU@UCLA | SMU Mustangs +7.5 (-106) | `fade_public_60_64` 0-0 | money_delta | yes |
| TRIAL | 2026-12-31T20:45 | USC@MISS | USC Trojans +3.5 (-115) | `fade_public_60_64` 0-0 | - | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs +10.5 (-116) | `fade_public_60_64` 0-0 | pin_value | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Under 43.5 (-110) | `fade_public_65_74` 0-0 | fade_public_65, money_delta | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Under 37.5 (-110) | `fade_public_75_84` 0-0 | fade_public_65 | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | Under 44.5 (-110) | `fade_public_75_84` 0-0 | fade_public_65 | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners -2.5 (-112) | `public_65` 0-1 (-100.0%) | with_public_65_74 | yes |
| TRIAL | 2026-12-31T20:45 | USC@MISS | USC Trojans ML +140 | `fade_public_50_59` 0-1 (-100.0%) | consensus_gap | yes |
| TRIAL | 2026-12-31T00:30 | MIA@UTAH | Under 61.5 (-115) | `with_public_50_59` 0-1 (-100.0%) | - | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Under 52.5 (-106) | `with_public_50_59` 0-1 (-100.0%) | - | yes |
| TRIAL | 2026-12-31T00:30 | MIA@UTAH | Miami (FL) Hurricanes -1.5 (-100) | `fade_public_50_59` 0-1 (-100.0%) | money_delta | yes |
| TRIAL | 2026-12-29T19:00 | ECU@SC | East Carolina Pirates ML +450 | `fade_public_85_100` 0-1 (-100.0%) | fade_public_65, money_delta, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-30T02:00 | HOU@ORE | Houston Cougars ML +160 | `fade_public_85_100` 0-1 (-100.0%) | fade_public_65, consensus_gap | yes |
| TRIAL | 2026-12-30T20:00 | PSU@UK | Penn State Nittany Lions ML +168 | `fade_public_85_100` 0-1 (-100.0%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-31T19:00 | SMU@UCLA | SMU Mustangs ML +250 | `fade_public_85_100` 0-1 (-100.0%) | fade_public_65, consensus_gap, sharp_gap, money_moving | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | BYU Cougars ML +680 | `fade_public_85_100` 0-1 (-100.0%) | fade_public_65, consensus_gap, sharp_gap, money_moving | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs ML +310 | `fade_public_85_100` 0-1 (-100.0%) | fade_public_65, sharp_gap, money_moving | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones ML +202 | `fade_public_85_100` 0-1 (-100.0%) | fade_public_65, money_delta, sharp_gap, money_moving | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
