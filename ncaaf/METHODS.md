# NCAAF methods, ranked

Generated 2026-12-31 12:33 UTC by `methods.py` from 112 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

100 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (9)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | moneyline | `pin_move` | Pinnacle moved this way | 42-23 (+12.0%) | +2.1u | 0-0 | 3-3 (-39.9%) | 5-1 (+17.0%) | 2026-11-21 |
| 2 | spread | `consensus_gap` | FanDuel better than the other books | 24-15 (+14.8%) | +6.1u | 0-0 | 4-2 (+24.5%) | 2-0 (+84.7%) | 2026-11-21 |
| 3 | spread | `money_level` | majority of the money | 60-48 (+6.0%) | -1.2u COOLING | 0-0 | 3-4 (-18.6%) | 2-5 (-46.6%) | 2026-11-21 |
| 4 | spread | `follow_move` | FanDuel moved this way | 50-40 (+5.7%) | +2.6u | 0-0 | 1-5 (-67.5%) | 2-3 (-25.2%) | 2026-11-21 |
| 5 | moneyline | `money_level` | majority of the money | 79-30 (+2.9%) | -1.0u COOLING | 0-0 | 5-2 (+1.4%) | 5-2 (-2.5%) | 2026-11-21 |
| 6 | spread | `pin_move` | Pinnacle moved this way | 43-36 (+3.2%) | +2.7u | 0-0 | 1-5 (-67.5%) | 3-3 (-6.1%) | 2026-11-21 |
| 7 | spread | `sharp_gap` | money % above ticket % | 59-52 (+1.2%) | +0.7u | 0-0 | 3-4 (-18.6%) | 3-3 (-6.1%) | 2026-11-21 |
| 8 | spread | `money_moving` | money shifting this way | 59-52 (+1.2%) | +0.7u | 0-0 | 3-4 (-18.6%) | 3-3 (-6.1%) | 2026-11-21 |
| 9 | total | `money_level` | majority of the money | 59-53 (+0.7%) | +1.0u | 0-0 | 4-3 (+9.8%) | 2-4 (-35.7%) | 2026-11-21 |

## TRIAL (73)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 10 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 2-0 (+149.0%) | +3.0u | 8-9 (+6.9%) | 2-0 (+114.0%) | 2-0 (+120.0%) | 2026-12-27 |
| 11 | total | `mined_bigger_bets_other_side` | ticket % 10+ points above money %; Pinnacle at its highest limit | 4-1 (+53.3%) | +2.7u | 27-13 (+29.7%) | 4-2 (+28.4%) | 4-2 (+27.1%) | 2026-12-28 |
| 12 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 2-0 (+106.6%) | +2.1u | 10-19 (-7.4%) | 2-0 (+101.2%) | 2-0 (+100.5%) | 2026-12-27 |
| 13 | total | `with_public_60_64` | 60-64% of tickets on this side | 3-1 (+44.3%) | +1.8u | 13-9 (+12.9%) | 2-0 (+90.9%) | 2-0 (+93.0%) | 2026-12-27 |
| 14 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 3-12 (+10.3%) | +1.5u | 0-0 | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-11-21 |
| 15 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 1-0 (+118.0%) | +1.2u | 4-6 (+19.0%) | 1-0 (+108.0%) | 1-0 (+110.0%) | 2026-12-27 |
| 16 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-0 (+118.0%) | +1.2u | 5-9 (+0.3%) | 1-0 (+108.0%) | 1-0 (+110.0%) | 2026-12-27 |
| 17 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-0 (+118.0%) | +1.2u | 7-16 (-9.0%) | 1-0 (+108.0%) | 1-0 (+110.0%) | 2026-12-27 |
| 18 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 4-0 (+22.5%) | +0.9u | 64-13 (+10.6%) | 4-1 (+3.1%) | 4-0 (+22.9%) | 2026-12-27 |
| 19 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 10-9 (-1.2%) | 3-0 (+93.9%) | 1-0 (+90.9%) | 2026-12-27 |
| 20 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+90.9%) | +0.9u | 14-16 (-11.3%) | 2-3 (-21.1%) | 2-0 (+94.7%) | 2026-12-27 |
| 21 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 2-1 (+29.0%) | +0.9u | 16-16 (-4.9%) | 1-4 (-61.5%) | 2-1 (+28.4%) | 2026-12-27 |
| 22 | spread | `old_strong` | 3 of the 5 original signals | 2-1 (+27.4%) | +0.8u | 3-5 (-29.2%) | 1-1 (-2.9%) | 0-0 | 2026-12-03 |
| 23 | total | `public_65` | 65%+ of tickets on this side | 1-0 (+83.3%) | +0.8u | 33-17 (+26.8%) | 1-0 (+87.0%) | 1-0 (+95.2%) | 2026-12-27 |
| 24 | total | `with_public_65_74` | 65-74% of tickets on this side | 1-0 (+83.3%) | +0.8u | 16-8 (+28.1%) | 1-0 (+87.0%) | 1-0 (+95.2%) | 2026-12-27 |
| 25 | spread | `fade_public_65` | 65%+ of tickets on the other side | 2-1 (+24.3%) | +0.7u | 10-16 (-27.8%) | 3-0 (+93.9%) | 1-0 (+90.9%) | 2026-12-13 |
| 26 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 9-16 (+1.0%) | +2.6u | 0-0 | 1-0 (+108.0%) | 1-0 (+110.0%) | 2026-11-21 |
| 27 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 4-3 (+7.6%) | +0.5u | 0-0 | 1-0 (+87.0%) | 0-0 | 2026-11-21 |
| 28 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 11-18 (+0.1%) | +4.0u | 0-0 | 2-0 (+101.2%) | 1-0 (+110.0%) | 2026-11-21 |
| 29 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 8-7 (+0.2%) | +0.0u | 0-0 | 1-1 (-2.9%) | 0-0 | 2026-11-21 |
| 30 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 4-1 (-2.0%) | -0.1u | 32-19 (+14.3%) | 4-2 (-14.7%) | 4-1 (-1.6%) | 2026-12-27 |
| 31 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 1-1 (-2.4%) | -0.1u | 1-1 (-2.8%) | 1-0 (+92.6%) | 1-0 (+90.9%) | 2026-12-27 |
| 32 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 3-3 (-3.8%) | -0.2u | 19-26 (-19.2%) | 0-4 (-100.0%) | 1-3 (-54.2%) | 2026-12-27 |
| 33 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-0 | +0.0u | 12-6 (+45.9%) | 1-2 (-49.5%) | 0-0 | 2026-12-27 |
| 34 | spread | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 0-0 | 0-0 | 2026-12-27 |
| 35 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 8-1 (+68.1%) | 0-0 | 0-0 | 2026-12-27 |
| 36 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 16-7 (+33.3%) | 0-0 | 0-0 | 2026-12-27 |
| 37 | total | `public_75` | 75%+ of tickets on this side | 0-0 | +0.0u | 17-9 (+25.5%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 3-0 (+74.6%) | 0-0 | 0-0 | 2026-12-27 |
| 39 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 3-4 (+32.9%) | 0-0 | 0-0 | 2026-12-27 |
| 40 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 4-2 (+28.7%) | 0-0 | 0-0 | 2026-12-27 |
| 41 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 2-1 (+32.9%) | 1-0 (+94.3%) | 0-0 | 2026-12-27 |
| 42 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 2-1 (+28.4%) | 0-0 | 0-0 | 2026-12-27 |
| 48 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 3-4 (-18.1%) | 1-0 (+94.3%) | 0-0 | 2026-12-27 |
| 49 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 1-2 (-34.6%) | 0-0 | 0-0 | 2026-12-27 |
| 50 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 1-2 (-40.0%) | 0-1 (-100.0%) | 0-0 | 2026-12-27 |
| 51 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 5-7 (-21.8%) | 1-0 (+94.3%) | 0-0 | 2026-12-27 |
| 52 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 6-9 (-23.5%) | 1-1 (-2.9%) | 0-1 (-100.0%) | 2026-12-27 |
| 53 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 1-4 (-61.8%) | 0-0 | 0-0 | 2026-12-27 |
| 54 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 0-3 (-100.0%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-0 | +0.0u | 10-15 (-23.8%) | 1-1 (-2.9%) | 0-1 (-100.0%) | 2026-12-27 |
| 56 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 7-16 (-41.9%) | 0-0 | 0-0 | 2026-12-27 |
| 57 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 1-8 (-79.8%) | 0-0 | 0-0 | 2026-12-27 |
| 58 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 8-20 (-4.6%) | +2.3u | 0-0 | 1-0 (+108.0%) | 1-0 (+110.0%) | 2026-11-21 |
| 59 | spread | `with_public_50_59` | 50-59% of tickets on this side | 3-3 (-6.3%) | -0.4u | 26-19 (+11.2%) | 4-0 (+88.0%) | 3-1 (+39.3%) | 2026-12-27 |
| 60 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 1-1 (-28.7%) | -0.6u | 1-1 (+0.0%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 61 | moneyline | `public_65` | 65%+ of tickets on this side | 4-2 (-18.3%) | -1.1u | 76-21 (+8.6%) | 4-2 (-14.1%) | 4-2 (-18.0%) | 2026-12-27 |
| 62 | moneyline | `public_75` | 75%+ of tickets on this side | 4-2 (-18.3%) | -1.1u | 73-21 (+6.4%) | 4-2 (-14.1%) | 4-2 (-18.0%) | 2026-12-27 |
| 63 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 2-3 (-23.0%) | -1.1u | 30-34 (-10.2%) | 2-3 (-23.3%) | 2-1 (+29.3%) | 2026-12-27 |
| 64 | total | `with_public_50_59` | 50-59% of tickets on this side | 1-2 (-34.6%) | -1.0u | 16-16 (-4.5%) | 4-1 (+53.8%) | 1-2 (-37.4%) | 2026-12-27 |
| 65 | spread | `public_65` | 65%+ of tickets on this side | 0-1 (-100.0%) | -1.0u | 17-11 (+15.6%) | 0-3 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 66 | spread | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 16-14 (+1.9%) | 3-2 (+15.5%) | 0-2 (-100.0%) | 2026-12-27 |
| 67 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-1 (-100.0%) | -1.0u | 4-3 (+10.3%) | 0-2 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 68 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-1 (-100.0%) | -1.0u | 9-10 (-9.3%) | 0-3 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 69 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-1 (-100.0%) | -1.0u | 10-12 (-12.4%) | 0-2 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 70 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 8-16 (-36.1%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 71 | moneyline | `old_strong` | 3 of the 5 original signals | 3-6 (-23.1%) | -2.1u | 3-5 (+16.2%) | 1-0 (+108.0%) | 1-0 (+110.0%) | 2026-12-03 |
| 72 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 13-16 (-13.8%) | -6.5u | 0-0 | 0-2 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 73 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 1-3 (-51.2%) | -2.0u | 9-13 (-21.1%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 74 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 1-3 (-51.9%) | -2.1u | 23-29 (-15.8%) | 1-3 (-51.8%) | 1-1 (-3.7%) | 2026-12-27 |
| 75 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 0-2 (-100.0%) | -2.0u | 33-27 (+4.3%) | 2-3 (-21.9%) | 3-2 (+12.6%) | 2026-12-27 |
| 76 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-2 (-100.0%) | -2.0u | 26-21 (+4.5%) | 2-3 (-21.9%) | 3-1 (+40.8%) | 2026-12-27 |
| 77 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 0-2 (-100.0%) | -2.0u | 9-8 (-12.5%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 78 | total | `consensus_gap` | FanDuel better than the other books | 7-10 (-21.5%) | -3.7u | 0-0 | 0-5 (-100.0%) | 1-0 (+87.7%) | 2026-11-21 |
| 79 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 6-9 (-24.4%) | -3.7u | 0-0 | 1-1 (-2.9%) | 0-0 | 2026-11-21 |
| 80 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 0-3 (-100.0%) | -3.0u | 9-20 (-40.9%) | 0-4 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 81 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-3 (-100.0%) | -3.0u | 3-14 (-66.8%) | 0-3 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 82 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-4 (-100.0%) | -4.0u | 13-64 (-33.7%) | 1-4 (-48.0%) | 0-4 (-100.0%) | 2026-12-27 |
| 83 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 7-21 (-35.8%) | -4.6u | 16-59 (-25.0%) | 2-4 (-20.3%) | 2-4 (-26.7%) | 2026-12-13 |
| 84 | total | `fade_public_65` | 65%+ of tickets on the other side | 2-11 (-70.4%) | -9.2u | 15-23 (-24.5%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-13 |
| 85 | total | `old_strong` | 3 of the 5 original signals | 0-8 (-100.0%) | -8.0u | 5-8 (-25.6%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-03 |
| 86 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 3-18 (-72.6%) | -14.2u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 87 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 1-16 (-89.0%) | -15.1u | 0-0 | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-11-21 |

## BENCH (13)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 88 | moneyline | `follow_move` | FanDuel moved this way | 69-39 (-0.9%) | +4.1u | 0-0 | 5-2 (+1.4%) | 6-1 (+27.5%) | 2026-11-21 |
| 89 | spread | `money_delta` | big money swing this way | 23-21 (-0.5%) | -1.0u | 0-0 | 2-3 (-22.6%) | 2-2 (-2.7%) | 2026-11-21 |
| 90 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 28-26 (-3.5%) | +0.5u | 0-0 | 2-4 (-36.4%) | 3-2 (+11.8%) | 2026-11-21 |
| 91 | moneyline | `consensus_gap` | FanDuel better than the other books | 29-31 (-11.0%) | -4.2u | 0-0 | 0-7 (-100.0%) | 0-3 (-100.0%) | 2026-11-21 |
| 92 | total | `money_moving` | money shifting this way | 50-61 (-14.0%) | -8.5u | 0-0 | 3-4 (-16.9%) | 2-5 (-44.8%) | 2026-11-21 |
| 93 | total | `pin_value` | FanDuel's number better than Pinnacle's | 22-28 (-16.5%) | -4.8u | 0-0 | 3-3 (-4.9%) | 2-3 (-23.9%) | 2026-11-21 |
| 94 | moneyline | `money_delta` | big money swing this way | 11-30 (-17.5%) | -2.2u | 0-0 | 2-3 (-17.5%) | 2-3 (-15.8%) | 2026-11-21 |
| 95 | total | `sharp_gap` | money % above ticket % | 50-61 (-14.1%) | -8.5u | 0-0 | 3-4 (-16.9%) | 2-5 (-44.8%) | 2026-11-21 |
| 96 | total | `pin_move` | Pinnacle moved this way | 34-43 (-15.4%) | -6.6u | 0-0 | 3-3 (-2.8%) | 3-3 (-4.1%) | 2026-11-21 |
| 97 | total | `follow_move` | FanDuel moved this way | 41-57 (-19.9%) | -8.4u | 0-0 | 2-4 (-34.9%) | 1-4 (-61.0%) | 2026-11-21 |
| 98 | moneyline | `sharp_gap` | money % above ticket % | 34-72 (-22.1%) | -2.7u | 0-0 | 2-5 (-35.1%) | 3-4 (-9.9%) | 2026-11-21 |
| 99 | moneyline | `money_moving` | money shifting this way | 38-69 (-23.2%) | -2.7u | 0-0 | 2-5 (-35.1%) | 3-4 (-9.9%) | 2026-11-21 |
| 100 | total | `money_delta` | big money swing this way | 16-28 (-30.4%) | -6.6u | 0-0 | 1-5 (-67.9%) | 1-3 (-51.8%) | 2026-11-21 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 1-2 (-34.6%) | 16-16 (-4.5%) | 16-16 (-4.5%) | 16-16 (-4.9%) |
| total | 60-64% | 3-1 (+44.3%) | 13-9 (+12.9%) | 13-9 (+12.9%) | 9-13 (-21.1%) |
| total | 65-74% | 1-0 (+83.3%) | 16-8 (+28.1%) | 16-8 (+28.1%) | 8-16 (-36.1%) |
| total | 75-84% | 0-0 | 16-7 (+33.3%) | 16-7 (+33.3%) | 7-16 (-41.9%) |
| total | 85-100% | 0-0 | 1-2 (-34.6%) | 1-2 (-34.6%) | 2-1 (+28.4%) |
| spread | 50-59% | 3-3 (-6.3%) | 26-19 (+11.2%) | 26-19 (+11.2%) | 19-26 (-19.2%) |
| spread | 60-64% | 0-1 (-100.0%) | 16-14 (+1.9%) | 16-14 (+1.9%) | 14-16 (-11.3%) |
| spread | 65-74% | 0-1 (-100.0%) | 9-10 (-9.3%) | 9-10 (-9.3%) | 10-9 (-1.2%) |
| spread | 75-84% | 0-0 | 8-1 (+68.1%) | 8-1 (+68.1%) | 1-8 (-79.8%) |
| spread | 85-100% | 0-0 | 0-0 | 0-0 | 0-0 |
| moneyline | 50-59% | 1-1 (-28.7%) | 1-1 (+0.0%) | 1-1 (+0.0%) | 1-1 (-2.8%) |
| moneyline | 60-64% | 0-0 | 1-2 (-40.0%) | 1-2 (-40.0%) | 2-1 (+32.9%) |
| moneyline | 65-74% | 0-0 | 3-0 (+74.6%) | 3-0 (+74.6%) | 0-3 (-100.0%) |
| moneyline | 75-84% | 0-2 (-100.0%) | 9-8 (-12.5%) | 9-8 (-12.5%) | 8-9 (+6.9%) |
| moneyline | 85-100% | 4-0 (+22.5%) | 64-13 (+10.6%) | 64-13 (+10.6%) | 13-64 (-33.7%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| LEAD | 2026-12-31T17:00 | FLA@NEB | Nebraska Cornhuskers ML +108 | `pin_move` 42-23 (+12.0%) | money_level, justin_quiet_money, justin_quiet_money+pin, rlm_ratio, pin_holding, pin_rlm, old_strong, fade_public_85_100, fade_public_65, follow_move, money_delta, sharp_gap, money_moving | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Baylor Bears ML +125 | `pin_move` 42-23 (+12.0%) | justin_quiet_money, justin_fade+line+pin, justin_quiet_money+pin, justin_fade+line, rlm_quiet, rlm_ratio, pin_rlm, old_strong, fade_public_85_100, fade_public_65, follow_move, consensus_gap, sharp_gap, money_moving | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes ML +315 | `pin_move` 42-23 (+12.0%) | justin_quiet_money, justin_fade+line+pin, justin_quiet_money+pin, justin_fade+line, rlm_quiet, rlm_ratio, pin_rlm, old_strong, fade_public_85_100, fade_public_65, follow_move, consensus_gap, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons ML +132 | `pin_move` 42-23 (+12.0%) | fade_public_75_84, justin_quiet_money, justin_fade+line+pin, justin_quiet_money+pin, justin_fade+line, rlm_quiet, rlm_ratio, pin_rlm, old_strong, fade_public_65, follow_move, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers ML +125 | `pin_move` 42-23 (+12.0%) | justin_quiet_money, justin_quiet_money+pin, rlm_ratio, pin_rlm, old_strong, fade_public_85_100, fade_public_65, follow_move, consensus_gap, sharp_gap, money_moving | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Memphis Tigers ML -450 | `pin_move` 42-23 (+12.0%) | money_level, with_public_85_100, pin_holding, public_65, public_75, follow_move | yes |
| LEAD | 2026-12-31T19:00 | SMU@UCLA | UCLA Bruins -9.5 (-120) | `consensus_gap` 24-15 (+14.8%) | money_level, follow_move, sharp_gap, money_moving, with_public_50_59 | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Iowa Hawkeyes +10.5 (-120) | `consensus_gap` 24-15 (+14.8%) | pin_move, with_public_50_59, pin_value | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats +10.5 (-120) | `consensus_gap` 24-15 (+14.8%) | fade_public_50_59 | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | LSU Tigers -6.5 (-114) | `consensus_gap` 24-15 (+14.8%) | money_level, sharp_gap, money_moving, public_75, with_public_75_84, public_65 | yes |
| COOLING | 2026-12-31T17:00 | FLA@NEB | Nebraska Cornhuskers +2.5 (-108) | `money_level` 60-48 (+6.0%) | sharp_gap, money_moving, fade_public_65_74, fade_public_65, money_delta | yes |
| COOLING | 2026-12-31T20:45 | USC@MISS | Ole Miss Rebels -3.5 (-110) | `money_level` 60-48 (+6.0%) | follow_move, sharp_gap, money_moving, with_public_50_59 | yes |
| COOLING | 2027-01-01T00:30 | BAY@MIZ | Missouri Tigers -2.5 (-120) | `money_level` 60-48 (+6.0%) | public_65, with_public_65_74, pin_value | yes |
| COOLING | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish -10.5 (-100) | `money_level` 60-48 (+6.0%) | sharp_gap, money_moving, fade_public_50_59, money_delta | yes |
| COOLING | 2027-01-01T21:00 | BYU@UGA | BYU Cougars +17.5 (-112) | `money_level` 60-48 (+6.0%) | sharp_gap, money_moving, with_public_50_59 | yes |
| COOLING | 2027-01-02T01:00 | TEX@WF | Texas Longhorns -3.5 (-104) | `money_level` 60-48 (+6.0%) | sharp_gap, money_moving, fade_public_65_74, fade_public_65, money_delta | yes |
| COOLING | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners -2.5 (-115) | `money_level` 60-48 (+6.0%) | public_75, with_public_75_84, public_65 | yes |
| COOLING | 2027-01-02T20:30 | MEM@LT | Memphis Tigers -10.5 (-112) | `money_level` 60-48 (+6.0%) | follow_move, pin_move, sharp_gap, money_moving, with_public_50_59, pin_holding | yes |
| COOLING | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison -10.5 (-100) | `money_level` 60-48 (+6.0%) | pin_move, sharp_gap, money_moving, with_public_50_59, pin_holding, pin_holding+good_number | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Baylor Bears +2.5 (-100) | `follow_move` 50-40 (+5.7%) | pin_move, sharp_gap, money_moving, fade_public_65_74, old_strong, fade_public_65, pin_rlm, rlm_quiet, justin_fade+line+pin, justin_fade+line, justin_quiet_money+pin, justin_quiet_money, rlm_ratio, money_delta | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs -17.5 (-108) | `follow_move` 50-40 (+5.7%) | rlm_quiet, fade_public_50_59, money_delta | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Wisconsin Badgers +2.5 (-105) | `follow_move` 50-40 (+5.7%) | pin_move, sharp_gap, money_moving, old_strong, fade_public_65, pin_rlm, rlm_quiet, justin_fade+line+pin, justin_fade+line, justin_quiet_money+pin, justin_quiet_money, fade_public_75_84, pin_holding, pin_holding+good_number, rlm_ratio | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones +6.5 (-106) | `follow_move` 50-40 (+5.7%) | fade_public_65, rlm_quiet, justin_fade+line, fade_public_75_84, money_delta | yes |
| COOLING | 2026-12-31T19:00 | SMU@UCLA | UCLA Bruins ML -430 | `money_level` 79-30 (+2.9%) | with_public_85_100, public_65, public_75, follow_move | yes |
| COOLING | 2026-12-31T20:45 | USC@MISS | Ole Miss Rebels ML -184 | `money_level` 79-30 (+2.9%) | with_public_65_74, public_65, follow_move, sharp_gap, money_moving | yes |
| COOLING | 2027-01-01T00:30 | BAY@MIZ | Missouri Tigers ML -150 | `money_level` 79-30 (+2.9%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-01T17:00 | IOWA@ND | Notre Dame Fighting Irish ML -410 | `money_level` 79-30 (+2.9%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-01T21:00 | BYU@UGA | Georgia Bulldogs ML -1050 | `money_level` 79-30 (+2.9%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-02T01:00 | TEX@WF | Texas Longhorns ML -160 | `money_level` 79-30 (+2.9%) | public_65, public_75, with_public_75_84, consensus_gap | yes |
| COOLING | 2027-01-02T17:00 | OU@WIS | Oklahoma Sooners ML -150 | `money_level` 79-30 (+2.9%) | with_public_85_100, public_65, public_75 | yes |
| COOLING | 2027-01-02T21:30 | OHIO@NDSU | Ohio Bobcats ML +290 | `money_level` 79-30 (+2.9%) | justin_quiet_money, rlm_ratio, fade_public_85_100, fade_public_65, follow_move, money_delta, sharp_gap, money_moving | yes |
| COOLING | 2027-01-03T00:30 | ISU@LSU | LSU Tigers ML -245 | `money_level` 79-30 (+2.9%) | with_public_85_100, public_65, public_75, consensus_gap | yes |
| LEAD | 2026-12-31T17:00 | FLA@NEB | Over 47.5 (-110) | `money_level` 59-53 (+0.7%) | public_65, with_public_65_74, follow_move | yes |
| LEAD | 2026-12-31T19:00 | SMU@UCLA | Over 49.5 (-100) | `money_level` 59-53 (+0.7%) | with_public_60_64 | yes |
| LEAD | 2026-12-31T20:45 | USC@MISS | Over 68.5 (-114) | `money_level` 59-53 (+0.7%) | fade_public_50_59, justin_quiet_money, rlm_ratio, money_moving, sharp_gap, follow_move, money_delta | yes |
| LEAD | 2027-01-01T00:30 | BAY@MIZ | Over 43.5 (-100) | `money_level` 59-53 (+0.7%) | public_65, with_public_75_84, public_75, money_moving, sharp_gap | yes |
| LEAD | 2027-01-01T17:00 | IOWA@ND | Over 44.5 (-104) | `money_level` 59-53 (+0.7%) | public_65, with_public_65_74, money_moving, sharp_gap, pin_move, follow_move | yes |
| LEAD | 2027-01-01T21:00 | BYU@UGA | Over 49.5 (-116) | `money_level` 59-53 (+0.7%) | with_public_60_64, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2027-01-02T01:00 | TEX@WF | Under 43.5 (-106) | `money_level` 59-53 (+0.7%) | pin_holding, fade_public_60_64, justin_quiet_money, justin_quiet_money+pin, old_strong, rlm_ratio, pin_rlm, money_moving, sharp_gap, pin_move, follow_move, money_delta | yes |
| LEAD | 2027-01-02T17:00 | OU@WIS | Over 38.5 (-106) | `money_level` 59-53 (+0.7%) | public_65, public_75, with_public_85_100, pin_holding, pin_holding+good_number, money_moving, sharp_gap, pin_move, follow_move | yes |
| LEAD | 2027-01-02T20:30 | MEM@LT | Over 55.5 (-114) | `money_level` 59-53 (+0.7%) | fade_public_50_59, money_moving, pin_value, sharp_gap, money_delta | yes |
| LEAD | 2027-01-02T21:30 | OHIO@NDSU | Over 44.5 (-110) | `money_level` 59-53 (+0.7%) | public_65, with_public_75_84, public_75, money_moving, sharp_gap, follow_move | yes |
| LEAD | 2027-01-03T00:30 | ISU@LSU | Over 52.5 (-114) | `money_level` 59-53 (+0.7%) | with_public_50_59, money_moving, sharp_gap, follow_move | yes |
| TRIAL | 2027-01-01T17:00 | IOWA@ND | Under 44.5 (-116) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | fade_public_65_74, consensus_gap, fade_public_65, pin_value, money_delta | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Over 43.5 (-114) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | with_public_60_64, pin_value | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Under 55.5 (-106) | `mined_bigger_bets_other_side` 4-1 (+53.3%) | pin_holding, with_public_50_59, pin_move, follow_move | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | BYU Cougars ML +660 | `justin_quiet_money` 2-0 (+106.6%) | justin_fade+line, rlm_quiet, rlm_ratio, fade_public_85_100, fade_public_65, follow_move, consensus_gap, sharp_gap, money_moving | yes |
| TRIAL | 2026-12-31T17:00 | FLA@NEB | Florida Gators ML -130 | `with_public_85_100` 4-0 (+22.5%) | public_65, public_75, consensus_gap | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | North Dakota State Bison ML -375 | `with_public_85_100` 4-0 (+22.5%) | public_65, public_75, consensus_gap | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Under 52.5 (-106) | `fade_public_50_59` 2-1 (+29.0%) | - | yes |
| TRIAL | 2026-12-31T19:00 | SMU@UCLA | SMU Mustangs +9.5 (-100) | `fade_public_50_59` 3-3 (-3.8%) | money_delta | yes |
| TRIAL | 2026-12-31T20:45 | USC@MISS | USC Trojans +3.5 (-110) | `fade_public_50_59` 3-3 (-3.8%) | money_delta | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs +10.5 (-108) | `fade_public_50_59` 3-3 (-3.8%) | pin_value | yes |
| TRIAL | 2027-01-02T17:00 | OU@WIS | Under 38.5 (-114) | `fade_public_85_100` 0-0 | fade_public_65 | yes |
| TRIAL | 2026-12-31T20:45 | USC@MISS | USC Trojans ML +152 | `fade_public_65_74` 0-0 | fade_public_65 | yes |
| TRIAL | 2027-01-01T00:30 | BAY@MIZ | Under 43.5 (-120) | `fade_public_75_84` 0-0 | justin_fade+line+pin, justin_fade+line, rlm_quiet, consensus_gap, fade_public_65, old_strong, pin_value, pin_move, follow_move | yes |
| TRIAL | 2027-01-02T21:30 | OHIO@NDSU | Under 44.5 (-110) | `fade_public_75_84` 0-0 | fade_public_65 | yes |
| TRIAL | 2026-12-31T20:45 | USC@MISS | Under 68.5 (-106) | `with_public_50_59` 1-2 (-34.6%) | - | yes |
| TRIAL | 2026-12-31T17:00 | FLA@NEB | Florida Gators -2.5 (-112) | `public_65` 0-1 (-100.0%) | with_public_65_74 | yes |
| TRIAL | 2027-01-02T01:00 | TEX@WF | Wake Forest Demon Deacons +3.5 (-116) | `public_65` 0-1 (-100.0%) | with_public_65_74 | yes |
| TRIAL | 2026-12-31T17:00 | FLA@NEB | Under 47.5 (-110) | `fade_public_65_74` 0-1 (-100.0%) | fade_public_65, money_moving, pin_value, sharp_gap, money_delta | yes |
| TRIAL | 2026-12-31T19:00 | SMU@UCLA | Under 49.5 (-120) | `fade_public_60_64` 1-3 (-51.2%) | consensus_gap, justin_quiet_money, rlm_ratio, money_moving, sharp_gap, follow_move, money_delta | yes |
| TRIAL | 2027-01-01T21:00 | BYU@UGA | Under 49.5 (-104) | `fade_public_60_64` 1-3 (-51.2%) | - | yes |
| TRIAL | 2026-12-31T19:00 | SMU@UCLA | SMU Mustangs ML +330 | `fade_public_85_100` 0-4 (-100.0%) | fade_public_65, consensus_gap, sharp_gap, money_moving | yes |
| TRIAL | 2027-01-02T20:30 | MEM@LT | Louisiana Tech Bulldogs ML +340 | `fade_public_85_100` 0-4 (-100.0%) | fade_public_65, consensus_gap, money_delta, sharp_gap, money_moving | yes |
| TRIAL | 2027-01-03T00:30 | ISU@LSU | Iowa State Cyclones ML +198 | `fade_public_85_100` 0-4 (-100.0%) | fade_public_65, money_delta, sharp_gap, money_moving | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).
