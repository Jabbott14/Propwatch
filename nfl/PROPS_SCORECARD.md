# NFL prop scorecard

Generated 2026-12-07 00:43 UTC. 2110 graded props (381 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1220 on or after it (forward).**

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

Base rate: the over hit **44.9%** of 2110 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 49.6% of 710
- **receptions**: over hit 44.8% of 589
- **rush_yds**: over hit 48.3% of 354
- **anytime_td**: over hit 21.4% of 220
- **pass_yds**: over hit 55.4% of 130
- **pass_tds**: over hit 39.3% of 107

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1220, over rate 44.9% of 1220.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 1-1 | 50.0 | 50.4 | -0.4 | -0.12 | -6.2 | -1.0 | -0.1 | 0.0 | keep collecting (2/50) |
| pin_price | 1-2 | 33.3 | 41.0 | -7.7 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 36-22 | 62.1 | 50.2 | 11.9 | +10.46 | 18.0 | 0.33 | 0.57 | 6.9 | no edge shown yet |
| fd_juice | 18-16 | 52.9 | 50.5 | 2.4 | -0.58 | -1.7 | 0.09 | -0.48 | 41.2 | keep collecting (34/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 150-133 | 53.0 | 50.2 | 2.8 | -2.48 | -0.9 |  |  |  | no edge shown yet |
| pin_price | 38-111 | 25.5 | 29.3 | -3.8 | -46.16 | -31.0 |  |  |  | DROP: below break-even |
| fd_move | 333-335 | 49.9 | 49.6 | 0.2 | -35.05 | -5.2 |  |  |  | no edge shown yet |
| fd_juice | 199-142 | 58.4 | 51.2 | 7.2 | +11.09 | 3.3 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 44-32 | 57.9 | 49.8 | 8.1 | +6.24 | 8.2 |  |  |  | no edge shown yet |
| td_steam | 13-45 | 22.4 | 17.1 | 5.3 | -10.88 | -18.8 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 40-34 | 54.1 | 49.8 | 4.2 | +1.4 | 1.9 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 24-22 | 52.2 | 49.9 | 2.2 | -1.46 | -3.2 |  |  |  | keep collecting (46/50) |
| fd_juice+pin_price | 2-2 | 50.0 | 49.8 | 0.2 | -0.29 | -7.3 |  |  |  | keep collecting (4/50) |
| fd_move+pin_price | 6-4 | 60.0 | 48.5 | 11.5 | +1.3 | 13.0 |  |  |  | keep collecting (10/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 47.4 | 2.6 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 47.4 | 2.6 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |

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
| pin_value | 18-13 | 58.1 | 50.3 | 7.8 | +2.68 | 8.6 | -0.58 | -0.03 | 0.0 | keep collecting (31/50) |
| pin_price | 7-5 | 58.3 | 38.8 | 19.5 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 53-29 | 64.6 | 49.8 | 14.8 | +18.3 | 22.3 | 1.2 | 0.35 | 4.9 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 32-20 | 61.5 | 50.3 | 11.2 | +9.21 | 17.7 | 0.04 | 1.02 | 48.1 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 21.4 | -21.4 | -1.0 | -100.0 | 0.0 | 8.3 | 100.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 291-260 | 52.8 | 50.1 | 2.8 | -6.94 | -1.3 |  |  |  | no edge shown yet |
| pin_price | 89-168 | 34.6 | 35.6 | -1.0 | -38.12 | -14.8 |  |  |  | DROP: below break-even |
| fd_move | 573-566 | 50.3 | 49.9 | 0.4 | -49.03 | -4.3 |  |  |  | no edge shown yet |
| fd_juice | 327-244 | 57.3 | 51.5 | 5.8 | +16.17 | 2.8 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 66-54 | 55.0 | 49.8 | 5.2 | +3.28 | 2.7 |  |  |  | no edge shown yet |
| td_steam | 22-69 | 24.2 | 21.4 | 2.8 | -11.06 | -12.2 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 42-38 | 52.5 | 50.0 | 2.5 | -1.96 | -2.5 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-4 | 63.6 | 51.8 | 11.8 | +1.65 | 15.0 |  |  |  | keep collecting (11/50) |
| fd_move+pin_value | 64-51 | 55.7 | 49.9 | 5.7 | +5.64 | 4.9 |  |  |  | no edge shown yet |
| fd_move+pin_price | 16-11 | 59.3 | 48.8 | 10.4 | +4.79 | 17.7 |  |  |  | keep collecting (27/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 51.3 | -18.0 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 51.3 | -18.0 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 4-3 | 57.1 | 5.6 | -18.1 |
| pin_value | close | pass_yds | 27-29 | 48.2 | -3.3 | -9.1 |
| pin_value | close | pin $1k+ | 201-168 | 54.5 | 4.3 | 1.6 |
| pin_value | close | pin $400-1k | 84-84 | 50.0 | 0.2 | -5.9 |
| pin_value | close | pin limit <$400 | 6-8 | 42.9 | -7.0 | -19.6 |
| pin_value | close | receptions | 11-5 | 68.8 | 20.0 | 9.9 |
| pin_value | close | recv_yds | 165-149 | 52.5 | 2.6 | -0.8 |
| pin_value | close | rush_yds | 84-74 | 53.2 | 3.4 | 0.3 |
| pin_price | close | anytime_td | 25-104 | 19.4 | -2.0 | -29.1 |
| pin_price | close | pass_tds | 5-13 | 27.8 | -24.6 | -39.4 |
| pin_price | close | pass_yds | 4-5 | 44.4 | -6.2 | -16.2 |
| pin_price | close | pin $1k+ | 56-106 | 34.6 | -0.5 | -14.4 |
| pin_price | close | pin $400-1k | 31-58 | 34.8 | -1.9 | -14.7 |
| pin_price | close | pin limit <$400 | 2-4 | 33.3 | -0.6 | -28.2 |
| pin_price | close | receptions | 26-27 | 49.1 | -0.3 | 1.1 |
| pin_price | close | recv_yds | 17-13 | 56.7 | 6.9 | 6.8 |
| pin_price | close | rush_yds | 12-6 | 66.7 | 17.0 | 30.0 |
| fd_move | close | pass_tds | 2-6 | 25.0 | -27.7 | -31.2 |
| fd_move | close | pass_yds | 59-55 | 51.8 | 3.5 | -2.4 |
| fd_move | close | pin $1k+ | 329-330 | 49.9 | 0.1 | -5.0 |
| fd_move | close | pin $400-1k | 181-182 | 49.9 | -0.2 | -4.9 |
| fd_move | close | pin limit <$400 | 15-16 | 48.4 | -1.5 | -7.6 |
| fd_move | close | receptions | 48-57 | 45.7 | -4.8 | -4.8 |
| fd_move | close | recv_yds | 317-303 | 51.1 | 1.1 | -3.8 |
| fd_move | close | rush_yds | 147-145 | 50.3 | 0.3 | -5.2 |
| fd_juice | close | pass_tds | 54-38 | 58.7 | 6.4 | 9.7 |
| fd_juice | close | pin $1k+ | 190-139 | 57.8 | 6.1 | 2.6 |
| fd_juice | close | pin $400-1k | 111-85 | 56.6 | 5.7 | 3.2 |
| fd_juice | close | pin limit <$400 | 4-3 | 57.1 | 4.9 | -0.1 |
| fd_juice | close | receptions | 263-197 | 57.2 | 5.8 | 1.9 |
| fd_juice | close | recv_yds | 2-3 | 40.0 | -10.4 | -29.5 |
| fd_juice | close | rush_yds | 8-6 | 57.1 | 6.9 | -1.5 |
| pin_lead | close | pass_tds | 1-1 | 50.0 | -10.7 | -27.2 |
| pin_lead | close | pass_yds | 8-8 | 50.0 | 0.7 | -5.8 |
| pin_lead | close | pin $1k+ | 48-29 | 62.3 | 12.5 | 16.0 |
| pin_lead | close | pin $400-1k | 18-25 | 41.9 | -7.9 | -21.1 |
| pin_lead | close | receptions | 2-0 | 100.0 | 55.2 | 53.4 |
| pin_lead | close | recv_yds | 37-26 | 58.7 | 8.8 | 10.7 |
| pin_lead | close | rush_yds | 18-19 | 48.6 | -0.8 | -8.3 |
| td_steam | close | anytime_td | 22-69 | 24.2 | 2.8 | -12.2 |
| td_steam | close | pin $1k+ | 7-11 | 38.9 | 17.5 | -6.6 |
| td_steam | close | pin $400-1k | 3-3 | 50.0 | 28.6 | 1.8 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 28.6 | -33.4 |
| pin_lead+pin_value | close | pass_tds | 1-1 | 50.0 | -10.7 | -27.2 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -60.7 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -60.7 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -39.3 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 6-4 | 60.0 | 10.0 | 13.1 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -11.3 | -37.2 |
| fd_move+pin_value | close | pass_yds | 7-7 | 50.0 | 0.0 | -5.8 |
| pin_lead+pin_value | close | pin $1k+ | 33-21 | 61.1 | 11.0 | 13.1 |
| fd_juice+pin_price | close | pin $1k+ | 4-2 | 66.7 | 15.9 | 20.7 |
| fd_move+pin_value | close | pin $1k+ | 41-33 | 55.4 | 5.4 | 4.4 |
| fd_move+pin_price | close | pin $1k+ | 9-7 | 56.2 | 7.7 | 6.0 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 3.4 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 3.4 | -21.0 |
| pin_lead+pin_value | close | pin $400-1k | 9-17 | 34.6 | -15.1 | -34.8 |
| fd_move+pin_price | close | pin $400-1k | 6-2 | 75.0 | 24.6 | 58.3 |
| fd_juice+pin_price | close | pin $400-1k | 3-2 | 60.0 | 6.9 | 8.1 |
| fd_move+pin_value | close | pin $400-1k | 21-17 | 55.3 | 5.5 | 4.2 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -60.7 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -60.7 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -13.1 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 2-1 | 66.7 | 16.8 | 25.7 |
| fd_juice+pin_price | close | receptions | 7-3 | 70.0 | 16.9 | 26.5 |
| fd_move+pin_price | close | receptions | 3-3 | 50.0 | 1.7 | 21.5 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 55.2 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 55.2 | 58.1 |
| pin_lead+pin_value | close | receptions | 2-0 | 100.0 | 55.2 | 53.4 |
| pin_lead+pin_value | close | recv_yds | 24-20 | 54.5 | 4.6 | 2.8 |
| fd_move+pin_value | close | recv_yds | 40-30 | 57.1 | 7.2 | 7.7 |
| fd_move+pin_price | close | recv_yds | 8-5 | 61.5 | 11.8 | 16.0 |
| fd_move+pin_value | close | rush_yds | 17-14 | 54.8 | 5.0 | 3.4 |
| pin_lead+pin_value | close | rush_yds | 9-13 | 40.9 | -8.5 | -22.9 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.3 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -48.3 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -48.3 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -5.4 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.5 | 24.7 |
| pin_value | early | pin $400-1k | 0-1 | 0.0 | -49.6 | -100.0 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.6 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 44.8 | 64.9 |
| pin_value | early | recv_yds | 9-7 | 56.2 | 6.3 | 6.0 |
| pin_value | early | rush_yds | 7-5 | 58.3 | 8.9 | 9.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 18.6 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.5 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -29.2 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -5.2 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 14.9 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.7 | 114.0 |
| fd_move | early | pass_tds | 0-1 | 0.0 | -39.3 | -100.0 |
| fd_move | early | pass_yds | 6-3 | 66.7 | 17.3 | 25.1 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.1 | 25.1 |
| fd_move | early | receptions | 2-1 | 66.7 | 18.4 | 52.0 |
| fd_move | early | recv_yds | 28-14 | 66.7 | 16.7 | 25.1 |
| fd_move | early | rush_yds | 17-10 | 63.0 | 12.6 | 18.2 |
| fd_juice | early | pass_tds | 6-2 | 75.0 | 25.0 | 46.3 |
| fd_juice | early | receptions | 25-18 | 58.1 | 7.8 | 11.0 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 49.6 | 76.9 |
| td_steam | early | anytime_td | 0-1 | 0.0 | -21.4 | -100.0 |
