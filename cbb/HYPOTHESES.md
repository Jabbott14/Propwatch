# CBB hypotheses

Generated 2026-12-29 23:47 UTC from 2030 graded games. Written by `hypotheses.py cbb`.

New ideas, frozen on a date, graded at the snapshot's own line and price, by market.
**DISCOVERY rows are in-sample** -- the idea was written after those games were
played. A strong DISCOVERY row is a reason to watch, never to bet. Only FORWARD rows
(games on or after the frozen date) can promote anything.

**Multiple comparisons:** 60 hypothesis x market cells, each at two timings.
At z>=1.65 chance alone lights up about 1 in 20.

**Sanity check:** `base_under` and `base_over` sit near 50% at -110, and `base_home`
near 50% on spreads. If they do not, the grader is wrong, not the market.

## FORWARD -- CLOSE

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 216-218-0 | 49.8 | 52.0 | -19.12 | -4.4 |
| total | base_over | 218-216-0 | 50.2 | 52.7 | -20.75 | -4.8 |
| total | pin_rlm_under | 40-27-0 | 59.7 | 52.0 | +9.79 | +14.6 |
| total | pin_rlm_over | 2-1-0 | 66.7 | 52.8 | +0.78 | +26.0 |
| total | money_delta_under | 58-62-0 | 48.3 | 52.1 | -8.79 | -7.3 |
| total | money_delta_over | 13-14-0 | 48.1 | 52.7 | -2.34 | -8.7 |
| total | consensus_gap_under | 22-6-0 | 78.6 | 52.6 | +13.89 | +49.6 |
| total | consensus_gap_over | 36-36-0 | 50.0 | 53.2 | -4.26 | -5.9 |
| total | rlm_ratio_under | 50-47-0 | 51.5 | 52.0 | -0.98 | -1.0 |
| total | rlm_ratio_over | 5-7-0 | 41.7 | 52.8 | -2.53 | -21.1 |
| total | fade_public_65 | 177-179-0 | 49.7 | 52.1 | -16.29 | -4.6 |
| total | fade_public_75 | 149-149-0 | 50.0 | 52.0 | -11.96 | -4.0 |
| total | sharp_buy_10 | 87-82-0 | 51.5 | 52.3 | -2.61 | -1.5 |
| total | sharp_buy_15 | 54-56-0 | 49.1 | 52.3 | -6.88 | -6.3 |
| total | fade65+sharp10 | 57-48-0 | 54.3 | 52.1 | +4.38 | +4.2 |
| total | fade65+pin | 58-40-0 | 59.2 | 52.1 | +13.12 | +13.4 |
| total | sharp10+pin | 43-29-0 | 59.7 | 52.4 | +10.06 | +14.0 |
| total | fade65+sharp10+pin | 25-16-0 | 61.0 | 52.1 | +6.97 | +17.0 |
| total | consensus_3 | 17-15-0 | 53.1 | 52.2 | +0.54 | +1.7 |
| total | consensus_4 | 2-0-0 | 100.0 | 52.9 | +1.78 | +88.9 |
| total | pin_gap_0.5 | 69-37-0 | 65.1 | 52.8 | +24.77 | +23.4 |
| total | pin_gap_1 | 28-12-0 | 70.0 | 52.8 | +13.04 | +32.6 |
| total | steam_2 | 34-33-0 | 50.7 | 52.4 | -2.18 | -3.3 |
| total | steam_3 | 7-7-0 | 50.0 | 52.3 | -0.63 | -4.5 |
| total | rlmq_pin | 3-1-0 | 75.0 | 51.8 | +1.81 | +45.3 |
| total | rlmq_nopin | 3-3-0 | 50.0 | 51.8 | -0.19 | -3.1 |
| total | rlmr_pin | 2-1-0 | 66.7 | 52.0 | +0.86 | +28.7 |
| total | rlmr_nopin | 3-2-0 | 60.0 | 52.2 | +0.73 | +14.6 |
| spread | base_home | 217-217-0 | 50.0 | 52.9 | -24.22 | -5.6 |
| spread | fade_public_65 | 74-63-0 | 54.0 | 52.1 | +5.02 | +3.7 |
| spread | fade_public_75 | 26-13-0 | 66.7 | 51.9 | +11.06 | +28.4 |
| spread | sharp_buy_10 | 107-109-0 | 49.5 | 52.3 | -11.43 | -5.3 |
| spread | sharp_buy_15 | 74-78-0 | 48.7 | 52.3 | -11.02 | -7.3 |
| spread | fade65+sharp10 | 19-20-0 | 48.7 | 52.0 | -2.69 | -6.9 |
| spread | fade65+pin | 28-19-0 | 59.6 | 52.2 | +6.59 | +14.0 |
| spread | sharp10+pin | 38-40-0 | 48.7 | 52.2 | -5.37 | -6.9 |
| spread | fade65+sharp10+pin | 8-8-0 | 50.0 | 52.0 | -0.69 | -4.3 |
| spread | consensus_3 | 5-7-0 | 41.7 | 52.3 | -2.57 | -21.4 |
| spread | pin_gap_0.5 | 45-37-0 | 54.9 | 53.3 | +2.47 | +3.0 |
| spread | pin_gap_1 | 12-4-0 | 75.0 | 53.5 | +6.51 | +40.7 |
| spread | rlmq_pin | 1-0-0 | 100.0 | 52.4 | +0.91 | +90.9 |
| spread | rlmq_nopin | 3-0-0 | 100.0 | 51.6 | +2.81 | +93.8 |
| spread | rlmr_pin | 2-0-0 | 100.0 | 52.2 | +1.84 | +91.8 |
| moneyline | base_home | 248-122-0 | 67.0 | 71.3 | -40.17 | -10.9 |
| moneyline | fade_public_65 | 74-277-0 | 21.1 | 25.0 | -100.93 | -28.8 |
| moneyline | fade_public_75 | 68-269-0 | 20.2 | 24.0 | -99.64 | -29.6 |
| moneyline | sharp_buy_10 | 39-69-0 | 36.1 | 38.3 | -6.25 | -5.8 |
| moneyline | sharp_buy_15 | 27-52-0 | 34.2 | 37.0 | -7.52 | -9.5 |
| moneyline | fade65+sharp10 | 28-53-0 | 34.6 | 31.8 | +1.61 | +2.0 |
| moneyline | fade65+pin | 20-57-0 | 26.0 | 32.0 | -1.64 | -2.1 |
| moneyline | sharp10+pin | 9-16-0 | 36.0 | 41.7 | -3.62 | -14.5 |
| moneyline | fade65+sharp10+pin | 6-13-0 | 31.6 | 36.8 | -2.82 | -14.8 |
| moneyline | consensus_3 | 5-19-0 | 20.8 | 31.5 | -4.09 | -17.0 |
| moneyline | consensus_4 | 1-0-0 | 100.0 | 53.1 | +0.88 | +88.5 |
| moneyline | rlmq_pin | 0-3-0 | 0.0 | 20.1 | -3.00 | -100.0 |
| moneyline | rlmq_nopin | 1-2-0 | 33.3 | 18.7 | +0.25 | +8.3 |
| moneyline | rlmr_pin | 0-1-0 | 0.0 | 28.6 | -1.00 | -100.0 |
| moneyline | rlmr_nopin | 1-2-0 | 33.3 | 33.4 | +0.25 | +8.3 |

## FORWARD -- EARLY

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 209-221-0 | 48.6 | 52.0 | -27.80 | -6.5 |
| total | base_over | 221-209-0 | 51.4 | 52.8 | -11.20 | -2.6 |
| total | money_delta_under | 3-2-0 | 60.0 | 51.7 | +0.77 | +15.4 |
| total | consensus_gap_under | 13-13-0 | 50.0 | 52.5 | -1.23 | -4.7 |
| total | consensus_gap_over | 32-34-0 | 48.5 | 52.9 | -5.31 | -8.1 |
| total | rlm_ratio_under | 7-3-0 | 70.0 | 52.1 | +3.42 | +34.2 |
| total | rlm_ratio_over | 1-1-0 | 50.0 | 53.5 | -0.13 | -6.5 |
| total | fade_public_65 | 26-29-0 | 47.3 | 52.1 | -5.01 | -9.1 |
| total | fade_public_75 | 19-22-0 | 46.3 | 52.1 | -4.53 | -11.0 |
| total | sharp_buy_10 | 15-11-0 | 57.7 | 52.4 | +2.63 | +10.1 |
| total | sharp_buy_15 | 8-5-0 | 61.5 | 52.5 | +2.28 | +17.5 |
| total | fade65+sharp10 | 9-5-0 | 64.3 | 52.3 | +3.15 | +22.5 |
| total | sharp10+pin | 0-2-0 | 0.0 | 53.4 | -2.00 | -100.0 |
| total | pin_gap_0.5 | 1-1-0 | 50.0 | 52.9 | -0.13 | -6.5 |
| total | pin_gap_1 | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| total | steam_2 | 37-26-0 | 58.7 | 52.5 | +7.45 | +11.8 |
| total | steam_3 | 0-1-0 | 0.0 | 53.5 | -1.00 | -100.0 |
| total | rlmq_nopin | 4-3-0 | 57.1 | 52.1 | +0.65 | +9.3 |
| total | rlmr_nopin | 3-2-0 | 60.0 | 52.5 | +0.70 | +13.9 |
| spread | base_home | 211-220-0 | 49.0 | 53.1 | -32.71 | -7.6 |
| spread | fade_public_65 | 1-3-0 | 25.0 | 52.0 | -2.04 | -51.0 |
| spread | sharp_buy_10 | 8-10-0 | 44.4 | 52.6 | -2.78 | -15.4 |
| spread | sharp_buy_15 | 5-4-0 | 55.6 | 52.3 | +0.63 | +7.0 |
| spread | sharp10+pin | 2-0-0 | 100.0 | 52.1 | +1.85 | +92.4 |
| spread | consensus_3 | 1-0-0 | 100.0 | 50.0 | +1.00 | +100.0 |
| spread | pin_gap_0.5 | 1-2-0 | 33.3 | 53.3 | -1.02 | -34.0 |
| spread | pin_gap_1 | 0-1-0 | 0.0 | 54.5 | -1.00 | -100.0 |
| spread | rlmq_nopin | 1-0-0 | 100.0 | 52.4 | +0.91 | +90.9 |
| moneyline | base_home | 235-121-0 | 66.0 | 70.3 | -38.12 | -10.7 |
| moneyline | fade_public_65 | 12-63-0 | 16.0 | 21.4 | -28.34 | -37.8 |
| moneyline | fade_public_75 | 10-63-0 | 13.7 | 20.8 | -30.66 | -42.0 |
| moneyline | sharp_buy_10 | 8-22-0 | 26.7 | 32.8 | -4.81 | -16.0 |
| moneyline | sharp_buy_15 | 7-18-0 | 28.0 | 31.8 | -1.57 | -6.3 |
| moneyline | fade65+sharp10 | 6-19-0 | 24.0 | 28.8 | -3.48 | -13.9 |
| moneyline | fade65+pin | 0-2-0 | 0.0 | 36.9 | -2.00 | -100.0 |
| moneyline | sharp10+pin | 0-2-0 | 0.0 | 48.1 | -2.00 | -100.0 |
| moneyline | fade65+sharp10+pin | 0-1-0 | 0.0 | 43.9 | -1.00 | -100.0 |
| moneyline | consensus_3 | 0-1-0 | 0.0 | 18.9 | -1.00 | -100.0 |
| moneyline | rlmq_nopin | 0-3-0 | 0.0 | 20.6 | -3.00 | -100.0 |
| moneyline | rlmr_nopin | 0-4-0 | 0.0 | 27.3 | -4.00 | -100.0 |

## DISCOVERY -- CLOSE

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 802-794-0 | 50.3 | 52.0 | -54.02 | -3.4 |
| total | base_over | 794-802-0 | 49.7 | 52.7 | -90.31 | -5.7 |
| total | pin_rlm_under | 145-130-0 | 52.7 | 52.0 | +3.71 | +1.3 |
| total | pin_rlm_over | 22-11-0 | 66.7 | 52.9 | +8.71 | +26.4 |
| total | money_delta_under | 272-241-0 | 53.0 | 52.0 | +9.64 | +1.9 |
| total | money_delta_over | 54-40-0 | 57.4 | 52.8 | +8.26 | +8.8 |
| total | consensus_gap_under | 71-51-0 | 58.2 | 52.5 | +13.29 | +10.9 |
| total | consensus_gap_over | 142-139-0 | 50.5 | 53.1 | -13.65 | -4.9 |
| total | rlm_ratio_under | 223-201-0 | 52.6 | 52.0 | +4.75 | +1.1 |
| total | rlm_ratio_over | 45-28-0 | 61.6 | 52.8 | +12.14 | +16.6 |
| total | fade_public_65 | 587-584-0 | 50.1 | 52.1 | -43.99 | -3.8 |
| total | fade_public_75 | 433-439-0 | 49.7 | 52.0 | -40.25 | -4.6 |
| total | sharp_buy_10 | 367-352-0 | 51.0 | 52.3 | -16.80 | -2.3 |
| total | sharp_buy_15 | 250-232-0 | 51.9 | 52.2 | -3.55 | -0.7 |
| total | fade65+sharp10 | 214-210-0 | 50.5 | 52.1 | -13.45 | -3.2 |
| total | fade65+pin | 211-207-0 | 50.5 | 52.1 | -12.82 | -3.1 |
| total | sharp10+pin | 177-163-0 | 52.1 | 52.2 | -1.24 | -0.4 |
| total | fade65+sharp10+pin | 109-92-0 | 54.2 | 52.1 | +8.05 | +4.0 |
| total | consensus_3 | 86-61-0 | 58.5 | 52.2 | +17.53 | +11.9 |
| total | consensus_4 | 10-4-0 | 71.4 | 52.9 | +4.95 | +35.4 |
| total | pin_gap_0.5 | 196-184-0 | 51.6 | 52.6 | -7.56 | -2.0 |
| total | pin_gap_1 | 77-71-0 | 52.0 | 52.8 | -2.10 | -1.4 |
| total | steam_2 | 155-157-0 | 49.7 | 52.3 | -15.86 | -5.1 |
| total | steam_3 | 40-44-0 | 47.6 | 52.3 | -7.55 | -9.0 |
| total | rlmq_pin | 160-163-0 | 49.5 | 52.0 | -15.73 | -4.9 |
| total | rlmq_nopin | 168-178-0 | 48.6 | 52.0 | -23.10 | -6.7 |
| total | rlmr_pin | 185-150-0 | 55.2 | 52.1 | +19.94 | +6.0 |
| total | rlmr_nopin | 133-130-0 | 50.6 | 52.1 | -8.16 | -3.1 |
| spread | base_home | 774-819-0 | 48.6 | 53.0 | -133.72 | -8.4 |
| spread | fade_public_65 | 284-254-0 | 52.8 | 52.3 | +5.19 | +1.0 |
| spread | fade_public_75 | 106-77-0 | 57.9 | 52.2 | +19.98 | +10.9 |
| spread | sharp_buy_10 | 391-374-0 | 51.1 | 52.6 | -21.53 | -2.8 |
| spread | sharp_buy_15 | 259-229-0 | 53.1 | 52.6 | +4.63 | +0.9 |
| spread | fade65+sharp10 | 79-63-0 | 55.6 | 52.5 | +8.38 | +5.9 |
| spread | fade65+pin | 83-76-0 | 52.2 | 52.2 | +0.23 | +0.1 |
| spread | sharp10+pin | 147-150-0 | 49.5 | 52.6 | -17.32 | -5.8 |
| spread | fade65+sharp10+pin | 31-24-0 | 56.4 | 52.5 | +4.20 | +7.6 |
| spread | consensus_3 | 24-22-0 | 52.2 | 52.9 | -0.63 | -1.4 |
| spread | consensus_4 | 1-1-0 | 50.0 | 54.5 | -0.17 | -8.3 |
| spread | pin_gap_0.5 | 170-167-0 | 50.4 | 53.3 | -17.96 | -5.3 |
| spread | pin_gap_1 | 36-40-0 | 47.4 | 54.1 | -9.53 | -12.5 |
| spread | rlmq_pin | 90-90-0 | 50.0 | 52.0 | -6.52 | -3.6 |
| spread | rlmq_nopin | 75-77-0 | 49.3 | 51.7 | -7.26 | -4.8 |
| spread | rlmr_pin | 66-63-0 | 51.2 | 52.3 | -2.97 | -2.3 |
| spread | rlmr_nopin | 36-45-0 | 44.4 | 52.1 | -12.15 | -15.0 |
| moneyline | base_home | 949-482-0 | 66.3 | 69.3 | -56.54 | -4.0 |
| moneyline | fade_public_65 | 361-970-0 | 27.1 | 27.5 | -176.01 | -13.2 |
| moneyline | fade_public_75 | 329-943-0 | 25.9 | 26.5 | -180.93 | -14.2 |
| moneyline | sharp_buy_10 | 180-361-0 | 33.3 | 36.9 | -51.69 | -9.6 |
| moneyline | sharp_buy_15 | 125-265-0 | 32.1 | 37.6 | -70.90 | -18.2 |
| moneyline | fade65+sharp10 | 128-296-0 | 30.2 | 32.1 | -28.91 | -6.8 |
| moneyline | fade65+pin | 119-192-0 | 38.3 | 34.6 | +48.45 | +15.6 |
| moneyline | sharp10+pin | 64-94-0 | 40.5 | 40.1 | +18.29 | +11.6 |
| moneyline | fade65+sharp10+pin | 48-76-0 | 38.7 | 35.9 | +23.63 | +19.1 |
| moneyline | consensus_3 | 33-94-0 | 26.0 | 30.2 | -22.39 | -17.6 |
| moneyline | consensus_4 | 3-10-0 | 23.1 | 36.9 | -6.52 | -50.2 |
| moneyline | rlmq_pin | 103-160-0 | 39.2 | 34.0 | +54.95 | +20.9 |
| moneyline | rlmq_nopin | 100-324-0 | 23.6 | 27.4 | -113.32 | -26.7 |
| moneyline | rlmr_pin | 77-131-0 | 37.0 | 34.6 | +38.84 | +18.7 |
| moneyline | rlmr_nopin | 58-195-0 | 22.9 | 29.4 | -76.57 | -30.3 |

## DISCOVERY -- EARLY

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 826-767-0 | 51.9 | 52.0 | -5.32 | -0.3 |
| total | base_over | 767-826-0 | 48.1 | 52.7 | -137.86 | -8.7 |
| total | money_delta_under | 7-3-0 | 70.0 | 52.6 | +3.30 | +33.0 |
| total | money_delta_over | 2-1-0 | 66.7 | 52.8 | +0.78 | +26.0 |
| total | consensus_gap_under | 90-82-0 | 52.3 | 52.2 | +0.16 | +0.1 |
| total | consensus_gap_over | 98-100-0 | 49.5 | 53.0 | -13.11 | -6.6 |
| total | rlm_ratio_under | 21-9-0 | 70.0 | 52.2 | +10.26 | +34.2 |
| total | rlm_ratio_over | 1-1-0 | 50.0 | 52.4 | -0.05 | -2.4 |
| total | fade_public_65 | 73-72-0 | 50.3 | 52.3 | -5.18 | -3.6 |
| total | fade_public_75 | 56-61-0 | 47.9 | 52.3 | -9.77 | -8.3 |
| total | sharp_buy_10 | 37-24-0 | 60.7 | 52.3 | +9.85 | +16.1 |
| total | sharp_buy_15 | 27-18-0 | 60.0 | 52.4 | +6.63 | +14.7 |
| total | fade65+sharp10 | 21-11-0 | 65.6 | 52.3 | +8.26 | +25.8 |
| total | fade65+pin | 1-0-0 | 100.0 | 51.2 | +0.95 | +95.2 |
| total | consensus_3 | 1-0-0 | 100.0 | 52.4 | +0.91 | +90.9 |
| total | pin_gap_0.5 | 6-10-0 | 37.5 | 52.4 | -4.46 | -27.9 |
| total | pin_gap_1 | 1-4-0 | 20.0 | 52.6 | -3.09 | -61.8 |
| total | steam_2 | 118-138-0 | 46.1 | 52.4 | -30.60 | -12.0 |
| total | steam_3 | 17-24-0 | 41.5 | 52.4 | -8.60 | -21.0 |
| total | rlmq_pin | 0-3-0 | 0.0 | 52.4 | -3.00 | -100.0 |
| total | rlmq_nopin | 36-29-0 | 55.4 | 52.1 | +4.08 | +6.3 |
| total | rlmr_nopin | 27-12-0 | 69.2 | 52.2 | +12.81 | +32.8 |
| spread | base_home | 771-819-0 | 48.5 | 53.0 | -134.30 | -8.4 |
| spread | fade_public_65 | 13-15-0 | 46.4 | 51.8 | -2.85 | -10.2 |
| spread | fade_public_75 | 6-7-0 | 46.2 | 51.5 | -1.30 | -10.0 |
| spread | sharp_buy_10 | 15-9-0 | 62.5 | 52.5 | +4.56 | +19.0 |
| spread | sharp_buy_15 | 10-6-0 | 62.5 | 52.3 | +3.15 | +19.7 |
| spread | fade65+sharp10 | 4-4-0 | 50.0 | 52.1 | -0.30 | -3.7 |
| spread | pin_gap_0.5 | 3-8-0 | 27.3 | 53.4 | -5.41 | -49.2 |
| spread | pin_gap_1 | 0-4-0 | 0.0 | 53.9 | -4.00 | -100.0 |
| spread | rlmq_pin | 1-0-0 | 100.0 | 52.4 | +0.91 | +90.9 |
| spread | rlmq_nopin | 5-4-0 | 55.6 | 52.2 | +0.56 | +6.2 |
| spread | rlmr_pin | 1-0-0 | 100.0 | 50.0 | +1.00 | +100.0 |
| spread | rlmr_nopin | 3-4-0 | 42.9 | 51.3 | -1.16 | -16.5 |
| moneyline | base_home | 931-482-0 | 65.9 | 69.1 | -62.09 | -4.4 |
| moneyline | fade_public_65 | 67-178-0 | 27.3 | 27.0 | +0.42 | +0.2 |
| moneyline | fade_public_75 | 65-172-0 | 27.4 | 26.2 | +4.35 | +1.8 |
| moneyline | sharp_buy_10 | 25-47-0 | 34.7 | 32.5 | +7.09 | +9.8 |
| moneyline | sharp_buy_15 | 18-38-0 | 32.1 | 33.1 | +5.71 | +10.2 |
| moneyline | fade65+sharp10 | 19-42-0 | 31.1 | 28.5 | +7.48 | +12.3 |
| moneyline | fade65+pin | 1-3-0 | 25.0 | 40.7 | -2.07 | -51.9 |
| moneyline | sharp10+pin | 1-2-0 | 33.3 | 49.1 | -1.07 | -35.8 |
| moneyline | fade65+sharp10+pin | 1-2-0 | 33.3 | 49.1 | -1.07 | -35.8 |
| moneyline | consensus_3 | 0-1-0 | 0.0 | 37.9 | -1.00 | -100.0 |
| moneyline | rlmq_pin | 1-1-0 | 50.0 | 52.5 | -0.12 | -5.8 |
| moneyline | rlmq_nopin | 42-82-0 | 33.9 | 31.7 | +14.69 | +11.8 |
| moneyline | rlmr_pin | 1-2-0 | 33.3 | 49.1 | -1.07 | -35.8 |
| moneyline | rlmr_nopin | 27-37-0 | 42.2 | 31.1 | +34.00 | +53.1 |

## Definitions

| hypothesis | frozen | markets | rule |
|---|---|---|---|
| base_under | 2026-12-13 | total | every under (base rate) |
| base_over | 2026-12-13 | total | every over (base rate) |
| base_home | 2026-12-13 | spread, moneyline | every home side (base rate) |
| pin_rlm_under | 2026-12-13 | total | pin_rlm when it says under |
| pin_rlm_over | 2026-12-13 | total | pin_rlm when it says over |
| money_delta_under | 2026-12-13 | total | money_delta when it says under |
| money_delta_over | 2026-12-13 | total | money_delta when it says over |
| consensus_gap_under | 2026-12-13 | total | consensus_gap when it says under |
| consensus_gap_over | 2026-12-13 | total | consensus_gap when it says over |
| rlm_ratio_under | 2026-12-13 | total | rlm_ratio when it says under |
| rlm_ratio_over | 2026-12-13 | total | rlm_ratio when it says over |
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
| pin_gap_0.5 | 2026-12-15 | total, spread | Pinnacle moved toward a side and FanDuel is still >= 0.5 better there (PIN-GAP) |
| pin_gap_1 | 2026-12-15 | total, spread | same, >= 1 point |
| steam_2 | 2026-12-13 | total | 2+ other books moved the total one way, none the other -- follow (market-wide repricing) |
| steam_3 | 2026-12-13 | total | same, 3+ books |
| rlmq_pin | 2026-12-25 | total, spread, moneyline | rlm_quiet AND Pinnacle moved the same way (copied move) |
| rlmq_nopin | 2026-12-25 | total, spread, moneyline | rlm_quiet and Pinnacle did NOT move that way (unbacked move / head-fake shape) |
| rlmr_pin | 2026-12-25 | total, spread, moneyline | rlm_ratio AND Pinnacle moved the same way (control) |
| rlmr_nopin | 2026-12-25 | total, spread, moneyline | rlm_ratio and Pinnacle did NOT move that way (control) |
