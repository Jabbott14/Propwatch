# NFL prop scorecard

Generated 2026-11-30 03:33 UTC. 1783 graded props (251 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 893 on or after it (forward).**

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

Base rate: the over hit **44.5%** of 1783 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 48.5% of 608
- **receptions**: over hit 43.8% of 489
- **rush_yds**: over hit 50.2% of 307
- **anytime_td**: over hit 21.1% of 180
- **pass_yds**: over hit 53.2% of 111
- **pass_tds**: over hit 37.5% of 88

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=893, over rate 44.0% of 893.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 1-1 | 50.0 | 48.5 | 1.5 | -0.12 | -6.2 | -1.0 | -0.1 | 0.0 | keep collecting (2/50) |
| pin_price | 1-2 | 33.3 | 41.2 | -7.9 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 28-15 | 65.1 | 49.2 | 15.9 | +10.2 | 23.7 | 0.65 | -0.07 | 4.7 | keep collecting (43/50) |
| fd_juice | 17-11 | 60.7 | 50.9 | 9.8 | +3.79 | 13.5 | 0.11 | 0.1 | 42.9 | keep collecting (28/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 116-98 | 54.2 | 50.3 | 3.9 | +3.34 | 1.6 |  |  |  | no edge shown yet |
| pin_price | 25-77 | 24.5 | 25.9 | -1.4 | -38.97 | -38.2 |  |  |  | DROP: below break-even |
| fd_move | 249-244 | 50.5 | 49.7 | 0.8 | -18.59 | -3.8 |  |  |  | no edge shown yet |
| fd_juice | 144-104 | 58.1 | 51.5 | 6.6 | +8.09 | 3.3 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 34-19 | 64.2 | 50.2 | 13.9 | +10.79 | 20.4 |  |  |  | PROMOTE: beats break-even and its own base rate |
| td_steam | 7-34 | 17.1 | 15.2 | 1.9 | -13.87 | -33.8 |  |  |  | keep collecting (41/50) |
| fd_move+pin_value | 32-24 | 57.1 | 50.2 | 6.9 | +4.32 | 7.7 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 18-13 | 58.1 | 50.3 | 7.7 | +2.63 | 8.5 |  |  |  | keep collecting (31/50) |
| fd_juice+pin_price | 2-2 | 50.0 | 50.0 | 0.0 | -0.29 | -7.3 |  |  |  | keep collecting (4/50) |
| fd_move+pin_price | 4-3 | 57.1 | 47.8 | 9.3 | +0.54 | 7.7 |  |  |  | keep collecting (7/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 48.8 | 1.2 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 48.8 | 1.2 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |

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
| pin_value | 18-13 | 58.1 | 50.3 | 7.7 | +2.68 | 8.6 | -0.58 | -0.03 | 0.0 | keep collecting (31/50) |
| pin_price | 7-5 | 58.3 | 39.0 | 19.3 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 45-22 | 67.2 | 49.4 | 17.7 | +18.04 | 26.9 | 1.6 | -0.11 | 3.0 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 31-15 | 67.4 | 50.3 | 17.1 | +13.59 | 29.5 | 0.04 | 1.57 | 50.0 | keep collecting (46/50) |
| td_steam | 0-1 | 0.0 | 21.1 | -21.1 | -1.0 | -100.0 | 0.0 | 8.3 | 100.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 257-225 | 53.3 | 50.1 | 3.2 | -1.12 | -0.2 |  |  |  | no edge shown yet |
| pin_price | 76-134 | 36.2 | 35.4 | 0.8 | -30.93 | -14.7 |  |  |  | DROP: below break-even |
| fd_move | 489-475 | 50.7 | 50.0 | 0.8 | -32.57 | -3.4 |  |  |  | no edge shown yet |
| fd_juice | 272-206 | 56.9 | 51.7 | 5.2 | +13.17 | 2.8 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 56-41 | 57.7 | 50.1 | 7.6 | +7.83 | 8.1 |  |  |  | no edge shown yet |
| td_steam | 16-58 | 21.6 | 21.1 | 0.5 | -14.05 | -19.0 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 36-29 | 55.4 | 50.3 | 5.1 | +2.13 | 3.3 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-4 | 63.6 | 52.3 | 11.4 | +1.65 | 15.0 |  |  |  | keep collecting (11/50) |
| fd_move+pin_value | 56-41 | 57.7 | 50.0 | 7.8 | +8.56 | 8.8 |  |  |  | no edge shown yet |
| fd_move+pin_price | 14-10 | 58.3 | 48.4 | 9.9 | +4.03 | 16.8 |  |  |  | keep collecting (24/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 52.1 | -18.8 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 52.1 | -18.8 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 4-3 | 57.1 | 5.4 | -18.1 |
| pin_value | close | pass_yds | 23-25 | 47.9 | -3.3 | -9.7 |
| pin_value | close | pin $1k+ | 181-151 | 54.5 | 4.3 | 1.8 |
| pin_value | close | pin $400-1k | 70-66 | 51.5 | 1.6 | -3.2 |
| pin_value | close | pin limit <$400 | 6-8 | 42.9 | -7.3 | -19.6 |
| pin_value | close | receptions | 8-5 | 61.5 | 13.0 | -1.2 |
| pin_value | close | recv_yds | 147-124 | 54.2 | 4.3 | 2.4 |
| pin_value | close | rush_yds | 75-68 | 52.4 | 2.4 | -1.0 |
| pin_price | close | anytime_td | 22-84 | 20.8 | -0.4 | -32.5 |
| pin_price | close | pass_tds | 4-8 | 33.3 | -20.8 | -23.1 |
| pin_price | close | pass_yds | 3-5 | 37.5 | -12.5 | -29.3 |
| pin_price | close | pin $1k+ | 52-93 | 35.9 | 1.0 | -12.8 |
| pin_price | close | pin $400-1k | 22-37 | 37.3 | 0.5 | -18.2 |
| pin_price | close | pin limit <$400 | 2-4 | 33.3 | 0.1 | -28.2 |
| pin_price | close | receptions | 21-20 | 51.2 | 2.0 | 6.0 |
| pin_price | close | recv_yds | 16-12 | 57.1 | 8.2 | 7.7 |
| pin_price | close | rush_yds | 10-5 | 66.7 | 16.7 | 26.5 |
| fd_move | close | pass_tds | 2-6 | 25.0 | -28.1 | -31.2 |
| fd_move | close | pass_yds | 52-45 | 53.6 | 4.6 | 1.1 |
| fd_move | close | pin $1k+ | 298-290 | 50.7 | 0.7 | -3.5 |
| fd_move | close | pin $400-1k | 137-144 | 48.8 | -1.3 | -6.8 |
| fd_move | close | pin limit <$400 | 15-14 | 51.7 | 2.2 | -1.3 |
| fd_move | close | receptions | 38-45 | 45.8 | -4.6 | -2.5 |
| fd_move | close | recv_yds | 271-255 | 51.5 | 1.5 | -3.1 |
| fd_move | close | rush_yds | 126-124 | 50.4 | 0.4 | -5.1 |
| fd_juice | close | pass_tds | 42-31 | 57.5 | 5.3 | 7.4 |
| fd_juice | close | pin $1k+ | 174-123 | 58.6 | 6.6 | 4.7 |
| fd_juice | close | pin $400-1k | 79-67 | 54.1 | 3.1 | -0.9 |
| fd_juice | close | pin limit <$400 | 4-3 | 57.1 | 4.5 | -0.1 |
| fd_juice | close | receptions | 221-167 | 57.0 | 5.4 | 2.4 |
| fd_juice | close | recv_yds | 2-3 | 40.0 | -11.5 | -29.5 |
| fd_juice | close | rush_yds | 7-5 | 58.3 | 8.3 | 0.6 |
| pin_lead | close | pass_tds | 1-1 | 50.0 | -12.5 | -27.2 |
| pin_lead | close | pass_yds | 7-6 | 53.8 | 4.1 | 1.5 |
| pin_lead | close | pin $1k+ | 44-23 | 65.7 | 15.5 | 22.7 |
| pin_lead | close | pin $400-1k | 12-18 | 40.0 | -10.1 | -24.6 |
| pin_lead | close | receptions | 1-0 | 100.0 | 56.2 | 58.1 |
| pin_lead | close | recv_yds | 31-19 | 62.0 | 12.1 | 16.9 |
| pin_lead | close | rush_yds | 16-15 | 51.6 | 1.6 | -2.7 |
| td_steam | close | anytime_td | 16-58 | 21.6 | 0.5 | -19.0 |
| td_steam | close | pin $1k+ | 5-12 | 29.4 | 8.3 | -37.8 |
| td_steam | close | pin $400-1k | 1-1 | 50.0 | 28.9 | -27.2 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 28.9 | -33.4 |
| pin_lead+pin_value | close | pass_tds | 1-1 | 50.0 | -12.5 | -27.2 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -62.5 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -62.5 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -37.5 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 5-3 | 62.5 | 12.5 | 17.8 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -13.5 | -37.2 |
| fd_move+pin_value | close | pass_yds | 7-5 | 58.3 | 7.8 | 10.0 |
| pin_lead+pin_value | close | pin $1k+ | 29-16 | 64.4 | 14.1 | 19.8 |
| fd_juice+pin_price | close | pin $1k+ | 4-2 | 66.7 | 15.6 | 20.7 |
| fd_move+pin_value | close | pin $1k+ | 37-26 | 58.7 | 8.6 | 10.7 |
| fd_move+pin_price | close | pin $1k+ | 9-7 | 56.2 | 7.8 | 6.0 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 3.0 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 3.0 | -21.0 |
| pin_lead+pin_value | close | pin $400-1k | 7-13 | 35.0 | -15.2 | -34.0 |
| fd_move+pin_price | close | pin $400-1k | 4-1 | 80.0 | 30.0 | 78.1 |
| fd_juice+pin_price | close | pin $400-1k | 3-2 | 60.0 | 6.3 | 8.1 |
| fd_move+pin_value | close | pin $400-1k | 17-14 | 54.8 | 5.2 | 3.4 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -62.5 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -62.5 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -12.0 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 2-1 | 66.7 | 17.2 | 25.7 |
| fd_juice+pin_price | close | receptions | 7-3 | 70.0 | 16.3 | 26.5 |
| fd_move+pin_price | close | receptions | 2-3 | 40.0 | -6.3 | 8.2 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 56.2 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 56.2 | 58.1 |
| pin_lead+pin_value | close | receptions | 1-0 | 100.0 | 56.2 | 58.1 |
| pin_lead+pin_value | close | recv_yds | 20-15 | 57.1 | 7.1 | 7.7 |
| fd_move+pin_value | close | recv_yds | 35-24 | 59.3 | 9.5 | 11.8 |
| fd_move+pin_price | close | recv_yds | 8-5 | 61.5 | 12.3 | 16.0 |
| fd_move+pin_value | close | rush_yds | 14-12 | 53.8 | 3.8 | 1.5 |
| pin_lead+pin_value | close | rush_yds | 9-10 | 47.4 | -2.7 | -10.7 |
| fd_move+pin_price | close | rush_yds | 3-0 | 100.0 | 50.1 | 88.5 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -50.2 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -50.2 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -3.2 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.4 | 24.7 |
| pin_value | early | pin $400-1k | 0-1 | 0.0 | -48.5 | -100.0 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.4 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 43.8 | 64.9 |
| pin_value | early | recv_yds | 9-7 | 56.2 | 6.4 | 6.0 |
| pin_value | early | rush_yds | 7-5 | 58.3 | 8.3 | 9.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 18.9 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.2 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -28.7 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -6.2 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 14.6 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 49.8 | 114.0 |
| fd_move | early | pass_yds | 5-2 | 71.4 | 22.8 | 34.1 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.7 | 25.1 |
| fd_move | early | receptions | 1-1 | 50.0 | 6.2 | 22.0 |
| fd_move | early | recv_yds | 26-12 | 68.4 | 18.8 | 28.4 |
| fd_move | early | rush_yds | 13-7 | 65.0 | 15.0 | 22.0 |
| fd_juice | early | pass_tds | 5-0 | 100.0 | 47.5 | 101.6 |
| fd_juice | early | receptions | 25-15 | 62.5 | 12.5 | 19.3 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 48.5 | 76.9 |
| td_steam | early | anytime_td | 0-1 | 0.0 | -21.1 | -100.0 |
