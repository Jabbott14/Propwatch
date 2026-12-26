# NFL prop scorecard

Generated 2026-12-26 01:51 UTC. 3228 graded props (494 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2338 on or after it (forward).**

Every signal and threshold here was chosen by looking at the props before
2026-11-17. `pin_lead` read 17-8 on Nov 15 and 22-22 a week later; the only
way to tell a signal from a streak is to score it on props it had no hand in
picking. So every record appears twice:

- **FIT** — in-sample. A label here is a **hypothesis**.
- **FORWARD** — out-of-sample. A label here is **evidence**.

The over base rate is measured separately in each period.

**Read this on its own scale, not against the side scorecard.** Pinnacle risks
**$75,000** on an NFL side and **$1,000-$3,000** on a prop at kickoff, $250-$500
earlier in the week. The sharpest book in the world is telling you it is 25-75x
less confident in its own prop number. A prop signal must never be sized like a
side signal, and `pin_value` barely fires here because FanDuel's prop handicaps
sit on Pinnacle's almost every time.

There are no tickets/money splits on any prop, so the only channels are the
handicap and the price. `fd_juice` is the money channel: a static handicap whose
price moves 12+ cents one way. Break-even at -110 is 52.4%.

**CLV pts** is handicap movement and is near-blank here, because most prop
numbers never move. **CLV price** is the real one: percentage points of implied
probability gained on the taken side between the early read and the close.

Base rate: the over hit **47.2%** of 3228 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 52.4% of 1083
- **receptions**: over hit 48.0% of 904
- **rush_yds**: over hit 49.5% of 533
- **anytime_td**: over hit 22.1% of 344
- **pass_yds**: over hit 55.7% of 203
- **pass_tds**: over hit 43.5% of 161

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2338, over rate 48.1% of 2338.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.0 | 24.0 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-3 | 25.0 | 42.4 | -17.4 | -2.02 | -50.5 | 0.0 | 2.7 | 50.0 | keep collecting (4/50) |
| fd_move | 67-43 | 60.9 | 50.7 | 10.2 | +18.19 | 16.5 | 1.05 | 0.17 | 6.4 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 32-26 | 55.2 | 49.8 | 5.3 | -0.24 | -0.4 | 0.05 | 0.18 | 44.8 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 19.9 | -19.9 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 281-311 | 47.5 | 50.1 | -2.6 | -68.6 | -11.6 |  |  |  | DROP: below break-even |
| pin_price | 78-215 | 26.6 | 31.4 | -4.8 | -67.96 | -23.2 |  |  |  | DROP: below break-even |
| fd_move | 659-626 | 51.3 | 49.8 | 1.5 | -29.42 | -2.3 |  |  |  | no edge shown yet |
| fd_juice | 368-286 | 56.3 | 50.0 | 6.3 | +1.25 | 0.2 |  |  |  | no edge shown yet |
| pin_lead | 75-75 | 50.0 | 50.3 | -0.3 | -9.38 | -6.3 |  |  |  | no edge shown yet |
| td_steam | 27-70 | 27.8 | 19.9 | 7.9 | -4.62 | -4.8 |  |  |  | no edge shown yet |
| fd_move+pin_value | 79-83 | 48.8 | 49.8 | -1.0 | -13.09 | -8.1 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 40-49 | 44.9 | 50.1 | -5.2 | -15.32 | -17.2 |  |  |  | DROP: below break-even |
| fd_juice+pin_price | 5-9 | 35.7 | 49.3 | -13.5 | -4.72 | -33.7 |  |  |  | keep collecting (14/50) |
| fd_move+pin_price | 10-9 | 52.6 | 50.9 | 1.8 | -0.16 | -0.8 |  |  |  | keep collecting (19/50) |
| fd_juice+pin_lead | 2-3 | 40.0 | 50.1 | -10.1 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| fd_juice+pin_value | 2-2 | 50.0 | 50.1 | -0.1 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| pin_price+td_steam | 1-3 | 25.0 | 19.9 | 5.1 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 54.0 | 46.0 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

# FIT (in-sample — this is the hypothesis)

Props before 2026-11-17, which the signals were chosen on. n=890, over rate 44.9% of 890.

## EARLY  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 17-12 | 58.6 | 50.1 | 8.5 | +2.8 | 9.7 | -0.55 | -0.03 | 0.0 | keep collecting (29/50) |
| pin_price | 6-3 | 66.7 | 41.4 | 25.3 | +6.09 | 67.7 | 0.0 | 0.49 | 44.4 | keep collecting (9/50) |
| fd_move | 17-7 | 70.8 | 49.9 | 21.0 | +7.84 | 32.7 | 3.29 | -0.18 | 0.0 | keep collecting (24/50) |
| fd_juice | 14-4 | 77.8 | 48.7 | 29.1 | +9.79 | 54.4 | -0.06 | 3.86 | 61.1 | keep collecting (18/50) |
| td_steam | 0-1 | 0.0 | 30.9 | -30.9 | -1.0 | -100.0 | 0.0 | 8.3 | 100.0 | keep collecting (1/50) |

## CLOSE  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 141-127 | 52.6 | 49.8 | 2.8 | -4.46 | -1.7 |  |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 51-57 | 47.2 | 43.3 | 3.9 | +8.04 | 7.4 |  |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| fd_move | 240-231 | 51.0 | 50.2 | 0.8 | -13.98 | -3.0 |  |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| fd_juice | 128-102 | 55.7 | 52.0 | 3.7 | +5.08 | 2.2 |  |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_lead | 22-22 | 50.0 | 50.2 | -0.2 | -2.96 | -6.7 |  |  |  | keep collecting (44/50) |
| td_steam | 9-24 | 27.3 | 30.9 | -3.6 | -0.18 | -0.6 |  |  |  | keep collecting (33/50) |
| pin_lead+pin_value | 18-16 | 52.9 | 50.5 | 2.5 | -0.5 | -1.5 |  |  |  | keep collecting (34/50) |
| fd_juice+pin_price | 5-2 | 71.4 | 53.6 | 17.9 | +1.94 | 27.8 |  |  |  | keep collecting (7/50) |
| fd_move+pin_value | 24-17 | 58.5 | 49.6 | 8.9 | +4.24 | 10.3 |  |  |  | keep collecting (41/50) |
| fd_move+pin_price | 10-7 | 58.8 | 48.9 | 9.9 | +3.49 | 20.5 |  |  |  | keep collecting (17/50) |
| fd_juice+pin_lead | 0-1 | 0.0 | 62.2 | -62.2 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |
| fd_juice+pin_value | 0-1 | 0.0 | 62.2 | -62.2 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |

# Pooled (fit + forward together)

Kept for continuity. **Contaminated** — it mixes the props the signals were
chosen on with the props testing them.

## EARLY  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 20-13 | 60.6 | 50.4 | 10.2 | +4.45 | 13.5 | -0.42 | -0.03 | 0.0 | keep collecting (33/50) |
| pin_price | 7-6 | 53.8 | 39.6 | 14.3 | +4.07 | 31.3 | 0.0 | 1.17 | 46.2 | keep collecting (13/50) |
| fd_move | 84-50 | 62.7 | 50.2 | 12.5 | +26.03 | 19.4 | 1.46 | 0.11 | 5.2 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 46-30 | 60.5 | 49.8 | 10.8 | +9.56 | 12.6 | 0.03 | 1.06 | 48.7 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 22.1 | -22.1 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 422-438 | 49.1 | 50.1 | -1.1 | -73.05 | -8.5 |  |  |  | DROP: below break-even |
| pin_price | 129-272 | 32.2 | 35.1 | -2.9 | -59.92 | -14.9 |  |  |  | no edge shown yet |
| fd_move | 899-857 | 51.2 | 49.9 | 1.3 | -43.4 | -2.5 |  |  |  | no edge shown yet |
| fd_juice | 496-388 | 56.1 | 50.5 | 5.6 | +6.33 | 0.7 |  |  |  | no edge shown yet |
| pin_lead | 97-97 | 50.0 | 50.1 | -0.1 | -12.34 | -6.4 |  |  |  | no edge shown yet |
| td_steam | 36-94 | 27.7 | 22.1 | 5.6 | -4.81 | -3.7 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 58-65 | 47.2 | 50.1 | -2.9 | -15.82 | -12.9 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 10-11 | 47.6 | 50.2 | -2.6 | -2.78 | -13.2 |  |  |  | keep collecting (21/50) |
| fd_move+pin_value | 103-100 | 50.7 | 50.1 | 0.7 | -8.85 | -4.4 |  |  |  | no edge shown yet |
| fd_move+pin_price | 20-16 | 55.6 | 50.0 | 5.6 | +3.33 | 9.3 |  |  |  | keep collecting (36/50) |
| fd_juice+pin_lead | 2-4 | 33.3 | 49.9 | -16.6 | -2.86 | -47.7 |  |  |  | keep collecting (6/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 50.3 | -10.3 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 1-3 | 25.0 | 22.1 | 2.9 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 52.4 | 47.6 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-4 | 55.6 | 3.4 | -21.1 |
| pin_value | close | pass_yds | 47-57 | 45.2 | -6.0 | -14.8 |
| pin_value | close | pin $1k+ | 277-270 | 50.6 | 0.4 | -5.8 |
| pin_value | close | pin $400-1k | 134-159 | 45.7 | -4.1 | -14.4 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.8 | 3.4 |
| pin_value | close | receptions | 24-11 | 68.6 | 19.3 | 8.9 |
| pin_value | close | recv_yds | 235-246 | 48.9 | -1.1 | -7.8 |
| pin_value | close | rush_yds | 111-120 | 48.1 | -1.9 | -9.3 |
| pin_price | close | anytime_td | 41-177 | 18.8 | -3.3 | -24.1 |
| pin_price | close | pass_tds | 9-19 | 32.1 | -19.3 | -26.6 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.1 | -5.8 |
| pin_price | close | pin $1k+ | 75-152 | 33.0 | -2.1 | -12.1 |
| pin_price | close | pin $400-1k | 51-108 | 32.1 | -3.6 | -19.0 |
| pin_price | close | pin limit <$400 | 3-12 | 20.0 | -9.3 | -14.6 |
| pin_price | close | receptions | 35-43 | 44.9 | -5.1 | -9.1 |
| pin_price | close | recv_yds | 23-19 | 54.8 | 3.5 | 3.2 |
| pin_price | close | rush_yds | 16-9 | 64.0 | 14.0 | 25.2 |
| fd_move | close | pass_tds | 7-7 | 50.0 | -0.0 | 33.6 |
| fd_move | close | pass_yds | 99-81 | 55.0 | 6.3 | 3.7 |
| fd_move | close | pin $1k+ | 493-470 | 51.2 | 1.4 | -2.4 |
| fd_move | close | pin $400-1k | 327-307 | 51.6 | 1.6 | -1.5 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.4 | -20.4 |
| fd_move | close | receptions | 70-89 | 44.0 | -6.2 | -8.2 |
| fd_move | close | recv_yds | 487-468 | 51.0 | 1.0 | -4.0 |
| fd_move | close | rush_yds | 236-212 | 52.7 | 2.6 | -0.8 |
| fd_juice | close | pass_tds | 75-60 | 55.6 | 4.7 | 2.6 |
| fd_juice | close | pin $1k+ | 264-199 | 57.0 | 6.4 | 1.7 |
| fd_juice | close | pin $400-1k | 191-154 | 55.4 | 5.0 | -0.6 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 403-310 | 56.5 | 6.0 | 1.0 |
| fd_juice | close | recv_yds | 4-8 | 33.3 | -14.2 | -40.9 |
| fd_juice | close | rush_yds | 14-10 | 58.3 | 8.3 | 2.2 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.7 | 44.4 |
| pin_lead | close | pass_yds | 12-13 | 48.0 | -1.3 | -9.5 |
| pin_lead | close | pin $1k+ | 67-53 | 55.8 | 5.6 | 3.9 |
| pin_lead | close | pin $400-1k | 30-44 | 40.5 | -9.4 | -23.0 |
| pin_lead | close | receptions | 4-2 | 66.7 | 18.7 | 5.6 |
| pin_lead | close | recv_yds | 52-50 | 51.0 | 0.5 | -3.9 |
| pin_lead | close | rush_yds | 26-31 | 45.6 | -4.2 | -14.2 |
| td_steam | close | anytime_td | 36-94 | 27.7 | 5.6 | -3.7 |
| td_steam | close | pin $1k+ | 11-19 | 36.7 | 14.6 | -20.7 |
| td_steam | close | pin $400-1k | 5-6 | 45.5 | 23.4 | -1.6 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.9 | -33.4 |
| pin_price+td_steam | close | anytime_td | 1-3 | 25.0 | 2.9 | -26.2 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 10.1 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -56.5 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -56.5 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 6.5 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 8.0 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -11.0 | -37.2 |
| fd_move+pin_value | close | pass_yds | 16-15 | 51.6 | 1.8 | -2.7 |
| pin_lead+pin_value | close | pin $1k+ | 45-35 | 56.2 | 6.0 | 4.0 |
| fd_juice+pin_price | close | pin $1k+ | 7-5 | 58.3 | 8.8 | 6.8 |
| fd_move+pin_value | close | pin $1k+ | 67-62 | 51.9 | 1.9 | -2.1 |
| fd_move+pin_price | close | pin $1k+ | 13-10 | 56.5 | 6.7 | 6.5 |
| fd_juice+pin_lead | close | pin $1k+ | 2-2 | 50.0 | 1.6 | -21.6 |
| fd_juice+pin_value | close | pin $1k+ | 2-1 | 66.7 | 18.2 | 4.6 |
| pin_price+td_steam | close | pin $1k+ | 0-3 | 0.0 | -22.1 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 47.6 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 13-30 | 30.2 | -19.5 | -44.2 |
| fd_move+pin_price | close | pin $400-1k | 6-4 | 60.0 | 9.6 | 26.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-6 | 33.3 | -17.8 | -39.9 |
| fd_move+pin_value | close | pin $400-1k | 33-36 | 47.8 | -2.2 | -9.8 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -53.0 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -53.0 | -100.0 |
| pin_price+td_steam | close | pin $400-1k | 1-0 | 100.0 | 77.9 | 195.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -16.2 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.1 | 13.1 |
| fd_juice+pin_price | close | receptions | 9-10 | 47.4 | -3.6 | -15.6 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -6.3 | 4.1 |
| fd_juice+pin_lead | close | receptions | 2-1 | 66.7 | 18.7 | 4.6 |
| fd_juice+pin_value | close | receptions | 2-0 | 100.0 | 52.0 | 56.9 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 52.0 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 32-37 | 46.4 | -3.8 | -12.6 |
| fd_move+pin_value | close | recv_yds | 59-61 | 49.2 | -1.0 | -7.3 |
| fd_move+pin_price | close | recv_yds | 11-8 | 57.9 | 6.7 | 9.1 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 47.6 | 88.5 |
| fd_move+pin_value | close | rush_yds | 28-24 | 53.8 | 3.8 | 1.5 |
| pin_lead+pin_value | close | rush_yds | 12-21 | 36.4 | -13.5 | -31.5 |
| fd_move+pin_price | close | rush_yds | 5-2 | 71.4 | 21.5 | 34.6 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -49.5 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -49.5 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -5.7 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.2 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.5 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.2 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 48.0 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.6 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.9 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.5 | 115.6 |
| pin_price | early | pin $400-1k | 0-4 | 0.0 | -35.7 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -2.0 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 16.0 | 27.2 |
| pin_price | early | rush_yds | 1-1 | 50.0 | 0.0 | 7.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 23.2 | 72.0 |
| fd_move | early | pass_yds | 12-5 | 70.6 | 20.3 | 32.5 |
| fd_move | early | pin $400-1k | 0-3 | 0.0 | -50.8 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.5 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 1.0 | 14.0 |
| fd_move | early | recv_yds | 39-21 | 65.0 | 14.3 | 22.1 |
| fd_move | early | rush_yds | 29-21 | 58.0 | 7.9 | 9.0 |
| fd_juice | early | pass_tds | 8-6 | 57.1 | 8.1 | 5.8 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -48.0 | -100.0 |
| fd_juice | early | receptions | 36-23 | 61.0 | 11.1 | 13.9 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 52.4 | 76.9 |
| fd_juice | early | rush_yds | 1-1 | 50.0 | 0.0 | -10.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.1 | -100.0 |
| fd_move+pin_price | early | pin $400-1k | 0-1 | 0.0 | -50.5 | -100.0 |
| fd_move+pin_price | early | rush_yds | 0-1 | 0.0 | -50.5 | -100.0 |
