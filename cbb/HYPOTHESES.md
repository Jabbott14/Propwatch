# CBB hypotheses

Generated 2026-12-21 00:47 UTC from 1872 graded games. Written by `hypotheses.py cbb`.

New ideas, frozen on a date, graded at the snapshot's own line and price, by market.
**DISCOVERY rows are in-sample** -- the idea was written after those games were
played. A strong DISCOVERY row is a reason to watch, never to bet. Only FORWARD rows
(games on or after the frozen date) can promote anything.

**Multiple comparisons:** 48 hypothesis x market cells, each at two timings.
At z>=1.65 chance alone lights up about 1 in 20.

**Sanity check:** `base_under` and `base_over` sit near 50% at -110, and `base_home`
near 50% on spreads. If they do not, the grader is wrong, not the market.

## FORWARD -- CLOSE

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 133-143-0 | 48.2 | 52.0 | -20.30 | -7.4 |
| total | base_over | 143-133-0 | 51.8 | 52.8 | -5.06 | -1.8 |
| total | pin_rlm_under | 28-18-0 | 60.9 | 51.9 | +7.79 | +16.9 |
| total | pin_rlm_over | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| total | money_delta_under | 36-38-0 | 48.6 | 52.0 | -4.94 | -6.7 |
| total | money_delta_over | 9-8-0 | 52.9 | 52.8 | +0.02 | +0.1 |
| total | consensus_gap_under | 13-2-0 | 86.7 | 52.4 | +9.84 | +65.6 |
| total | consensus_gap_over | 25-21-0 | 54.3 | 53.1 | +1.17 | +2.6 |
| total | rlm_ratio_under | 35-28-0 | 55.6 | 51.9 | +4.27 | +6.8 |
| total | rlm_ratio_over | 2-5-0 | 28.6 | 53.0 | -3.26 | -46.6 |
| total | fade_public_65 | 111-116-0 | 48.9 | 52.0 | -13.82 | -6.1 |
| total | fade_public_75 | 100-101-0 | 49.8 | 52.0 | -8.94 | -4.4 |
| total | sharp_buy_10 | 58-46-0 | 55.8 | 52.2 | +7.05 | +6.8 |
| total | sharp_buy_15 | 34-29-0 | 54.0 | 52.3 | +1.96 | +3.1 |
| total | fade65+sharp10 | 38-28-0 | 57.6 | 52.0 | +6.97 | +10.6 |
| total | fade65+pin | 38-25-0 | 60.3 | 52.0 | +9.93 | +15.8 |
| total | sharp10+pin | 29-16-0 | 64.4 | 52.3 | +10.40 | +23.1 |
| total | fade65+sharp10+pin | 18-9-0 | 66.7 | 51.9 | +7.60 | +28.1 |
| total | consensus_3 | 12-7-0 | 63.2 | 52.0 | +3.99 | +21.0 |
| total | consensus_4 | 2-0-0 | 100.0 | 52.9 | +1.78 | +88.9 |
| total | pin_gap_0.5 | 47-22-0 | 68.1 | 52.8 | +20.05 | +29.1 |
| total | pin_gap_1 | 20-8-0 | 71.4 | 52.8 | +9.89 | +35.3 |
| total | steam_2 | 12-14-0 | 46.2 | 52.5 | -3.20 | -12.3 |
| total | steam_3 | 1-2-0 | 33.3 | 52.4 | -1.09 | -36.4 |
| spread | base_home | 132-144-0 | 47.8 | 53.0 | -26.70 | -9.7 |
| spread | fade_public_65 | 38-33-0 | 53.5 | 51.9 | +2.24 | +3.1 |
| spread | fade_public_75 | 8-4-0 | 66.7 | 51.2 | +3.61 | +30.0 |
| spread | sharp_buy_10 | 68-61-0 | 52.7 | 52.3 | +1.22 | +0.9 |
| spread | sharp_buy_15 | 47-43-0 | 52.2 | 52.4 | -0.34 | -0.4 |
| spread | fade65+sharp10 | 8-8-0 | 50.0 | 51.7 | -0.62 | -3.8 |
| spread | fade65+pin | 14-11-0 | 56.0 | 52.0 | +1.94 | +7.8 |
| spread | sharp10+pin | 26-24-0 | 52.0 | 52.3 | -0.32 | -0.6 |
| spread | fade65+sharp10+pin | 2-4-0 | 33.3 | 51.6 | -2.15 | -35.8 |
| spread | consensus_3 | 3-4-0 | 42.9 | 52.0 | -1.34 | -19.2 |
| spread | pin_gap_0.5 | 26-29-0 | 47.3 | 53.3 | -6.23 | -11.3 |
| spread | pin_gap_1 | 6-3-0 | 66.7 | 53.3 | +2.36 | +26.2 |
| moneyline | base_home | 153-88-0 | 63.5 | 70.8 | -38.16 | -15.8 |
| moneyline | fade_public_65 | 56-174-0 | 24.3 | 25.8 | -42.14 | -18.3 |
| moneyline | fade_public_75 | 52-167-0 | 23.7 | 24.7 | -39.87 | -18.2 |
| moneyline | sharp_buy_10 | 32-35-0 | 47.8 | 40.2 | +18.95 | +28.3 |
| moneyline | sharp_buy_15 | 22-25-0 | 46.8 | 39.1 | +13.19 | +28.1 |
| moneyline | fade65+sharp10 | 23-26-0 | 46.9 | 33.8 | +21.39 | +43.7 |
| moneyline | fade65+pin | 13-36-0 | 26.5 | 33.2 | -4.93 | -10.1 |
| moneyline | sharp10+pin | 7-9-0 | 43.8 | 45.1 | +1.14 | +7.1 |
| moneyline | fade65+sharp10+pin | 5-7-0 | 41.7 | 40.3 | +1.82 | +15.2 |
| moneyline | consensus_3 | 2-13-0 | 13.3 | 32.2 | -10.37 | -69.1 |

## FORWARD -- EARLY

| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |
|---|---|---|---|---|---|---|
| total | base_under | 128-146-0 | 46.7 | 51.9 | -27.50 | -10.0 |
| total | base_over | 146-128-0 | 53.3 | 52.8 | +2.54 | +0.9 |
| total | money_delta_under | 0-1-0 | 0.0 | 51.2 | -1.00 | -100.0 |
| total | consensus_gap_under | 8-7-0 | 53.3 | 52.3 | +0.33 | +2.2 |
| total | consensus_gap_over | 19-20-0 | 48.7 | 52.9 | -3.08 | -7.9 |
| total | rlm_ratio_under | 4-1-0 | 80.0 | 51.7 | +2.72 | +54.5 |
| total | rlm_ratio_over | 1-1-0 | 50.0 | 53.5 | -0.13 | -6.5 |
| total | fade_public_65 | 17-16-0 | 51.5 | 52.0 | -0.28 | -0.8 |
| total | fade_public_75 | 14-13-0 | 51.9 | 52.0 | -0.08 | -0.3 |
| total | sharp_buy_10 | 11-8-0 | 57.9 | 52.3 | +2.06 | +10.9 |
| total | sharp_buy_15 | 7-5-0 | 58.3 | 52.5 | +1.37 | +11.4 |
| total | fade65+sharp10 | 6-3-0 | 66.7 | 52.2 | +2.46 | +27.3 |
| total | sharp10+pin | 0-2-0 | 0.0 | 53.4 | -2.00 | -100.0 |
| total | pin_gap_0.5 | 1-1-0 | 50.0 | 52.9 | -0.13 | -6.5 |
| total | pin_gap_1 | 1-0-0 | 100.0 | 53.5 | +0.87 | +87.0 |
| total | steam_2 | 23-12-0 | 65.7 | 52.6 | +8.77 | +25.1 |
| total | steam_3 | 0-1-0 | 0.0 | 53.5 | -1.00 | -100.0 |
| spread | base_home | 129-145-0 | 47.1 | 53.2 | -30.19 | -11.0 |
| spread | fade_public_65 | 0-2-0 | 0.0 | 52.4 | -2.00 | -100.0 |
| spread | sharp_buy_10 | 5-6-0 | 45.5 | 52.5 | -1.47 | -13.3 |
| spread | sharp_buy_15 | 4-3-0 | 57.1 | 52.5 | +0.69 | +9.8 |
| spread | sharp10+pin | 2-0-0 | 100.0 | 52.1 | +1.85 | +92.4 |
| spread | consensus_3 | 1-0-0 | 100.0 | 50.0 | +1.00 | +100.0 |
| spread | pin_gap_0.5 | 0-2-0 | 0.0 | 54.8 | -2.00 | -100.0 |
| spread | pin_gap_1 | 0-1-0 | 0.0 | 54.5 | -1.00 | -100.0 |
| moneyline | base_home | 149-87-0 | 63.1 | 70.6 | -38.60 | -16.4 |
| moneyline | fade_public_65 | 11-42-0 | 20.8 | 22.8 | -15.44 | -29.1 |
| moneyline | fade_public_75 | 9-42-0 | 17.6 | 21.8 | -17.76 | -34.8 |
| moneyline | sharp_buy_10 | 8-17-0 | 32.0 | 34.0 | +0.19 | +0.7 |
| moneyline | sharp_buy_15 | 7-14-0 | 33.3 | 33.6 | +2.43 | +11.6 |
| moneyline | fade65+sharp10 | 6-14-0 | 30.0 | 29.3 | +1.52 | +7.6 |
| moneyline | fade65+pin | 0-2-0 | 0.0 | 36.9 | -2.00 | -100.0 |
| moneyline | sharp10+pin | 0-2-0 | 0.0 | 48.1 | -2.00 | -100.0 |
| moneyline | fade65+sharp10+pin | 0-1-0 | 0.0 | 43.9 | -1.00 | -100.0 |
| moneyline | consensus_3 | 0-1-0 | 0.0 | 18.9 | -1.00 | -100.0 |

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
| spread | base_home | 771-819-0 | 48.5 | 53.0 | -134.30 | -8.4 |
| spread | fade_public_65 | 13-15-0 | 46.4 | 51.8 | -2.85 | -10.2 |
| spread | fade_public_75 | 6-7-0 | 46.2 | 51.5 | -1.30 | -10.0 |
| spread | sharp_buy_10 | 15-9-0 | 62.5 | 52.5 | +4.56 | +19.0 |
| spread | sharp_buy_15 | 10-6-0 | 62.5 | 52.3 | +3.15 | +19.7 |
| spread | fade65+sharp10 | 4-4-0 | 50.0 | 52.1 | -0.30 | -3.7 |
| spread | pin_gap_0.5 | 3-8-0 | 27.3 | 53.4 | -5.41 | -49.2 |
| spread | pin_gap_1 | 0-4-0 | 0.0 | 53.9 | -4.00 | -100.0 |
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
