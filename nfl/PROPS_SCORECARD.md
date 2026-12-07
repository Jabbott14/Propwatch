# NFL prop scorecard

Generated 2026-12-07 02:30 UTC. 2217 graded props (287 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1327 on or after it (forward).**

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

Base rate: the over hit **45.9%** of 2217 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 50.5% of 752
- **receptions**: over hit 45.4% of 625
- **rush_yds**: over hit 48.9% of 368
- **anytime_td**: over hit 22.1% of 222
- **pass_yds**: over hit 56.5% of 138
- **pass_tds**: over hit 42.0% of 112

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1327, over rate 46.6% of 1327.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 1-1 | 50.0 | 51.9 | -1.9 | -0.12 | -6.2 | -1.0 | -0.1 | 0.0 | keep collecting (2/50) |
| pin_price | 1-2 | 33.3 | 40.9 | -7.5 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 36-24 | 60.0 | 50.3 | 9.7 | +8.46 | 14.1 | 0.32 | 0.49 | 6.7 | no edge shown yet |
| fd_juice | 19-16 | 54.3 | 50.4 | 3.8 | +0.13 | 0.4 | 0.09 | -0.4 | 42.9 | keep collecting (35/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 160-144 | 52.6 | 50.1 | 2.5 | -4.98 | -1.6 |  |  |  | no edge shown yet |
| pin_price | 39-117 | 25.0 | 30.6 | -5.6 | -50.48 | -32.4 |  |  |  | DROP: below break-even |
| fd_move | 364-368 | 49.7 | 49.6 | 0.1 | -39.54 | -5.4 |  |  |  | no edge shown yet |
| fd_juice | 213-162 | 56.8 | 50.6 | 6.2 | +1.18 | 0.3 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 47-35 | 57.3 | 50.0 | 7.4 | +6.96 | 8.5 |  |  |  | no edge shown yet |
| td_steam | 15-43 | 25.9 | 18.2 | 7.7 | -4.78 | -8.2 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 43-37 | 53.8 | 49.8 | 3.9 | +1.05 | 1.3 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 24-24 | 50.0 | 49.8 | 0.2 | -3.46 | -7.2 |  |  |  | keep collecting (48/50) |
| fd_juice+pin_price | 2-2 | 50.0 | 50.3 | -0.3 | -0.29 | -7.3 |  |  |  | keep collecting (4/50) |
| fd_move+pin_price | 6-5 | 54.5 | 49.6 | 5.0 | +0.3 | 2.7 |  |  |  | keep collecting (11/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 48.4 | 1.6 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 48.4 | 1.6 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |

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
| pin_price | 7-5 | 58.3 | 39.0 | 19.3 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 53-31 | 63.1 | 49.9 | 13.2 | +16.3 | 19.4 | 1.17 | 0.3 | 4.8 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 33-20 | 62.3 | 50.3 | 11.9 | +9.93 | 18.7 | 0.04 | 1.05 | 49.1 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 22.1 | -22.1 | -1.0 | -100.0 | 0.0 | 8.3 | 100.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 301-271 | 52.6 | 50.1 | 2.5 | -9.44 | -1.6 |  |  |  | no edge shown yet |
| pin_price | 90-174 | 34.1 | 36.2 | -2.1 | -42.44 | -16.1 |  |  |  | DROP: below break-even |
| fd_move | 604-599 | 50.2 | 49.9 | 0.3 | -53.52 | -4.4 |  |  |  | DROP: below break-even |
| fd_juice | 341-264 | 56.4 | 51.2 | 5.2 | +6.26 | 1.0 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 69-57 | 54.8 | 49.8 | 4.9 | +4.0 | 3.2 |  |  |  | no edge shown yet |
| td_steam | 24-67 | 26.4 | 22.1 | 4.3 | -4.96 | -5.5 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 42-40 | 51.2 | 49.9 | 1.3 | -3.96 | -4.8 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-4 | 63.6 | 51.8 | 11.9 | +1.65 | 15.0 |  |  |  | keep collecting (11/50) |
| fd_move+pin_value | 67-54 | 55.4 | 50.0 | 5.4 | +5.29 | 4.4 |  |  |  | no edge shown yet |
| fd_move+pin_price | 16-12 | 57.1 | 49.1 | 8.1 | +3.79 | 13.5 |  |  |  | keep collecting (28/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 50.8 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 50.8 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 4-3 | 57.1 | 6.0 | -18.1 |
| pin_value | close | pass_yds | 28-33 | 45.9 | -5.5 | -13.5 |
| pin_value | close | pin $1k+ | 201-172 | 53.9 | 3.6 | 0.5 |
| pin_value | close | pin $400-1k | 94-91 | 50.8 | 1.1 | -4.6 |
| pin_value | close | pin limit <$400 | 6-8 | 42.9 | -7.3 | -19.6 |
| pin_value | close | receptions | 12-6 | 66.7 | 18.2 | 5.7 |
| pin_value | close | recv_yds | 173-152 | 53.2 | 3.2 | 0.5 |
| pin_value | close | rush_yds | 84-77 | 52.2 | 2.3 | -1.6 |
| pin_price | close | anytime_td | 25-106 | 19.1 | -3.0 | -30.2 |
| pin_price | close | pass_tds | 6-13 | 31.6 | -19.7 | -28.5 |
| pin_price | close | pass_yds | 4-5 | 44.4 | -6.3 | -16.2 |
| pin_price | close | pin $1k+ | 56-106 | 34.6 | -1.0 | -14.4 |
| pin_price | close | pin $400-1k | 32-63 | 33.7 | -3.5 | -17.3 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -8.2 | -38.4 |
| pin_price | close | receptions | 26-29 | 47.3 | -2.1 | -2.6 |
| pin_price | close | recv_yds | 17-15 | 53.1 | 2.8 | 0.1 |
| pin_price | close | rush_yds | 12-6 | 66.7 | 16.9 | 30.0 |
| fd_move | close | pass_tds | 2-6 | 25.0 | -27.0 | -31.2 |
| fd_move | close | pass_yds | 66-56 | 54.1 | 5.9 | 2.0 |
| fd_move | close | pin $1k+ | 337-334 | 50.2 | 0.5 | -4.4 |
| fd_move | close | pin $400-1k | 203-208 | 49.4 | -0.7 | -5.7 |
| fd_move | close | pin limit <$400 | 15-16 | 48.4 | -1.7 | -7.6 |
| fd_move | close | receptions | 52-59 | 46.8 | -3.6 | -2.3 |
| fd_move | close | recv_yds | 331-326 | 50.4 | 0.4 | -5.2 |
| fd_move | close | rush_yds | 153-152 | 50.2 | 0.1 | -5.6 |
| fd_juice | close | pass_tds | 57-38 | 60.0 | 8.6 | 11.7 |
| fd_juice | close | pin $1k+ | 190-140 | 57.6 | 6.2 | 2.3 |
| fd_juice | close | pin $400-1k | 125-102 | 55.1 | 4.4 | -0.3 |
| fd_juice | close | pin limit <$400 | 4-3 | 57.1 | 5.2 | -0.1 |
| fd_juice | close | receptions | 273-216 | 55.8 | 4.7 | -0.6 |
| fd_juice | close | recv_yds | 3-4 | 42.9 | -6.6 | -24.4 |
| fd_juice | close | rush_yds | 8-6 | 57.1 | 7.0 | -1.5 |
| pin_lead | close | pass_tds | 2-1 | 66.7 | 14.0 | 46.8 |
| pin_lead | close | pass_yds | 8-10 | 44.4 | -4.8 | -16.2 |
| pin_lead | close | pin $1k+ | 48-31 | 60.8 | 10.8 | 13.1 |
| pin_lead | close | pin $400-1k | 21-26 | 44.7 | -4.9 | -13.5 |
| pin_lead | close | receptions | 2-0 | 100.0 | 54.6 | 53.4 |
| pin_lead | close | recv_yds | 39-26 | 60.0 | 9.9 | 13.1 |
| pin_lead | close | rush_yds | 18-20 | 47.4 | -2.3 | -10.7 |
| td_steam | close | anytime_td | 24-67 | 26.4 | 4.3 | -5.5 |
| td_steam | close | pin $1k+ | 7-11 | 38.9 | 16.8 | -6.6 |
| td_steam | close | pin $400-1k | 3-3 | 50.0 | 27.9 | 1.8 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.9 | -33.4 |
| pin_lead+pin_value | close | pass_tds | 1-1 | 50.0 | -8.0 | -27.2 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -58.0 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -58.0 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -42.0 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 6-5 | 54.5 | 5.1 | 2.8 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -10.1 | -37.2 |
| fd_move+pin_value | close | pass_yds | 7-7 | 50.0 | 0.0 | -5.8 |
| pin_lead+pin_value | close | pin $1k+ | 33-22 | 60.0 | 9.9 | 11.0 |
| fd_juice+pin_price | close | pin $1k+ | 4-2 | 66.7 | 15.7 | 20.7 |
| fd_move+pin_value | close | pin $1k+ | 41-34 | 54.7 | 4.6 | 3.0 |
| fd_move+pin_price | close | pin $1k+ | 9-7 | 56.2 | 7.6 | 6.0 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 2.8 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 2.8 | -21.0 |
| pin_lead+pin_value | close | pin $400-1k | 9-18 | 33.3 | -16.2 | -37.2 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.2 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-2 | 60.0 | 7.3 | 8.1 |
| fd_move+pin_value | close | pin $400-1k | 24-19 | 55.8 | 6.0 | 5.2 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -58.0 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -58.0 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -13.8 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 2-1 | 66.7 | 16.5 | 25.7 |
| fd_juice+pin_price | close | receptions | 7-3 | 70.0 | 17.3 | 26.5 |
| fd_move+pin_price | close | receptions | 3-3 | 50.0 | 1.5 | 21.5 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 54.6 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 54.6 | 58.1 |
| pin_lead+pin_value | close | receptions | 2-0 | 100.0 | 54.6 | 53.4 |
| pin_lead+pin_value | close | recv_yds | 24-20 | 54.5 | 4.5 | 2.8 |
| fd_move+pin_value | close | recv_yds | 43-31 | 58.1 | 8.0 | 9.5 |
| fd_move+pin_price | close | recv_yds | 8-6 | 57.1 | 6.8 | 7.7 |
| fd_move+pin_value | close | rush_yds | 17-16 | 51.5 | 1.6 | -2.9 |
| pin_lead+pin_value | close | rush_yds | 9-14 | 39.1 | -10.4 | -26.2 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.2 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -48.9 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -48.9 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -6.5 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.3 | 24.7 |
| pin_value | early | pin $400-1k | 0-1 | 0.0 | -50.5 | -100.0 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.7 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 45.4 | 64.9 |
| pin_value | early | recv_yds | 9-7 | 56.2 | 6.2 | 6.0 |
| pin_value | early | rush_yds | 7-5 | 58.3 | 8.7 | 9.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.9 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.2 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -29.9 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -4.6 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.1 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.1 | 114.0 |
| fd_move | early | pass_tds | 0-1 | 0.0 | -42.0 | -100.0 |
| fd_move | early | pass_yds | 6-3 | 66.7 | 17.4 | 25.1 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.3 | 25.1 |
| fd_move | early | receptions | 2-1 | 66.7 | 18.2 | 52.0 |
| fd_move | early | recv_yds | 28-15 | 65.1 | 15.0 | 22.2 |
| fd_move | early | rush_yds | 17-11 | 60.7 | 10.5 | 14.0 |
| fd_juice | early | pass_tds | 6-2 | 75.0 | 25.0 | 46.3 |
| fd_juice | early | receptions | 26-18 | 59.1 | 8.7 | 12.4 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 50.5 | 76.9 |
| td_steam | early | anytime_td | 0-1 | 0.0 | -22.1 | -100.0 |
