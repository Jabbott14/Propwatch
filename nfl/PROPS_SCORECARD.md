# NFL prop scorecard

Generated 2026-12-08 03:32 UTC. 2254 graded props (289 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1364 on or after it (forward).**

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

Base rate: the over hit **46.1%** of 2254 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 50.8% of 764
- **receptions**: over hit 45.8% of 635
- **rush_yds**: over hit 48.7% of 374
- **anytime_td**: over hit 22.0% of 227
- **pass_yds**: over hit 57.1% of 140
- **pass_tds**: over hit 42.1% of 114

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1364, over rate 46.8% of 1364.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 1-1 | 50.0 | 52.3 | -2.3 | -0.12 | -6.2 | -1.0 | -0.1 | 0.0 | keep collecting (2/50) |
| pin_price | 1-2 | 33.3 | 40.5 | -7.2 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 36-24 | 60.0 | 50.4 | 9.6 | +8.46 | 14.1 | 0.32 | 0.49 | 6.7 | no edge shown yet |
| fd_juice | 19-16 | 54.3 | 50.3 | 4.0 | +0.13 | 0.4 | 0.09 | -0.4 | 42.9 | keep collecting (35/50) |
| td_steam | 0-1 | 0.0 | 18.2 | -18.2 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 165-149 | 52.5 | 50.2 | 2.3 | -5.8 | -1.8 |  |  |  | no edge shown yet |
| pin_price | 41-120 | 25.5 | 30.4 | -4.9 | -46.8 | -29.1 |  |  |  | DROP: below break-even |
| fd_move | 371-383 | 49.2 | 49.5 | -0.3 | -48.25 | -6.4 |  |  |  | DROP: below break-even |
| fd_juice | 215-169 | 56.0 | 50.6 | 5.4 | -4.66 | -1.2 |  |  |  | no edge shown yet |
| pin_lead | 47-36 | 56.6 | 50.0 | 6.6 | +5.96 | 7.2 |  |  |  | no edge shown yet |
| td_steam | 15-45 | 25.0 | 18.2 | 6.8 | -6.78 | -11.3 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 43-39 | 52.4 | 49.8 | 2.7 | -0.95 | -1.2 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 24-25 | 49.0 | 49.8 | -0.9 | -4.46 | -9.1 |  |  |  | keep collecting (49/50) |
| fd_juice+pin_price | 2-2 | 50.0 | 50.0 | 0.0 | -0.29 | -7.3 |  |  |  | keep collecting (4/50) |
| fd_move+pin_price | 6-5 | 54.5 | 49.6 | 5.0 | +0.3 | 2.7 |  |  |  | keep collecting (11/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 48.5 | 1.5 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 48.5 | 1.5 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| pin_price+td_steam | 0-1 | 0.0 | 18.2 | -18.2 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |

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
| pin_value | 18-13 | 58.1 | 50.5 | 7.6 | +2.68 | 8.6 | -0.58 | -0.03 | 0.0 | keep collecting (31/50) |
| pin_price | 7-5 | 58.3 | 38.9 | 19.4 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 53-31 | 63.1 | 49.9 | 13.2 | +16.3 | 19.4 | 1.17 | 0.3 | 4.8 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 33-20 | 62.3 | 50.3 | 12.0 | +9.93 | 18.7 | 0.04 | 1.05 | 49.1 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 22.0 | -22.0 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 306-276 | 52.6 | 50.1 | 2.4 | -10.26 | -1.8 |  |  |  | no edge shown yet |
| pin_price | 92-177 | 34.2 | 36.0 | -1.8 | -38.76 | -14.4 |  |  |  | DROP: below break-even |
| fd_move | 611-614 | 49.9 | 49.9 | 0.0 | -62.23 | -5.1 |  |  |  | DROP: below break-even |
| fd_juice | 343-271 | 55.9 | 51.1 | 4.8 | +0.42 | 0.1 |  |  |  | beats break-even but not its base rate -- directional bias, not signal |
| pin_lead | 69-58 | 54.3 | 49.8 | 4.5 | +3.0 | 2.4 |  |  |  | no edge shown yet |
| td_steam | 24-69 | 25.8 | 22.0 | 3.8 | -6.96 | -7.5 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 42-41 | 50.6 | 49.9 | 0.7 | -4.96 | -6.0 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-4 | 63.6 | 51.6 | 12.1 | +1.65 | 15.0 |  |  |  | keep collecting (11/50) |
| fd_move+pin_value | 67-56 | 54.5 | 50.0 | 4.5 | +3.29 | 2.7 |  |  |  | no edge shown yet |
| fd_move+pin_price | 16-12 | 57.1 | 49.1 | 8.0 | +3.79 | 13.5 |  |  |  | keep collecting (28/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 50.8 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 50.8 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| pin_price+td_steam | 0-1 | 0.0 | 22.0 | -22.0 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 4-3 | 57.1 | 6.0 | -18.1 |
| pin_value | close | pass_yds | 30-33 | 47.6 | -4.1 | -10.2 |
| pin_value | close | pin $1k+ | 205-176 | 53.8 | 3.5 | 0.3 |
| pin_value | close | pin $400-1k | 94-91 | 50.8 | 1.1 | -4.6 |
| pin_value | close | pin limit <$400 | 7-9 | 43.8 | -6.8 | -17.9 |
| pin_value | close | receptions | 13-6 | 68.4 | 20.0 | 8.5 |
| pin_value | close | recv_yds | 174-156 | 52.7 | 2.7 | -0.5 |
| pin_value | close | rush_yds | 85-78 | 52.1 | 2.3 | -1.6 |
| pin_price | close | anytime_td | 26-109 | 19.3 | -2.8 | -27.5 |
| pin_price | close | pass_tds | 6-13 | 31.6 | -19.7 | -28.5 |
| pin_price | close | pass_yds | 4-5 | 44.4 | -6.3 | -16.2 |
| pin_price | close | pin $1k+ | 57-110 | 34.1 | -1.2 | -15.7 |
| pin_price | close | pin $400-1k | 33-62 | 34.7 | -2.4 | -10.4 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -8.2 | -38.4 |
| pin_price | close | receptions | 27-29 | 48.2 | -1.2 | -0.4 |
| pin_price | close | recv_yds | 17-15 | 53.1 | 2.6 | 0.1 |
| pin_price | close | rush_yds | 12-6 | 66.7 | 17.0 | 30.0 |
| fd_move | close | pass_tds | 2-6 | 25.0 | -27.0 | -31.2 |
| fd_move | close | pass_yds | 66-58 | 53.2 | 5.3 | 0.3 |
| fd_move | close | pin $1k+ | 344-346 | 49.9 | 0.1 | -5.1 |
| fd_move | close | pin $400-1k | 203-208 | 49.4 | -0.7 | -5.7 |
| fd_move | close | pin limit <$400 | 15-19 | 44.1 | -5.9 | -15.8 |
| fd_move | close | receptions | 53-62 | 46.1 | -4.5 | -4.0 |
| fd_move | close | recv_yds | 334-334 | 50.0 | 0.0 | -5.9 |
| fd_move | close | rush_yds | 156-154 | 50.3 | 0.2 | -5.3 |
| fd_juice | close | pass_tds | 58-39 | 59.8 | 8.2 | 10.8 |
| fd_juice | close | pin $1k+ | 192-147 | 56.6 | 5.3 | 0.5 |
| fd_juice | close | pin $400-1k | 125-102 | 55.1 | 4.5 | -0.3 |
| fd_juice | close | pin limit <$400 | 4-3 | 57.1 | 5.4 | -0.1 |
| fd_juice | close | receptions | 274-221 | 55.4 | 4.3 | -1.5 |
| fd_juice | close | recv_yds | 3-5 | 37.5 | -11.7 | -33.8 |
| fd_juice | close | rush_yds | 8-6 | 57.1 | 7.0 | -1.5 |
| pin_lead | close | pass_tds | 2-1 | 66.7 | 14.0 | 46.8 |
| pin_lead | close | pass_yds | 8-10 | 44.4 | -4.8 | -16.2 |
| pin_lead | close | pin $1k+ | 48-32 | 60.0 | 10.0 | 11.7 |
| pin_lead | close | pin $400-1k | 21-26 | 44.7 | -4.9 | -13.5 |
| pin_lead | close | receptions | 2-0 | 100.0 | 54.2 | 53.4 |
| pin_lead | close | recv_yds | 39-26 | 60.0 | 9.9 | 13.1 |
| pin_lead | close | rush_yds | 18-21 | 46.2 | -3.5 | -13.0 |
| td_steam | close | anytime_td | 24-69 | 25.8 | 3.8 | -7.5 |
| td_steam | close | pin $1k+ | 7-12 | 36.8 | 14.8 | -11.5 |
| td_steam | close | pin $400-1k | 3-3 | 50.0 | 28.0 | 1.8 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 28.0 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-1 | 0.0 | -22.0 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 1-1 | 50.0 | -7.9 | -27.2 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -57.9 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -57.9 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -42.1 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 6-5 | 54.5 | 5.2 | 2.8 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -9.5 | -37.2 |
| fd_move+pin_value | close | pass_yds | 7-7 | 50.0 | 0.0 | -5.8 |
| pin_lead+pin_value | close | pin $1k+ | 33-23 | 58.9 | 8.8 | 9.1 |
| fd_juice+pin_price | close | pin $1k+ | 4-2 | 66.7 | 15.9 | 20.7 |
| fd_move+pin_value | close | pin $1k+ | 41-35 | 53.9 | 3.8 | 1.7 |
| fd_move+pin_price | close | pin $1k+ | 9-7 | 56.2 | 7.6 | 6.0 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 2.8 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 2.8 | -21.0 |
| pin_price+td_steam | close | pin $1k+ | 0-1 | 0.0 | -22.0 | -100.0 |
| pin_lead+pin_value | close | pin $400-1k | 9-18 | 33.3 | -16.1 | -37.2 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.3 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-2 | 60.0 | 7.5 | 8.1 |
| fd_move+pin_value | close | pin $400-1k | 24-19 | 55.8 | 5.9 | 5.2 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -57.9 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -57.9 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -14.1 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 2-2 | 50.0 | 0.0 | -5.8 |
| fd_juice+pin_price | close | receptions | 7-3 | 70.0 | 17.5 | 26.5 |
| fd_move+pin_price | close | receptions | 3-3 | 50.0 | 1.4 | 21.5 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 54.2 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 54.2 | 58.1 |
| pin_lead+pin_value | close | receptions | 2-0 | 100.0 | 54.2 | 53.4 |
| pin_lead+pin_value | close | recv_yds | 24-20 | 54.5 | 4.5 | 2.8 |
| fd_move+pin_value | close | recv_yds | 43-33 | 56.6 | 6.5 | 6.7 |
| fd_move+pin_price | close | recv_yds | 8-6 | 57.1 | 6.7 | 7.7 |
| fd_move+pin_value | close | rush_yds | 17-16 | 51.5 | 1.6 | -2.9 |
| pin_lead+pin_value | close | rush_yds | 9-15 | 37.5 | -12.1 | -29.3 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.3 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -48.7 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -48.7 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -7.1 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.4 | 24.7 |
| pin_value | early | pin $400-1k | 0-1 | 0.0 | -50.8 | -100.0 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.7 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 45.8 | 64.9 |
| pin_value | early | recv_yds | 9-7 | 56.2 | 6.2 | 6.0 |
| pin_value | early | rush_yds | 7-5 | 58.3 | 8.8 | 9.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 18.0 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.3 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -30.0 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -4.2 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.3 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.3 | 114.0 |
| fd_move | early | pass_tds | 0-1 | 0.0 | -42.1 | -100.0 |
| fd_move | early | pass_yds | 6-3 | 66.7 | 17.5 | 25.1 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.2 | 25.1 |
| fd_move | early | receptions | 2-1 | 66.7 | 18.1 | 52.0 |
| fd_move | early | recv_yds | 28-15 | 65.1 | 15.0 | 22.2 |
| fd_move | early | rush_yds | 17-11 | 60.7 | 10.4 | 14.0 |
| fd_juice | early | pass_tds | 6-2 | 75.0 | 25.0 | 46.3 |
| fd_juice | early | receptions | 26-18 | 59.1 | 8.7 | 12.4 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 50.8 | 76.9 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.0 | -100.0 |
