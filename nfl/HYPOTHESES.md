# NFL hypotheses

Generated 2026-12-15 02:50 UTC from 99 graded games. Written by `hypotheses.py nfl`.

New ideas, frozen on a date, graded at the snapshot's own line and price, by market.
**DISCOVERY rows are in-sample** -- the idea was written after those games were
played. A strong DISCOVERY row is a reason to watch, never to bet. Only FORWARD rows
(games on or after the frozen date) can promote anything.

**Multiple comparisons:** 47 hypothesis x market cells, each at two timings.
At z>=1.65 chance alone lights up about 1 in 20.

**Sanity check:** `base_under` and `base_over` sit near 50% at -110, and `base_home`
near 50% on spreads. If they do not, the grader is wrong, not the market.

Weather records held: 100 (34 dome, 54 observed, 12 forecast). Graded games use OBSERVED weather, which is slightly better than a bettor had at kickoff.

## FORWARD -- CLOSE

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 3-10-0 | 23.1 | 52.5 | -7.27 | -55.9 |
| total | base_over | 10-3-0 | 76.9 | 52.2 | +6.18 | +47.5 |
| total | pin_move_under | 2-3-0 | 40.0 | 52.5 | -1.18 | -23.6 |
| total | pin_move_over | 4-0-0 | 100.0 | 51.5 | +3.77 | +94.3 |
| total | follow_move_under | 1-5-0 | 16.7 | 52.3 | -4.09 | -68.2 |
| total | follow_move_over | 4-0-0 | 100.0 | 51.5 | +3.77 | +94.3 |
| total | rlm_under | 1-5-0 | 16.7 | 52.3 | -4.09 | -68.2 |
| total | rlm_quiet_under | 1-5-0 | 16.7 | 52.3 | -4.09 | -68.2 |
| total | pin_rlm_under | 0-1-0 | 0.0 | 52.4 | -1.00 | -100.0 |
| total | fade_public_65 | 3-5-0 | 37.5 | 52.3 | -2.27 | -28.4 |
| total | fade_public_75 | 2-2-0 | 50.0 | 52.1 | -0.18 | -4.5 |
| total | sharp_buy_10 | 3-2-0 | 60.0 | 52.1 | +0.73 | +14.5 |
| total | sharp_buy_15 | 1-1-0 | 50.0 | 52.4 | -0.09 | -4.5 |
| total | fade65+sharp10 | 0-2-0 | 0.0 | 51.8 | -2.00 | -100.0 |
| total | fade65+pin | 2-2-0 | 50.0 | 52.3 | -0.18 | -4.5 |
| total | sharp10+pin | 2-1-0 | 66.7 | 52.4 | +0.82 | +27.3 |
| total | fade65+sharp10+pin | 0-1-0 | 0.0 | 52.4 | -1.00 | -100.0 |
| total | consensus_3 | 1-5-0 | 16.7 | 52.3 | -4.09 | -68.2 |
| total | consensus_4 | 0-3-0 | 0.0 | 52.6 | -3.00 | -100.0 |
| total | wind15_under | 0-1-0 | 0.0 | 52.4 | -1.00 | -100.0 |
| total | dome_over | 2-0-0 | 100.0 | 52.0 | +1.85 | +92.3 |
| total | wind15+pin_under | 0-1-0 | 0.0 | 52.4 | -1.00 | -100.0 |
| spread | base_home | 8-5-0 | 61.5 | 52.2 | +2.35 | +18.1 |
| spread | fade_public_65 | 5-2-0 | 71.4 | 52.2 | +2.70 | +38.5 |
| spread | fade_public_75 | 2-0-0 | 100.0 | 51.8 | +1.86 | +93.1 |
| spread | sharp_buy_10 | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| spread | sharp_buy_15 | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| spread | fade65+pin | 2-1-0 | 66.7 | 52.7 | +0.86 | +28.7 |
| spread | consensus_3 | 3-2-0 | 60.0 | 51.9 | +0.86 | +17.2 |
| spread | consensus_4 | 2-2-0 | 50.0 | 52.4 | -0.14 | -3.5 |
| moneyline | base_home | 7-6-0 | 53.8 | 57.2 | -1.92 | -14.7 |
| moneyline | fade_public_65 | 4-8-0 | 33.3 | 34.5 | -2.90 | -24.2 |
| moneyline | fade_public_75 | 4-8-0 | 33.3 | 34.5 | -2.90 | -24.2 |
| moneyline | sharp_buy_10 | 2-4-0 | 33.3 | 35.7 | -1.50 | -25.0 |
| moneyline | sharp_buy_15 | 1-0-0 | 100.0 | 42.0 | +1.38 | +138.0 |
| moneyline | fade65+sharp10 | 1-3-0 | 25.0 | 27.8 | -1.62 | -40.5 |
| moneyline | fade65+pin | 3-4-0 | 42.9 | 34.6 | -0.22 | -3.1 |
| moneyline | sharp10+pin | 1-2-0 | 33.3 | 30.2 | -0.62 | -20.7 |
| moneyline | fade65+sharp10+pin | 1-2-0 | 33.3 | 30.2 | -0.62 | -20.7 |
| moneyline | consensus_3 | 3-2-0 | 60.0 | 36.4 | +1.78 | +35.6 |
| moneyline | consensus_4 | 3-2-0 | 60.0 | 36.4 | +1.78 | +35.6 |

## FORWARD -- EARLY

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 4-9-0 | 30.8 | 53.0 | -5.48 | -42.1 |
| total | base_over | 9-4-0 | 69.2 | 51.7 | +4.40 | +33.9 |
| total | pin_move_under | 1-1-0 | 50.0 | 52.9 | -0.13 | -6.5 |
| total | pin_move_over | 1-0-0 | 100.0 | 51.0 | +0.96 | +96.2 |
| total | fade_public_65 | 3-8-0 | 27.3 | 52.9 | -5.31 | -48.3 |
| total | fade_public_75 | 1-4-0 | 20.0 | 52.4 | -3.13 | -62.6 |
| total | sharp_buy_10 | 2-1-0 | 66.7 | 53.2 | +0.78 | +26.0 |
| total | sharp_buy_15 | 0-1-0 | 0.0 | 53.7 | -1.00 | -100.0 |
| total | fade65+sharp10 | 1-1-0 | 50.0 | 53.6 | -0.13 | -6.5 |
| total | fade65+pin | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| total | wind15_under | 0-1-0 | 0.0 | 53.7 | -1.00 | -100.0 |
| total | dome_over | 1-1-0 | 50.0 | 50.6 | -0.05 | -2.4 |
| spread | base_home | 8-5-0 | 61.5 | 52.1 | +2.33 | +17.9 |
| spread | fade_public_65 | 5-1-0 | 83.3 | 53.1 | +3.44 | +57.3 |
| spread | fade_public_75 | 3-0-0 | 100.0 | 53.1 | +2.65 | +88.4 |
| spread | sharp_buy_10 | 3-1-0 | 75.0 | 52.5 | +1.70 | +42.6 |
| spread | sharp_buy_15 | 2-0-0 | 100.0 | 52.7 | +1.80 | +89.8 |
| spread | fade65+pin | 2-0-0 | 100.0 | 52.4 | +1.82 | +90.9 |
| spread | sharp10+pin | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| spread | consensus_3 | 3-0-0 | 100.0 | 53.1 | +2.65 | +88.4 |
| spread | consensus_4 | 2-0-0 | 100.0 | 52.4 | +1.82 | +90.9 |
| moneyline | base_home | 7-6-0 | 53.8 | 57.1 | -1.85 | -14.2 |
| moneyline | fade_public_65 | 5-8-0 | 38.5 | 35.5 | -1.56 | -12.0 |
| moneyline | fade_public_75 | 4-8-0 | 33.3 | 34.5 | -2.66 | -22.2 |
| moneyline | sharp_buy_10 | 3-2-0 | 60.0 | 39.1 | +1.76 | +35.2 |
| moneyline | sharp_buy_15 | 2-0-0 | 100.0 | 43.0 | +2.66 | +133.0 |
| moneyline | fade65+sharp10 | 3-2-0 | 60.0 | 39.1 | +1.76 | +35.2 |
| moneyline | fade65+pin | 3-3-0 | 50.0 | 39.2 | +1.10 | +18.3 |
| moneyline | sharp10+pin | 1-0-0 | 100.0 | 41.3 | +1.42 | +142.0 |
| moneyline | fade65+sharp10+pin | 1-0-0 | 100.0 | 41.3 | +1.42 | +142.0 |

## DISCOVERY -- CLOSE

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 41-45-0 | 47.7 | 52.4 | -7.73 | -9.0 |
| total | base_over | 45-41-0 | 52.3 | 52.3 | +0.09 | +0.1 |
| total | pin_move_under | 21-10-0 | 67.7 | 52.5 | +8.93 | +28.8 |
| total | pin_move_over | 21-10-0 | 67.7 | 52.6 | +9.11 | +29.4 |
| total | follow_move_under | 19-9-0 | 67.9 | 52.5 | +8.20 | +29.3 |
| total | follow_move_over | 16-7-0 | 69.6 | 52.4 | +7.70 | +33.5 |
| total | rlm_under | 16-8-0 | 66.7 | 52.5 | +6.50 | +27.1 |
| total | rlm_over | 1-1-0 | 50.0 | 52.2 | -0.07 | -3.7 |
| total | rlm_quiet_under | 14-6-0 | 70.0 | 52.4 | +6.72 | +33.6 |
| total | rlm_quiet_over | 1-1-0 | 50.0 | 52.2 | -0.07 | -3.7 |
| total | pin_rlm_under | 7-2-0 | 77.8 | 52.8 | +4.28 | +47.5 |
| total | fade_public_65 | 28-33-0 | 45.9 | 52.5 | -7.71 | -12.6 |
| total | fade_public_75 | 10-15-0 | 40.0 | 52.5 | -5.97 | -23.9 |
| total | sharp_buy_10 | 8-10-0 | 44.4 | 52.5 | -2.83 | -15.7 |
| total | sharp_buy_15 | 3-2-0 | 60.0 | 52.6 | +0.70 | +14.1 |
| total | fade65+sharp10 | 2-3-0 | 40.0 | 52.7 | -1.24 | -24.9 |
| total | fade65+pin | 20-9-0 | 69.0 | 52.5 | +9.07 | +31.3 |
| total | sharp10+pin | 5-2-0 | 71.4 | 52.3 | +2.56 | +36.5 |
| total | fade65+sharp10+pin | 1-1-0 | 50.0 | 52.4 | -0.09 | -4.5 |
| total | consensus_3 | 17-9-0 | 65.4 | 52.4 | +6.43 | +24.7 |
| total | consensus_4 | 17-7-0 | 70.8 | 52.4 | +8.43 | +35.1 |
| total | wind15_under | 2-0-0 | 100.0 | 52.2 | +1.83 | +91.6 |
| total | precip_under | 8-4-0 | 66.7 | 52.6 | +3.31 | +27.6 |
| total | dome_over | 20-12-0 | 62.5 | 52.3 | +6.14 | +19.2 |
| total | wind15+pin_under | 2-0-0 | 100.0 | 52.2 | +1.83 | +91.6 |
| spread | base_home | 42-43-1 | 49.4 | 52.3 | -4.87 | -5.7 |
| spread | fade_public_65 | 14-30-0 | 31.8 | 52.0 | -16.98 | -38.6 |
| spread | fade_public_75 | 4-15-0 | 21.1 | 52.2 | -11.28 | -59.4 |
| spread | sharp_buy_10 | 4-10-0 | 28.6 | 51.5 | -6.22 | -44.4 |
| spread | sharp_buy_15 | 1-7-0 | 12.5 | 52.0 | -6.13 | -76.6 |
| spread | fade65+sharp10 | 1-7-0 | 12.5 | 51.6 | -6.05 | -75.6 |
| spread | fade65+pin | 6-14-0 | 30.0 | 51.8 | -8.40 | -42.0 |
| spread | sharp10+pin | 1-3-0 | 25.0 | 51.2 | -2.05 | -51.2 |
| spread | fade65+sharp10+pin | 1-2-0 | 33.3 | 50.8 | -1.05 | -34.9 |
| spread | consensus_3 | 7-22-1 | 24.1 | 51.7 | -15.32 | -51.1 |
| spread | consensus_4 | 5-17-0 | 22.7 | 51.6 | -12.23 | -55.6 |
| moneyline | base_home | 48-38-0 | 55.8 | 55.8 | -1.89 | -2.2 |
| moneyline | fade_public_65 | 21-61-0 | 25.6 | 32.2 | -19.83 | -24.2 |
| moneyline | fade_public_75 | 17-56-0 | 23.3 | 30.5 | -19.85 | -27.2 |
| moneyline | sharp_buy_10 | 8-13-0 | 38.1 | 34.4 | +0.19 | +0.9 |
| moneyline | sharp_buy_15 | 8-9-0 | 47.1 | 33.2 | +4.19 | +24.6 |
| moneyline | fade65+sharp10 | 7-13-0 | 35.0 | 33.5 | -0.74 | -3.7 |
| moneyline | fade65+pin | 9-22-0 | 29.0 | 35.3 | -6.36 | -20.5 |
| moneyline | sharp10+pin | 2-5-0 | 28.6 | 37.0 | -2.76 | -39.4 |
| moneyline | fade65+sharp10+pin | 2-5-0 | 28.6 | 37.0 | -2.76 | -39.4 |
| moneyline | consensus_3 | 8-30-0 | 21.1 | 33.9 | -15.32 | -40.3 |
| moneyline | consensus_4 | 8-20-0 | 28.6 | 34.8 | -5.32 | -19.0 |

## DISCOVERY -- EARLY

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 40-38-0 | 51.3 | 52.4 | -1.51 | -1.9 |
| total | base_over | 38-40-0 | 48.7 | 52.3 | -5.21 | -6.7 |
| total | pin_move_under | 5-7-0 | 41.7 | 52.8 | -2.54 | -21.2 |
| total | pin_move_over | 3-6-0 | 33.3 | 52.5 | -3.23 | -35.9 |
| total | follow_move_over | 0-1-0 | 0.0 | 51.2 | -1.00 | -100.0 |
| total | pin_rlm_under | 1-0-0 | 100.0 | 51.2 | +0.95 | +95.2 |
| total | fade_public_65 | 23-32-0 | 41.8 | 52.4 | -10.99 | -20.0 |
| total | fade_public_75 | 15-18-0 | 45.5 | 52.5 | -4.26 | -12.9 |
| total | sharp_buy_10 | 13-11-0 | 54.2 | 52.5 | +0.63 | +2.6 |
| total | sharp_buy_15 | 7-6-0 | 53.8 | 52.5 | +0.23 | +1.7 |
| total | fade65+sharp10 | 4-3-0 | 57.1 | 52.4 | +0.56 | +8.1 |
| total | fade65+pin | 3-8-0 | 27.3 | 52.9 | -5.27 | -47.9 |
| total | sharp10+pin | 2-0-0 | 100.0 | 52.6 | +1.80 | +90.1 |
| total | wind15_under | 2-0-0 | 100.0 | 51.4 | +1.89 | +94.6 |
| total | precip_under | 8-2-0 | 80.0 | 52.1 | +5.39 | +53.9 |
| total | dome_over | 17-13-0 | 56.7 | 52.2 | +2.61 | +8.7 |
| total | wind15+pin_under | 1-0-0 | 100.0 | 52.8 | +0.89 | +89.3 |
| spread | base_home | 39-38-1 | 50.6 | 52.6 | -3.05 | -3.9 |
| spread | fade_public_65 | 17-29-1 | 37.0 | 52.4 | -13.52 | -28.8 |
| spread | fade_public_75 | 10-12-0 | 45.5 | 52.8 | -3.02 | -13.7 |
| spread | sharp_buy_10 | 15-8-0 | 65.2 | 52.8 | +5.35 | +23.3 |
| spread | sharp_buy_15 | 6-5-0 | 54.5 | 52.9 | +0.24 | +2.2 |
| spread | fade65+sharp10 | 2-2-0 | 50.0 | 53.5 | -0.33 | -8.3 |
| spread | fade65+pin | 2-1-0 | 66.7 | 51.9 | +0.79 | +26.2 |
| spread | sharp10+pin | 2-0-0 | 100.0 | 52.9 | +1.78 | +88.9 |
| spread | consensus_3 | 4-10-0 | 28.6 | 51.6 | -6.24 | -44.6 |
| spread | consensus_4 | 0-2-0 | 0.0 | 50.6 | -2.00 | -100.0 |
| moneyline | base_home | 42-36-0 | 53.8 | 54.5 | -2.14 | -2.7 |
| moneyline | fade_public_65 | 20-55-0 | 26.7 | 31.9 | -16.43 | -21.9 |
| moneyline | fade_public_75 | 14-53-0 | 20.9 | 30.4 | -22.01 | -32.9 |
| moneyline | sharp_buy_10 | 8-13-0 | 38.1 | 40.7 | -2.84 | -13.5 |
| moneyline | sharp_buy_15 | 6-10-0 | 37.5 | 37.9 | -2.98 | -18.7 |
| moneyline | fade65+sharp10 | 5-12-0 | 29.4 | 35.4 | -4.14 | -24.4 |
| moneyline | fade65+pin | 4-4-0 | 50.0 | 35.7 | +6.78 | +84.8 |
| moneyline | sharp10+pin | 1-2-0 | 33.3 | 48.5 | -1.35 | -45.0 |
| moneyline | fade65+sharp10+pin | 0-2-0 | 0.0 | 42.4 | -2.00 | -100.0 |
| moneyline | consensus_3 | 0-1-0 | 0.0 | 21.7 | -1.00 | -100.0 |

## Definitions

| hypothesis | frozen | markets | rule |
|---|---|---|---|
| base_under | 2026-12-13 | total | every under (base rate) |
| base_over | 2026-12-13 | total | every over (base rate) |
| base_home | 2026-12-13 | spread, moneyline | every home side (base rate) |
| pin_move_under | 2026-12-13 | total | pin_move when it says under |
| pin_move_over | 2026-12-13 | total | pin_move when it says over |
| follow_move_under | 2026-12-13 | total | follow_move when it says under |
| follow_move_over | 2026-12-13 | total | follow_move when it says over |
| rlm_under | 2026-12-13 | total | rlm when it says under |
| rlm_over | 2026-12-13 | total | rlm when it says over |
| rlm_quiet_under | 2026-12-13 | total | rlm_quiet when it says under |
| rlm_quiet_over | 2026-12-13 | total | rlm_quiet when it says over |
| pin_rlm_under | 2026-12-13 | total | pin_rlm when it says under |
| pin_rlm_over | 2026-12-13 | total | pin_rlm when it says over |
| fade_public_65 | 2026-12-13 | total, spread, moneyline | against a side with >=65% of tickets |
| fade_public_75 | 2026-12-13 | total, spread, moneyline | against a side with >=75% of tickets |
| sharp_buy_10 | 2026-12-13 | total, spread, moneyline | money% - tickets% >= 10 on a side |
| sharp_buy_15 | 2026-12-13 | total, spread, moneyline | money% - tickets% >= 15 on a side |
| fade65+sharp10 | 2026-12-13 | total, spread, moneyline | fade >=65% public AND money-ticket gap >=10 on our side |
| fade65+pin | 2026-12-13 | total, spread, moneyline | fade >=65% public AND Pinnacle moved to our side |
| sharp10+pin | 2026-12-13 | total, spread, moneyline | money-ticket gap >=10 AND Pinnacle moved to that side |
| fade65+sharp10+pin | 2026-12-13 | total, spread, moneyline | all three: fade public, sharp money, Pinnacle moved |
| consensus_3 | 2026-12-13 | total, spread, moneyline | >=3 core signals agree, 0 against |
| consensus_4 | 2026-12-13 | total, spread, moneyline | >=4 core signals agree, 0 against |
| steam_2 | 2026-12-13 | total | 2+ other books moved the total one way, none the other -- follow (market-wide repricing) |
| steam_3 | 2026-12-13 | total | same, 3+ books |
| wind15_under | 2026-12-13 | total | outdoor, sustained wind >=15 mph at kickoff -- under (passing and kicking suffer) |
| wind20_under | 2026-12-13 | total | same, >=20 mph |
| cold25_under | 2026-12-13 | total | outdoor, <=25F -- under |
| precip_under | 2026-12-13 | total | outdoor, measurable precipitation in the first 3 hours -- under |
| dome_over | 2026-12-13 | total | dome or closed roof -- over (base-rate check) |
| wind15+pin_under | 2026-12-13 | total | wind >=15 mph AND Pinnacle moved the total down |
