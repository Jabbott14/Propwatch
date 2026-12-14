# NFL prop scorecard

Generated 2026-12-14 01:08 UTC. 2635 graded props (293 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1745 on or after it (forward).**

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

Base rate: the over hit **46.7%** of 2635 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 51.3% of 890
- **receptions**: over hit 46.6% of 745
- **rush_yds**: over hit 49.2% of 439
- **anytime_td**: over hit 22.4% of 263
- **pass_yds**: over hit 56.6% of 166
- **pass_tds**: over hit 43.2% of 132

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1745, over rate 47.6% of 1745.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 50.9 | 24.1 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-2 | 33.3 | 40.6 | -7.2 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 50-37 | 57.5 | 50.9 | 6.6 | +7.75 | 8.9 | 0.9 | 0.22 | 4.6 | no edge shown yet |
| fd_juice | 26-23 | 53.1 | 50.0 | 3.0 | -1.74 | -3.5 | 0.06 | -0.33 | 42.9 | keep collecting (49/50) |
| td_steam | 0-1 | 0.0 | 19.5 | -19.5 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 201-199 | 50.2 | 50.2 | 0.1 | -25.27 | -6.3 |  |  |  | no edge shown yet |
| pin_price | 57-148 | 27.8 | 32.1 | -4.3 | -47.65 | -23.2 |  |  |  | DROP: below break-even |
| fd_move | 486-489 | 49.8 | 49.7 | 0.1 | -49.21 | -5.0 |  |  |  | DROP: below break-even |
| fd_juice | 267-220 | 54.8 | 50.4 | 4.5 | -13.03 | -2.7 |  |  |  | no edge shown yet |
| pin_lead | 60-54 | 52.6 | 50.3 | 2.3 | -1.33 | -1.2 |  |  |  | no edge shown yet |
| td_steam | 20-54 | 27.0 | 19.5 | 7.5 | -1.32 | -1.8 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 53-49 | 52.0 | 49.9 | 2.1 | -2.1 | -2.1 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 32-34 | 48.5 | 50.0 | -1.5 | -7.07 | -10.7 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 3-4 | 42.9 | 50.0 | -7.2 | -1.67 | -23.8 |  |  |  | keep collecting (7/50) |
| fd_move+pin_price | 7-8 | 46.7 | 50.3 | -3.6 | -1.81 | -12.1 |  |  |  | keep collecting (15/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 49.2 | 0.8 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 49.2 | 0.8 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| pin_price+td_steam | 0-1 | 0.0 | 19.5 | -19.5 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 52.9 | 47.1 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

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
| pin_value | 20-13 | 60.6 | 50.5 | 10.1 | +4.45 | 13.5 | -0.42 | -0.03 | 0.0 | keep collecting (33/50) |
| pin_price | 7-5 | 58.3 | 39.0 | 19.3 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 67-44 | 60.4 | 50.2 | 10.1 | +15.59 | 14.0 | 1.41 | 0.13 | 3.6 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 40-27 | 59.7 | 50.0 | 9.7 | +8.06 | 12.0 | 0.03 | 0.79 | 47.8 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 22.4 | -22.4 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 342-326 | 51.2 | 50.2 | 1.0 | -29.73 | -4.5 |  |  |  | no edge shown yet |
| pin_price | 108-205 | 34.5 | 36.4 | -1.9 | -39.61 | -12.7 |  |  |  | DROP: below break-even |
| fd_move | 726-720 | 50.2 | 49.9 | 0.3 | -63.19 | -4.4 |  |  |  | DROP: below break-even |
| fd_juice | 395-322 | 55.1 | 50.9 | 4.2 | -7.95 | -1.1 |  |  |  | no edge shown yet |
| pin_lead | 82-76 | 51.9 | 50.0 | 1.9 | -4.29 | -2.7 |  |  |  | no edge shown yet |
| td_steam | 29-78 | 27.1 | 22.4 | 4.7 | -1.51 | -1.4 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 50-50 | 50.0 | 50.0 | 0.0 | -7.57 | -7.6 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 8-6 | 57.1 | 51.2 | 5.9 | +0.28 | 2.0 |  |  |  | keep collecting (14/50) |
| fd_move+pin_value | 77-66 | 53.8 | 50.1 | 3.8 | +2.14 | 1.5 |  |  |  | no edge shown yet |
| fd_move+pin_price | 17-15 | 53.1 | 49.4 | 3.7 | +1.68 | 5.2 |  |  |  | keep collecting (32/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 50.9 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 50.9 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| pin_price+td_steam | 0-1 | 0.0 | 22.4 | -22.4 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 51.3 | 48.7 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-3 | 62.5 | 10.8 | -11.2 |
| pin_value | close | pass_yds | 34-38 | 47.2 | -4.3 | -11.0 |
| pin_value | close | pin $1k+ | 224-199 | 53.0 | 2.6 | -1.4 |
| pin_value | close | pin $400-1k | 107-118 | 47.6 | -2.2 | -10.9 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.6 | 3.4 |
| pin_value | close | receptions | 16-10 | 61.5 | 12.1 | -2.2 |
| pin_value | close | recv_yds | 192-187 | 50.7 | 0.6 | -4.4 |
| pin_value | close | rush_yds | 95-88 | 51.9 | 2.0 | -2.0 |
| pin_price | close | anytime_td | 30-127 | 19.1 | -3.3 | -25.0 |
| pin_price | close | pass_tds | 7-14 | 33.3 | -18.3 | -24.0 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.3 | -5.8 |
| pin_price | close | pin $1k+ | 65-120 | 35.1 | -0.6 | -10.2 |
| pin_price | close | pin $400-1k | 41-80 | 33.9 | -3.5 | -15.0 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -8.6 | -38.4 |
| pin_price | close | receptions | 32-35 | 47.8 | -2.2 | -2.9 |
| pin_price | close | recv_yds | 19-18 | 51.4 | 0.6 | -3.2 |
| pin_price | close | rush_yds | 15-6 | 71.4 | 21.5 | 40.1 |
| fd_move | close | pass_tds | 3-6 | 33.3 | -18.9 | -10.2 |
| fd_move | close | pass_yds | 80-69 | 53.7 | 5.2 | 1.2 |
| fd_move | close | pin $1k+ | 398-393 | 50.3 | 0.5 | -4.1 |
| fd_move | close | pin $400-1k | 254-253 | 50.1 | 0.1 | -4.4 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.2 | -20.4 |
| fd_move | close | receptions | 64-75 | 46.0 | -4.1 | -3.7 |
| fd_move | close | recv_yds | 394-387 | 50.4 | 0.5 | -5.0 |
| fd_move | close | rush_yds | 185-183 | 50.3 | 0.2 | -5.3 |
| fd_juice | close | pass_tds | 63-49 | 56.2 | 4.9 | 3.9 |
| fd_juice | close | pin $1k+ | 214-165 | 56.5 | 5.4 | 0.4 |
| fd_juice | close | pin $400-1k | 147-129 | 53.3 | 2.7 | -3.8 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 318-260 | 55.0 | 4.2 | -1.7 |
| fd_juice | close | recv_yds | 3-5 | 37.5 | -11.2 | -33.8 |
| fd_juice | close | rush_yds | 11-8 | 57.9 | 7.9 | 1.2 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.6 | 44.4 |
| pin_lead | close | pass_yds | 9-11 | 45.0 | -4.3 | -15.2 |
| pin_lead | close | pin $1k+ | 55-41 | 57.3 | 7.2 | 6.6 |
| pin_lead | close | pin $400-1k | 27-35 | 43.5 | -6.3 | -17.2 |
| pin_lead | close | receptions | 3-1 | 75.0 | 28.4 | 19.6 |
| pin_lead | close | recv_yds | 45-39 | 53.6 | 3.3 | 1.0 |
| pin_lead | close | rush_yds | 22-24 | 47.8 | -1.9 | -10.1 |
| td_steam | close | anytime_td | 29-78 | 27.1 | 4.7 | -1.4 |
| td_steam | close | pin $1k+ | 7-13 | 35.0 | 12.6 | -15.9 |
| td_steam | close | pin $400-1k | 3-4 | 42.9 | 20.4 | -12.8 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.6 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-1 | 0.0 | -22.4 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 9.8 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -56.8 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -56.8 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -43.2 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 7-5 | 58.3 | 9.4 | 10.0 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -10.0 | -37.2 |
| fd_move+pin_value | close | pass_yds | 9-8 | 52.9 | 3.3 | -0.2 |
| pin_lead+pin_value | close | pin $1k+ | 38-26 | 59.4 | 9.3 | 9.9 |
| fd_juice+pin_price | close | pin $1k+ | 5-2 | 71.4 | 20.4 | 26.7 |
| fd_move+pin_value | close | pin $1k+ | 48-40 | 54.5 | 4.4 | 2.8 |
| fd_move+pin_price | close | pin $1k+ | 10-10 | 50.0 | 0.9 | -5.7 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 2.1 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 2.1 | -21.0 |
| pin_price+td_steam | close | pin $1k+ | 0-1 | 0.0 | -22.4 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 48.7 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 12-24 | 33.3 | -16.4 | -38.6 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.2 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-4 | 42.9 | -8.6 | -22.8 |
| fd_move+pin_value | close | pin $400-1k | 26-24 | 52.0 | 2.1 | -2.0 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -56.8 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -56.8 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -14.8 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 8-5 | 61.5 | 9.7 | 9.8 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -5.7 | 4.1 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 53.4 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 53.4 | 58.1 |
| pin_lead+pin_value | close | receptions | 3-0 | 100.0 | 53.4 | 59.4 |
| pin_lead+pin_value | close | recv_yds | 28-28 | 50.0 | -0.1 | -5.8 |
| fd_move+pin_value | close | recv_yds | 47-41 | 53.4 | 3.2 | 0.7 |
| fd_move+pin_price | close | recv_yds | 9-8 | 52.9 | 2.2 | -0.2 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 48.7 | 88.5 |
| fd_move+pin_value | close | rush_yds | 21-17 | 55.3 | 5.3 | 4.2 |
| pin_lead+pin_value | close | rush_yds | 10-16 | 38.5 | -11.2 | -27.5 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.2 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -49.2 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -49.2 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -6.6 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.3 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.4 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.5 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 46.6 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.7 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.6 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.2 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -30.5 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -3.4 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.5 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 50.8 | 114.0 |
| fd_move | early | pass_tds | 0-1 | 0.0 | -43.2 | -100.0 |
| fd_move | early | pass_yds | 10-4 | 71.4 | 20.5 | 34.1 |
| fd_move | early | pin $400-1k | 0-2 | 0.0 | -50.3 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.4 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 1.7 | 14.0 |
| fd_move | early | recv_yds | 34-19 | 64.2 | 13.8 | 20.4 |
| fd_move | early | rush_yds | 21-18 | 53.8 | 3.7 | 1.1 |
| fd_juice | early | pass_tds | 7-6 | 53.8 | 4.4 | 1.4 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -46.6 | -100.0 |
| fd_juice | early | receptions | 31-21 | 59.6 | 9.5 | 12.1 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 51.3 | 76.9 |
| fd_juice | early | rush_yds | 1-0 | 100.0 | 49.2 | 80.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.4 | -100.0 |
