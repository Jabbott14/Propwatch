# CBB hypotheses

Generated 2026-12-31 23:57 UTC from 2147 graded games. Written by `hypotheses.py cbb`.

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
| total | base_under | 272-279-0 | 49.4 | 52.0 | -28.59 | -5.2 |
| total | base_over | 279-272-0 | 50.6 | 52.7 | -22.11 | -4.0 |
| total | pin_rlm_under | 50-31-0 | 61.7 | 52.0 | +14.95 | +18.5 |
| total | pin_rlm_over | 3-2-0 | 60.0 | 52.8 | +0.69 | +13.8 |
| total | money_delta_under | 81-86-0 | 48.5 | 52.1 | -11.69 | -7.0 |
| total | money_delta_over | 19-19-0 | 50.0 | 52.7 | -2.00 | -5.3 |
| total | consensus_gap_under | 26-8-0 | 76.5 | 52.7 | +15.45 | +45.4 |
| total | consensus_gap_over | 43-47-0 | 47.8 | 53.2 | -9.13 | -10.1 |
| total | rlm_ratio_under | 62-54-0 | 53.4 | 52.0 | +3.10 | +2.7 |
| total | rlm_ratio_over | 8-8-0 | 50.0 | 52.8 | -0.85 | -5.3 |
| total | fade_public_65 | 217-221-0 | 49.5 | 52.1 | -21.49 | -4.9 |
| total | fade_public_75 | 179-180-0 | 49.9 | 52.0 | -15.32 | -4.3 |
| total | sharp_buy_10 | 116-107-0 | 52.0 | 52.3 | -1.35 | -0.6 |
| total | sharp_buy_15 | 73-70-0 | 51.0 | 52.3 | -3.71 | -2.6 |
| total | fade65+sharp10 | 73-58-0 | 55.7 | 52.1 | +9.02 | +6.9 |
| total | fade65+pin | 72-50-0 | 59.0 | 52.1 | +16.12 | +13.2 |
| total | sharp10+pin | 58-39-0 | 59.8 | 52.4 | +13.58 | +14.0 |
| total | fade65+sharp10+pin | 31-20-0 | 60.8 | 52.1 | +8.47 | +16.6 |
| total | consensus_3 | 23-15-0 | 60.5 | 52.3 | +5.96 | +15.7 |
| total | consensus_4 | 2-0-0 | 100.0 | 52.9 | +1.78 | +88.9 |
| total | pin_gap_0.5 | 87-51-0 | 63.0 | 52.8 | +26.77 | +19.4 |
| total | pin_gap_1 | 39-17-0 | 69.6 | 52.8 | +17.81 | +31.8 |
| total | steam_2 | 47-38-0 | 55.3 | 52.3 | +4.87 | +5.7 |
| total | steam_3 | 8-8-0 | 50.0 | 52.2 | -0.72 | -4.5 |
| total | rlmq_pin | 10-7-0 | 58.8 | 51.6 | +2.43 | +14.3 |
| total | rlmq_nopin | 13-11-0 | 54.2 | 52.0 | +1.04 | +4.3 |
| total | rlmr_pin | 11-4-0 | 73.3 | 52.1 | +6.13 | +40.9 |
| total | rlmr_nopin | 9-7-0 | 56.2 | 52.2 | +1.23 | +7.7 |
| spread | base_home | 275-276-0 | 49.9 | 53.0 | -32.32 | -5.9 |
| spread | fade_public_65 | 105-87-0 | 54.7 | 52.1 | +8.93 | +4.6 |
| spread | fade_public_75 | 41-25-0 | 62.1 | 52.1 | +12.48 | +18.9 |
| spread | sharp_buy_10 | 144-140-0 | 50.7 | 52.3 | -8.88 | -3.1 |
| spread | sharp_buy_15 | 98-98-0 | 50.0 | 52.3 | -9.24 | -4.7 |
| spread | fade65+sharp10 | 36-31-0 | 53.7 | 52.2 | +1.65 | +2.5 |
| spread | fade65+pin | 39-23-0 | 62.9 | 52.2 | +12.51 | +20.2 |
| spread | sharp10+pin | 51-46-0 | 52.6 | 52.3 | +0.49 | +0.5 |
| spread | fade65+sharp10+pin | 16-9-0 | 64.0 | 52.3 | +5.49 | +22.0 |
| spread | consensus_3 | 10-7-0 | 58.8 | 52.4 | +1.91 | +11.2 |
| spread | pin_gap_0.5 | 59-45-0 | 56.7 | 53.3 | +6.76 | +6.5 |
| spread | pin_gap_1 | 18-7-0 | 72.0 | 53.7 | +8.63 | +34.5 |
| spread | rlmq_pin | 4-4-0 | 50.0 | 51.3 | -0.25 | -3.1 |
| spread | rlmq_nopin | 12-5-0 | 70.6 | 51.4 | +6.23 | +36.7 |
| spread | rlmr_pin | 12-2-0 | 85.7 | 52.5 | +8.84 | +63.1 |
| spread | rlmr_nopin | 5-5-0 | 50.0 | 51.9 | -0.46 | -4.6 |
| moneyline | base_home | 315-161-0 | 66.2 | 70.5 | -51.33 | -10.8 |
| moneyline | fade_public_65 | 101-352-0 | 22.3 | 25.5 | -119.69 | -26.4 |
| moneyline | fade_public_75 | 91-341-0 | 21.1 | 24.4 | -119.59 | -27.7 |
| moneyline | sharp_buy_10 | 47-87-0 | 35.1 | 38.4 | -4.67 | -3.5 |
| moneyline | sharp_buy_15 | 33-67-0 | 33.0 | 37.2 | -4.68 | -4.7 |
| moneyline | fade65+sharp10 | 34-69-0 | 33.0 | 32.6 | +3.80 | +3.7 |
| moneyline | fade65+pin | 30-69-0 | 30.3 | 32.3 | +5.82 | +5.9 |
| moneyline | sharp10+pin | 12-20-0 | 37.5 | 41.5 | -0.62 | -1.9 |
| moneyline | fade65+sharp10+pin | 8-16-0 | 33.3 | 36.3 | +0.38 | +1.6 |
| moneyline | consensus_3 | 9-25-0 | 26.5 | 31.1 | -4.05 | -11.9 |
| moneyline | consensus_4 | 2-2-0 | 50.0 | 38.9 | +0.08 | +2.1 |
| moneyline | rlmq_pin | 9-12-0 | 42.9 | 32.1 | +2.46 | +11.7 |
| moneyline | rlmq_nopin | 7-22-0 | 24.1 | 25.7 | -4.24 | -14.6 |
| moneyline | rlmr_pin | 5-8-0 | 38.5 | 31.5 | +0.94 | +7.2 |
| moneyline | rlmr_nopin | 4-11-0 | 26.7 | 33.2 | +1.07 | +7.1 |

## FORWARD -- EARLY

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 263-284-0 | 48.1 | 52.0 | -40.70 | -7.4 |
| total | base_over | 284-263-0 | 51.9 | 52.8 | -8.61 | -1.6 |
| total | money_delta_under | 3-2-0 | 60.0 | 51.7 | +0.77 | +15.4 |
| total | consensus_gap_under | 16-18-0 | 47.1 | 52.5 | -3.50 | -10.3 |
| total | consensus_gap_over | 43-48-0 | 47.3 | 52.9 | -9.51 | -10.5 |
| total | rlm_ratio_under | 8-4-0 | 66.7 | 52.3 | +3.29 | +27.4 |
| total | rlm_ratio_over | 1-1-0 | 50.0 | 53.5 | -0.13 | -6.5 |
| total | fade_public_65 | 28-31-0 | 47.5 | 52.1 | -5.19 | -8.8 |
| total | fade_public_75 | 20-23-0 | 46.5 | 52.1 | -4.66 | -10.8 |
| total | sharp_buy_10 | 15-11-0 | 57.7 | 52.4 | +2.63 | +10.1 |
| total | sharp_buy_15 | 8-5-0 | 61.5 | 52.5 | +2.28 | +17.5 |
| total | fade65+sharp10 | 9-5-0 | 64.3 | 52.3 | +3.15 | +22.5 |
| total | sharp10+pin | 0-2-0 | 0.0 | 53.4 | -2.00 | -100.0 |
| total | pin_gap_0.5 | 1-1-0 | 50.0 | 52.9 | -0.13 | -6.5 |
| total | pin_gap_1 | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| total | steam_2 | 41-33-0 | 55.4 | 52.5 | +4.05 | +5.5 |
| total | steam_3 | 0-2-0 | 0.0 | 53.5 | -2.00 | -100.0 |
| total | rlmq_nopin | 5-4-0 | 55.6 | 52.4 | +0.52 | +5.7 |
| total | rlmr_nopin | 4-3-0 | 57.1 | 52.8 | +0.56 | +8.1 |
| spread | base_home | 267-281-0 | 48.7 | 53.1 | -44.48 | -8.1 |
| spread | fade_public_65 | 1-3-0 | 25.0 | 52.0 | -2.04 | -51.0 |
| spread | sharp_buy_10 | 9-11-0 | 45.0 | 52.6 | -2.89 | -14.4 |
| spread | sharp_buy_15 | 6-5-0 | 54.5 | 52.3 | +0.52 | +4.7 |
| spread | sharp10+pin | 2-0-0 | 100.0 | 52.1 | +1.85 | +92.4 |
| spread | consensus_3 | 1-0-0 | 100.0 | 50.0 | +1.00 | +100.0 |
| spread | pin_gap_0.5 | 1-2-0 | 33.3 | 53.3 | -1.02 | -34.0 |
| spread | pin_gap_1 | 0-1-0 | 0.0 | 54.5 | -1.00 | -100.0 |
| spread | rlmq_nopin | 1-0-0 | 100.0 | 52.4 | +0.91 | +90.9 |
| moneyline | base_home | 300-160-0 | 65.2 | 69.7 | -49.42 | -10.7 |
| moneyline | fade_public_65 | 13-67-0 | 16.2 | 22.0 | -30.62 | -38.3 |
| moneyline | fade_public_75 | 11-67-0 | 14.1 | 21.4 | -32.94 | -42.2 |
| moneyline | sharp_buy_10 | 8-24-0 | 25.0 | 33.1 | -6.81 | -21.3 |
| moneyline | sharp_buy_15 | 7-20-0 | 25.9 | 32.2 | -3.57 | -13.2 |
| moneyline | fade65+sharp10 | 6-20-0 | 23.1 | 28.4 | -4.48 | -17.2 |
| moneyline | fade65+pin | 0-3-0 | 0.0 | 38.7 | -3.00 | -100.0 |
| moneyline | sharp10+pin | 0-2-0 | 0.0 | 48.1 | -2.00 | -100.0 |
| moneyline | fade65+sharp10+pin | 0-1-0 | 0.0 | 43.9 | -1.00 | -100.0 |
| moneyline | consensus_3 | 0-1-0 | 0.0 | 18.9 | -1.00 | -100.0 |
| moneyline | rlmq_pin | 0-1-0 | 0.0 | 42.4 | -1.00 | -100.0 |
| moneyline | rlmq_nopin | 1-5-0 | 16.7 | 23.4 | -3.28 | -54.7 |
| moneyline | rlmr_nopin | 0-6-0 | 0.0 | 25.2 | -6.00 | -100.0 |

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
