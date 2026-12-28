# NFL methods, ranked

Generated 2026-12-28 21:35 UTC by `methods.py` from 131 graded games. No Claude session.

**FORWARD** = games after the method was frozen, one bet per game, closing number. Rank and status use only this.
**BACKTEST** = games it was chosen on. Never a reason to bet.
**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board before kickoff (log starts 2026-12-27). The honest test of when to bet.

LEAD = 30+ forward bets, profitable, last 20 not losing. COOLING = profitable, last 20 losing. TRIAL = under 30 bets. BENCH = 30+ and losing.

102 methods are ranked side by side, so a few will look good by luck.

## PROVEN SO FAR (11)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 1 | total | `pin_move` | Pinnacle moved this way | 48-22 (+30.5%) | -1.2u COOLING | 14-13 (-1.1%) | 2-2 (-3.0%) | 2-2 (-3.0%) | 2026-11-21 |
| 2 | total | `follow_move` | FanDuel moved this way | 42-21 (+27.0%) | +0.7u | 10-9 (+0.8%) | 3-2 (+14.8%) | 3-2 (+14.8%) | 2026-11-21 |
| 3 | total | `rlm` | line moved against the public | 22-11 (+26.7%) | +2.6u | 4-5 (-16.0%) | 2-0 (+89.4%) | 2-0 (+89.4%) | 2026-11-21 |
| 4 | total | `rlm_quiet` | line moved toward the low-ticket, low-money side | 20-10 (+26.9%) | +2.7u | 3-4 (-19.3%) | 2-0 (+89.4%) | 2-0 (+89.4%) | 2026-11-21 |
| 5 | total | `sharp_gap` | money % above ticket % | 48-33 (+13.2%) | +2.8u | 21-22 (-6.9%) | 3-5 (-27.1%) | 3-4 (-16.7%) | 2026-11-21 |
| 6 | moneyline | `consensus_gap` | FanDuel better than the other books | 26-46-1 (+8.5%) | +2.2u | 13-30 (-32.1%) | 0-0 | 0-0 | 2026-11-21 |
| 7 | total | `money_moving` | money shifting this way | 46-38 (+4.1%) | +4.6u | 15-18 (-13.1%) | 6-3 (+29.3%) | 5-3 (+21.4%) | 2026-11-21 |
| 8 | spread | `sharp_gap` | money % above ticket % | 41-35-2 (+3.6%) | +1.9u | 17-25 (-23.6%) | 4-3-1 (+11.9%) | 4-3-1 (+10.6%) | 2026-11-21 |
| 9 | moneyline | `money_level` | majority of the money | 60-27-1 (+3.0%) | +5.2u | 35-7 (+22.3%) | 6-3 (+0.0%) | 6-3 (+0.6%) | 2026-11-21 |
| 10 | total | `fade_public_65` | 65%+ of tickets on the other side | 21-17 (+5.2%) | +4.7u | 28-33 (-12.6%) | 6-2 (+44.4%) | 6-2 (+44.4%) | 2026-12-13 |
| 11 | total | `money_delta` | big money swing this way | 18-16 (+0.9%) | +0.9u | 4-7 (-30.2%) | 3-0 (+93.8%) | 3-0 (+93.8%) | 2026-11-21 |

## TRIAL (75)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 12 | spread | `fade_public_65` | 65%+ of tickets on the other side | 14-6-1 (+35.1%) | +6.1u | 14-30 (-38.6%) | 1-0-1 (+94.3%) | 1-0-1 (+94.3%) | 2026-12-13 |
| 13 | total | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 9-3 (+41.5%) | +5.0u | 3-1 (+42.2%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-11-21 |
| 14 | total | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 10-4 (+34.8%) | +4.9u | 3-1 (+42.2%) | 1-0 (+92.6%) | 1-0 (+92.6%) | 2026-11-21 |
| 15 | moneyline | `old_strong` | 3 of the 5 original signals | 10-15 (+12.3%) | +1.6u | 4-25 (-66.8%) | 1-2 (-21.3%) | 1-2 (-25.3%) | 2026-12-03 |
| 16 | total | `old_strong` | 3 of the 5 original signals | 12-8 (+13.3%) | +2.6u | 14-8 (+21.4%) | 2-0 (+89.4%) | 2-0 (+89.4%) | 2026-12-03 |
| 17 | moneyline | `pin_value` | FanDuel's number better than Pinnacle's | 7-19 (+10.3%) | +0.4u | 2-7 (-62.2%) | 1-1 (+18.0%) | 0-1 (-100.0%) | 2026-11-21 |
| 18 | moneyline | `money_delta` | big money swing this way | 11-18 (+8.8%) | -0.4u | 4-5 (+6.7%) | 3-2 (+14.7%) | 3-2 (+12.3%) | 2026-11-21 |
| 19 | moneyline | `public_75` | 75%+ of tickets on this side | 6-1 (+29.9%) | +2.1u | 76-26-1 (+1.7%) | 6-1 (+28.6%) | 6-1 (+29.3%) | 2026-12-27 |
| 20 | total | `fade_public_65_74` | 65-74% of tickets on the other side | 2-0 (+90.1%) | +1.8u | 27-26 (-3.1%) | 2-0 (+89.4%) | 2-0 (+89.4%) | 2026-12-27 |
| 21 | spread | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 4-2-1 (+27.5%) | +1.6u | 26-39 (-23.4%) | 4-1-1 (+55.3%) | 4-1-1 (+53.4%) | 2026-12-27 |
| 22 | moneyline | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 4-1 (+28.3%) | +1.4u | 27-29 (-20.0%) | 4-1 (+36.6%) | 3-1 (+26.5%) | 2026-12-27 |
| 23 | moneyline | `public_65` | 65%+ of tickets on this side | 6-2 (+13.7%) | +1.1u | 82-30-1 (+2.0%) | 6-2 (+12.5%) | 6-2 (+13.2%) | 2026-12-27 |
| 24 | total | `fade_public_60_64` | 60-64% of tickets on the other side | 1-0 (+95.2%) | +0.9u | 7-12 (-29.7%) | 1-0 (+95.2%) | 1-0 (+95.2%) | 2026-12-27 |
| 25 | total | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-0 (+89.3%) | +0.9u | 17-10 (+19.3%) | 0-0 | 0-0 | 2026-12-27 |
| 26 | total | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 1-0 (+89.3%) | +0.9u | 19-14 (+9.7%) | 1-0 (+86.2%) | 1-0 (+86.2%) | 2026-12-27 |
| 27 | spread | `with_public_60_64` | 60-64% of tickets on this side | 1-0 (+87.0%) | +0.9u | 13-7-1 (+22.1%) | 0-0 | 0-0 | 2026-12-27 |
| 28 | spread | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 3-2-1 (+15.1%) | +0.8u | 22-31 (-20.7%) | 4-1-1 (+55.3%) | 4-1-1 (+53.4%) | 2026-12-27 |
| 29 | moneyline | `with_public_85_100` | 85-100% of tickets on this side | 1-0 (+58.1%) | +0.6u | 63-18 (+2.8%) | 1-0 (+54.3%) | 1-0 (+55.6%) | 2026-12-27 |
| 30 | moneyline | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 8-18 (-3.7%) | +5.0u | 2-7 (-52.9%) | 2-1 (+37.3%) | 2-1 (+33.3%) | 2026-11-21 |
| 31 | moneyline | `fade_public_75_84` | 75-84% of tickets on the other side | 1-1 (+1.0%) | +0.0u | 8-17-1 (-21.0%) | 1-1 (+18.0%) | 1-1 (+12.0%) | 2026-12-27 |
| 32 | moneyline | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-1 (+1.0%) | +0.0u | 7-21 (-35.7%) | 0-0 | 0-0 | 2026-12-27 |
| 33 | moneyline | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-1 (+1.0%) | +0.0u | 5-17 (-47.0%) | 0-0 | 0-0 | 2026-12-27 |
| 34 | total | `public_75` | 75%+ of tickets on this side | 1-1 (-3.7%) | -0.1u | 23-19 (+4.3%) | 1-1 (-2.4%) | 1-1 (-2.4%) | 2026-12-27 |
| 35 | spread | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 14-6-1 (+33.5%) | 0-0 | 0-0 | 2026-12-27 |
| 36 | total | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 16-9 (+21.2%) | 0-0 | 0-0 | 2026-12-27 |
| 37 | total | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 13-7 (+23.6%) | 0-0 | 0-0 | 2026-12-27 |
| 38 | total | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 17-11 (+15.8%) | 0-0 | 0-0 | 2026-12-27 |
| 39 | total | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 8-4 (+27.6%) | 0-0 | 0-0 | 2026-12-27 |
| 40 | total | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 4-1 (+53.0%) | 0-0 | 0-0 | 2026-12-27 |
| 41 | moneyline | `fade_public_60_64` | 60-64% of tickets on the other side | 0-0 | +0.0u | 2-1 (+81.3%) | 0-0 | 0-0 | 2026-12-27 |
| 42 | spread | `with_public_85_100` | 85-100% of tickets on this side | 0-0 | +0.0u | 5-2 (+36.0%) | 0-0 | 0-0 | 2026-12-27 |
| 43 | spread | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 20-17 (+4.4%) | 0-0 | 0-0 | 2026-12-27 |
| 44 | moneyline | `fade_public_50_59` | 50-59% of tickets on the other side | 0-0 | +0.0u | 3-2 (+11.5%) | 0-0 | 0-0 | 2026-12-27 |
| 45 | total | `with_public_75_84` | 75-84% of tickets on this side | 0-0 | +0.0u | 20-19 (-2.3%) | 0-0 | 0-0 | 2026-12-27 |
| 46 | moneyline | `fade_public_65_74` | 65-74% of tickets on the other side | 0-0 | +0.0u | 5-6 (-2.0%) | 0-0 | 0-0 | 2026-12-27 |
| 47 | moneyline | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 6-5 (-4.0%) | 0-0 | 0-0 | 2026-12-27 |
| 49 | total | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 19-20 (-7.0%) | 0-0 | 0-0 | 2026-12-27 |
| 50 | moneyline | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 2-3 (-30.6%) | 0-0 | 0-0 | 2026-12-27 |
| 51 | moneyline | `with_public_60_64` | 60-64% of tickets on this side | 0-0 | +0.0u | 1-2 (-51.9%) | 0-0 | 0-0 | 2026-12-27 |
| 52 | spread | `with_public_65_74` | 65-74% of tickets on this side | 0-0 | +0.0u | 17-20 (-12.4%) | 0-0 | 0-0 | 2026-12-27 |
| 53 | spread | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 2-5 (-45.2%) | 0-0 | 0-0 | 2026-12-27 |
| 54 | total | `fade_public_85_100` | 85-100% of tickets on the other side | 0-0 | +0.0u | 1-4 (-62.6%) | 0-0 | 0-0 | 2026-12-27 |
| 55 | total | `with_public_50_59` | 50-59% of tickets on this side | 0-0 | +0.0u | 4-8 (-35.5%) | 0-0 | 0-0 | 2026-12-27 |
| 56 | spread | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-0 | +0.0u | 9-17 (-32.6%) | 0-0 | 0-0 | 2026-12-27 |
| 57 | spread | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-0 | +0.0u | 12-22-1 (-31.1%) | 0-0 | 0-0 | 2026-12-27 |
| 58 | spread | `fade_public_75_84` | 75-84% of tickets on the other side | 0-0 | +0.0u | 6-14-1 (-42.1%) | 0-0 | 0-0 | 2026-12-27 |
| 59 | spread | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-0 | +0.0u | 5-14 (-48.7%) | 0-0 | 0-0 | 2026-12-27 |
| 60 | spread | `fade_public_50_59` | 50-59% of tickets on the other side | 1-1 (-5.4%) | -0.1u | 21-18 (+2.1%) | 1-2 (-33.3%) | 1-2 (-36.4%) | 2026-12-27 |
| 61 | spread | `justin_quiet_money+pin` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way; Pinnacle moved this way | 1-1 (-5.4%) | -0.1u | 9-16-1 (-29.9%) | 0-0 | 0-0 | 2026-12-27 |
| 62 | spread | `justin_quiet_money` | under 50% of tickets on this side; money % above ticket %; FanDuel moved this way | 1-1 (-5.4%) | -0.1u | 14-24-1 (-28.5%) | 0-0 | 0-0 | 2026-12-27 |
| 63 | spread | `with_public_50_59` | 50-59% of tickets on this side | 1-1 (-8.3%) | -0.2u | 18-21 (-12.4%) | 2-1 (+27.8%) | 2-1 (+27.8%) | 2026-12-27 |
| 64 | moneyline | `with_public_75_84` | 75-84% of tickets on this side | 1-1 (-16.2%) | -0.3u | 17-8-1 (+5.4%) | 1-1 (-17.5%) | 1-1 (-16.2%) | 2026-12-27 |
| 65 | spread | `old_strong` | 3 of the 5 original signals | 8-9-1 (-8.1%) | -1.4u | 4-21-1 (-68.7%) | 0-0 | 0-0 | 2026-12-03 |
| 66 | total | `pin_holding` | Pinnacle moved this way; Pinnacle's move is holding | 1-2 (-35.8%) | -1.1u | 46-23 (+26.9%) | 1-2 (-35.8%) | 1-2 (-35.8%) | 2026-12-27 |
| 67 | total | `auto_follow_move+money_level` | FanDuel moved this way; majority of the money | 1-2 (-36.4%) | -1.1u | 26-11 (+34.5%) | 1-2 (-34.9%) | 1-2 (-34.9%) | 2026-12-27 |
| 68 | total | `auto_pin_move+money_level+full_limit` | Pinnacle moved this way; majority of the money; Pinnacle at full limit | 1-2 (-36.4%) | -1.1u | 31-15 (+28.6%) | 1-2 (-34.9%) | 1-2 (-34.9%) | 2026-12-27 |
| 69 | spread | `public_75` | 75%+ of tickets on this side | 0-1-1 (-100.0%) | -1.0u | 19-7 (+39.3%) | 0-1-1 (-100.0%) | 0-1-1 (-100.0%) | 2026-12-27 |
| 70 | total | `with_public_60_64` | 60-64% of tickets on this side | 0-1 (-100.0%) | -1.0u | 12-7 (+21.5%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 71 | spread | `public_65` | 65%+ of tickets on this side | 0-1-1 (-100.0%) | -1.0u | 36-27 (+9.0%) | 0-1-1 (-100.0%) | 0-1-1 (-100.0%) | 2026-12-27 |
| 72 | moneyline | `justin_fade+line+pin` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way | 0-1 (-100.0%) | -1.0u | 10-24 (-19.2%) | 1-1 (+18.0%) | 1-1 (+12.0%) | 2026-12-27 |
| 73 | spread | `fade_public_60_64` | 60-64% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 7-13-1 (-32.1%) | 0-0 | 0-0 | 2026-12-27 |
| 74 | moneyline | `fade_public_85_100` | 85-100% of tickets on the other side | 0-1 (-100.0%) | -1.0u | 18-63 (-22.9%) | 0-1 (-100.0%) | 0-1 (-100.0%) | 2026-12-27 |
| 75 | moneyline | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-1 (-100.0%) | -1.0u | 10-22 (-42.0%) | 3-0 (+86.1%) | 1-0 (+57.5%) | 2026-12-27 |
| 76 | moneyline | `justin_fade+line+pin+limit` | public (60%+ tickets and money) on the other side; FanDuel moved this way; Pinnacle moved this way; Pinnacle's move is holding; Pinnacle at full limit | 0-1 (-100.0%) | -1.0u | 3-18 (-67.7%) | 1-1 (+18.0%) | 1-1 (+12.0%) | 2026-12-27 |
| 77 | spread | `consensus_gap` | FanDuel better than the other books | 8-10-1 (-16.5%) | -3.0u | 5-3 (+14.1%) | 0-0 | 0-0 | 2026-11-21 |
| 78 | total | `auto_pin_move+money_level+pin_hold` | Pinnacle moved this way; majority of the money; Pinnacle's move is holding | 0-2 (-100.0%) | -2.0u | 25-9 (+40.4%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 79 | total | `pin_holding+good_number` | Pinnacle moved this way; Pinnacle's move is holding; FanDuel no worse than Pinnacle | 0-2 (-100.0%) | -2.0u | 39-19 (+27.4%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 80 | total | `with_public_65_74` | 65-74% of tickets on this side | 0-2 (-100.0%) | -2.0u | 26-27 (-6.2%) | 0-2 (-100.0%) | 0-2 (-100.0%) | 2026-12-27 |
| 81 | moneyline | `justin_fade+line` | public (60%+ tickets and money) on the other side; FanDuel moved this way | 0-2 (-100.0%) | -2.0u | 12-35 (-28.4%) | 1-2 (-21.3%) | 1-2 (-25.3%) | 2026-12-27 |
| 82 | spread | `pin_rlm` | Pinnacle moved against the public, bigger money on this side | 4-8 (-34.9%) | -4.2u | 0-2 (-100.0%) | 0-0 | 0-0 | 2026-11-21 |
| 83 | spread | `rlm_quiet` | line moved toward the low-ticket, low-money side | 11-17-2 (-23.0%) | -3.4u | 1-9 (-81.3%) | 0-0 | 0-0 | 2026-11-21 |
| 84 | total | `public_65` | 65%+ of tickets on this side | 2-6 (-52.1%) | -4.2u | 48-43 (+0.7%) | 2-6 (-51.2%) | 2-6 (-51.2%) | 2026-12-27 |
| 85 | spread | `rlm` | line moved against the public | 11-18-2 (-25.7%) | -3.4u | 1-11 (-84.4%) | 0-0 | 0-0 | 2026-11-21 |
| 86 | moneyline | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 5-14 (-32.2%) | -6.1u | 3-7 (-28.6%) | 1-1 (+18.0%) | 1-1 (+12.0%) | 2026-11-21 |
| 87 | spread | `rlm_ratio` | FanDuel moved against the public, bigger money on this side | 3-8 (-47.1%) | -5.2u | 0-6 (-100.0%) | 0-0 | 0-0 | 2026-11-21 |

## BENCH (15)

| # | market | method | needs | forward | last 20 | backtest | taken first | taken late | since |
|---|---|---|---|---|---|---|---|---|---|
| 88 | total | `money_level` | majority of the money | 46-42 (-0.3%) | -4.8u | 23-19 (+5.1%) | 2-7 (-56.6%) | 2-7 (-56.6%) | 2026-11-21 |
| 89 | total | `pin_value` | FanDuel's number better than Pinnacle's | 21-19 (-1.5%) | -1.2u | 12-11 (-2.2%) | 1-5 (-69.0%) | 1-5 (-69.0%) | 2026-11-21 |
| 90 | moneyline | `money_moving` | money shifting this way | 38-43-1 (-2.7%) | +7.9u | 14-19 (-24.9%) | 6-3 (+6.2%) | 6-3 (+13.0%) | 2026-11-21 |
| 91 | spread | `money_delta` | big money swing this way | 17-18-1 (-7.4%) | -2.1u | 3-14 (-66.5%) | 2-3-1 (-22.5%) | 2-3-1 (-24.3%) | 2026-11-21 |
| 92 | spread | `pin_value` | FanDuel's number better than Pinnacle's | 18-19 (-8.4%) | -4.9u | 16-3 (+57.6%) | 0-1 (-100.0%) | 0-0 | 2026-11-21 |
| 93 | moneyline | `rlm_quiet` | line moved toward the low-ticket, low-money side | 10-22 (-10.1%) | +3.3u | 2-15 (-71.2%) | 1-2 (-21.3%) | 1-2 (-25.3%) | 2026-11-21 |
| 94 | moneyline | `follow_move` | FanDuel moved this way | 43-40-1 (-8.6%) | -1.7u | 17-18 (-20.4%) | 6-2 (+22.5%) | 6-2 (+21.0%) | 2026-11-21 |
| 95 | moneyline | `rlm` | line moved against the public | 11-24 (-12.0%) | +1.6u | 4-16 (-51.0%) | 1-2 (-21.3%) | 1-2 (-25.3%) | 2026-11-21 |
| 96 | spread | `follow_move` | FanDuel moved this way | 31-36-2 (-10.7%) | -3.6u | 16-21 (-17.1%) | 4-0-1 (+95.5%) | 3-0-1 (+93.4%) | 2026-11-21 |
| 97 | moneyline | `fade_public_65` | 65%+ of tickets on the other side | 11-27-1 (-13.7%) | -2.4u | 21-61 (-24.2%) | 2-6 (-48.5%) | 2-6 (-50.0%) | 2026-12-13 |
| 98 | moneyline | `pin_move` | Pinnacle moved this way | 31-37 (-15.8%) | -2.8u | 15-11 (-8.0%) | 6-1 (+42.9%) | 5-1 (+38.2%) | 2026-11-21 |
| 99 | moneyline | `sharp_gap` | money % above ticket % | 30-51-1 (-15.4%) | +3.0u | 21-19 (-7.0%) | 3-6 (-35.9%) | 3-6 (-37.0%) | 2026-11-21 |
| 100 | spread | `money_level` | majority of the money | 38-47-2 (-15.3%) | -1.9u | 25-17 (+13.4%) | 4-4-1 (-3.0%) | 4-3-1 (+9.6%) | 2026-11-21 |
| 101 | spread | `pin_move` | Pinnacle moved this way | 29-39-1 (-18.0%) | -1.9u | 8-10 (-15.3%) | 4-1-1 (+55.3%) | 4-1-1 (+53.4%) | 2026-11-21 |
| 102 | spread | `money_moving` | money shifting this way | 34-47-2 (-19.5%) | -1.9u | 10-21 (-39.0%) | 5-3-1 (+22.7%) | 5-3-1 (+21.6%) | 2026-11-21 |

## Public ticket ranges: following the public

Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.

| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |
|---|---|---|---|---|---|
| total | 50-59% | 0-0 | 4-8 (-35.5%) | 0-1 (-100.0%) | 8-4 (+27.6%) |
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
| moneyline | 85-100% | 1-0 (+58.1%) | 63-18 (+2.8%) | 37-16 (-9.4%) | 18-63 (-22.9%) |

## Plays on the board now

Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten names on one play is NOT ten reasons; read the best one.

| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |
|---|---|---|---|---|---|---|
| COOLING | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Over 50.5 (-105) | `pin_move` 48-22 (+30.5%) | follow_move, sharp_gap, money_moving, with_public_50_59, pin_holding, auto_follow_move+money_level, auto_pin_move+money_level+full_limit, auto_pin_move+money_level+pin_hold, pin_holding+good_number, money_level | yes |
| LEAD | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Detroit Lions ML -350 | `money_level` 60-27-1 (+3.0%) | public_75, pin_holding, public_65, with_public_85_100, money_moving, follow_move, pin_move | yes |
| LEAD | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Under 50.5 (-115) | `money_delta` 18-16 (+0.9%) | fade_public_50_59 | yes |
| TRIAL | 2026-12-29T01:15 | New York Giants @ Detroit Lions | New York Giants +7 (-112) | `fade_public_65` 14-6-1 (+35.1%) | fade_public_65_74, money_delta, money_moving | yes |
| TRIAL | 2026-12-29T01:15 | New York Giants @ Detroit Lions | New York Giants ML +280 | `pin_value` 7-19 (+10.3%) | fade_public_85_100, fade_public_65, sharp_gap | yes |
| TRIAL | 2026-12-29T01:15 | New York Giants @ Detroit Lions | Detroit Lions -7 (-108) | `pin_holding` 4-2-1 (+27.5%) | pin_holding+good_number, with_public_65_74, public_65, pin_value, follow_move, money_level, pin_move | yes |

## What the search added this run

No search this run (trial slots or weekly quota full).

## Props (forward, from their own grader)

| signal | when | record | ROI |
|---|---|---|---|
| fd_move | early | 71-53 | +9.6% |
| pin_value | early | 3-1 | +41.2% |
| fd_juice | early | 38-29 | +2.4% |
| fd_juice | close | 435-339 | +0.2% |
| fd_move | close | 783-741 | -1.9% |
| pin_lead | close | 89-82 | -2.2% |
| td_steam | early | 0-1 | -100.0% |
| td_steam | close | 30-82 | -10.3% |
| pin_price | early | 1-3 | -50.5% |
| pin_value | close | 338-365 | -10.3% |
| pin_price | close | 94-247 | -22.2% |

## Halves, quarters, team totals (forward, from their own grader)

| signal | when | record | ROI |
|---|---|---|---|
| follow_move | early | 26-15 | +15.1% |
| follow_move | close | 332-275 | +4.4% |
| fd_juice | close | 116-112 | -6.2% |
| pin_price | early | 16-25 | -8.5% |
| pin_value | early | 65-66 | -8.4% |
| fd_juice | early | 8-10 | -16.2% |
| pin_price | close | 19-35 | -19.8% |
| pin_value | close | 87-106 | -16.4% |
