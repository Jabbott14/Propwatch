# NFL prop scorecard

Generated 2026-12-21 00:35 UTC. 3033 graded props (434 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2143 on or after it (forward).**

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

Base rate: the over hit **47.3%** of 3033 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 52.4% of 1025
- **receptions**: over hit 47.6% of 848
- **rush_yds**: over hit 49.1% of 507
- **anytime_td**: over hit 23.3% of 309
- **pass_yds**: over hit 56.5% of 191
- **pass_tds**: over hit 42.5% of 153

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2143, over rate 48.3% of 2143.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.2 | 23.8 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-2 | 33.3 | 40.4 | -7.1 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 63-41 | 60.6 | 50.8 | 9.8 | +16.64 | 16.0 | 1.04 | 0.17 | 5.8 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 31-25 | 55.4 | 49.9 | 5.5 | +0.14 | 0.2 | 0.07 | -0.13 | 42.9 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 21.2 | -21.2 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 259-279 | 48.1 | 50.2 | -2.0 | -55.91 | -10.4 |  |  |  | DROP: below break-even |
| pin_price | 71-184 | 27.8 | 33.1 | -5.2 | -54.09 | -21.2 |  |  |  | DROP: below break-even |
| fd_move | 614-581 | 51.4 | 49.7 | 1.7 | -24.31 | -2.0 |  |  |  | no edge shown yet |
| fd_juice | 335-258 | 56.5 | 50.1 | 6.4 | +3.07 | 0.5 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 72-67 | 51.8 | 50.3 | 1.5 | -4.04 | -2.9 |  |  |  | no edge shown yet |
| td_steam | 26-65 | 28.6 | 21.2 | 7.4 | -1.57 | -1.7 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 71-73 | 49.3 | 50.0 | -0.7 | -10.17 | -7.1 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 39-44 | 47.0 | 50.1 | -3.1 | -11.2 | -13.5 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 4-8 | 33.3 | 49.1 | -15.7 | -4.49 | -37.4 |  |  |  | keep collecting (12/50) |
| fd_move+pin_price | 10-8 | 55.6 | 50.7 | 4.9 | +0.84 | 4.7 |  |  |  | keep collecting (18/50) |
| fd_juice+pin_lead | 2-2 | 50.0 | 49.6 | 0.4 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| fd_juice+pin_value | 2-2 | 50.0 | 49.6 | 0.4 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| pin_price+td_steam | 0-2 | 0.0 | 21.2 | -21.2 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 54.1 | 45.9 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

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
| pin_price | 7-5 | 58.3 | 39.2 | 19.1 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 80-48 | 62.5 | 50.2 | 12.3 | +24.47 | 19.1 | 1.46 | 0.1 | 4.7 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 45-29 | 60.8 | 49.9 | 10.9 | +9.93 | 13.4 | 0.04 | 0.84 | 47.3 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 23.3 | -23.3 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 400-406 | 49.6 | 50.2 | -0.5 | -60.36 | -7.5 |  |  |  | DROP: below break-even |
| pin_price | 122-241 | 33.6 | 36.5 | -2.9 | -46.05 | -12.7 |  |  |  | DROP: below break-even |
| fd_move | 854-812 | 51.3 | 49.9 | 1.4 | -38.29 | -2.3 |  |  |  | no edge shown yet |
| fd_juice | 463-360 | 56.3 | 50.6 | 5.7 | +8.14 | 1.0 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 94-89 | 51.4 | 50.1 | 1.3 | -7.0 | -3.8 |  |  |  | no edge shown yet |
| td_steam | 35-89 | 28.2 | 23.3 | 4.9 | -1.76 | -1.4 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 57-60 | 48.7 | 50.0 | -1.3 | -11.7 | -10.0 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 9-10 | 47.4 | 50.1 | -2.7 | -2.54 | -13.4 |  |  |  | keep collecting (19/50) |
| fd_move+pin_value | 95-90 | 51.4 | 50.1 | 1.2 | -5.93 | -3.2 |  |  |  | no edge shown yet |
| fd_move+pin_price | 20-15 | 57.1 | 49.8 | 7.3 | +4.33 | 12.4 |  |  |  | keep collecting (35/50) |
| fd_juice+pin_lead | 2-3 | 40.0 | 50.2 | -10.2 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 50.2 | -10.2 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 0-2 | 0.0 | 23.3 | -23.3 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 52.4 | 47.6 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-4 | 55.6 | 3.1 | -21.1 |
| pin_value | close | pass_yds | 43-52 | 45.3 | -6.2 | -14.7 |
| pin_value | close | pin $1k+ | 262-246 | 51.6 | 1.2 | -4.0 |
| pin_value | close | pin $400-1k | 127-151 | 45.7 | -4.2 | -14.6 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.8 | 3.4 |
| pin_value | close | receptions | 23-11 | 67.6 | 18.5 | 7.0 |
| pin_value | close | recv_yds | 224-228 | 49.6 | -0.5 | -6.4 |
| pin_value | close | rush_yds | 105-111 | 48.6 | -1.4 | -8.2 |
| pin_price | close | anytime_td | 37-150 | 19.8 | -3.5 | -21.1 |
| pin_price | close | pass_tds | 8-18 | 30.8 | -21.0 | -30.2 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.3 | -5.8 |
| pin_price | close | pin $1k+ | 73-142 | 34.0 | -1.8 | -9.2 |
| pin_price | close | pin $400-1k | 47-94 | 33.3 | -4.3 | -16.8 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -9.3 | -38.4 |
| pin_price | close | receptions | 34-42 | 44.7 | -5.2 | -9.1 |
| pin_price | close | recv_yds | 22-19 | 53.7 | 2.3 | 1.1 |
| pin_price | close | rush_yds | 16-7 | 69.6 | 19.7 | 36.1 |
| fd_move | close | pass_tds | 7-7 | 50.0 | -0.0 | 33.6 |
| fd_move | close | pass_yds | 91-79 | 53.5 | 5.1 | 0.9 |
| fd_move | close | pin $1k+ | 464-441 | 51.3 | 1.5 | -2.2 |
| fd_move | close | pin $400-1k | 311-293 | 51.5 | 1.5 | -1.6 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.4 | -20.4 |
| fd_move | close | receptions | 68-85 | 44.4 | -5.7 | -7.2 |
| fd_move | close | recv_yds | 460-443 | 50.9 | 1.0 | -4.1 |
| fd_move | close | rush_yds | 228-198 | 53.5 | 3.5 | 0.8 |
| fd_juice | close | pass_tds | 72-55 | 56.7 | 5.7 | 4.9 |
| fd_juice | close | pin $1k+ | 245-183 | 57.2 | 6.5 | 2.0 |
| fd_juice | close | pin $400-1k | 177-146 | 54.8 | 4.4 | -1.6 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 375-288 | 56.6 | 6.0 | 1.0 |
| fd_juice | close | recv_yds | 4-7 | 36.4 | -11.2 | -35.5 |
| fd_juice | close | rush_yds | 12-10 | 54.5 | 4.5 | -4.9 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.2 | 44.4 |
| pin_lead | close | pass_yds | 11-12 | 47.8 | -1.3 | -9.8 |
| pin_lead | close | pin $1k+ | 64-47 | 57.7 | 7.5 | 7.2 |
| pin_lead | close | pin $400-1k | 30-42 | 41.7 | -8.2 | -20.8 |
| pin_lead | close | receptions | 4-1 | 80.0 | 32.4 | 26.8 |
| pin_lead | close | recv_yds | 50-47 | 51.5 | 1.1 | -2.8 |
| pin_lead | close | rush_yds | 26-28 | 48.1 | -1.6 | -9.4 |
| td_steam | close | anytime_td | 35-89 | 28.2 | 4.9 | -1.4 |
| td_steam | close | pin $1k+ | 11-17 | 39.3 | 16.0 | -15.0 |
| td_steam | close | pin $400-1k | 4-4 | 50.0 | 26.7 | -1.6 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 26.7 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-2 | 0.0 | -23.3 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 9.2 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -57.5 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -57.5 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 7.5 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 8.1 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -10.1 | -37.2 |
| fd_move+pin_value | close | pass_yds | 14-14 | 50.0 | 0.0 | -5.8 |
| pin_lead+pin_value | close | pin $1k+ | 44-32 | 57.9 | 7.7 | 7.0 |
| fd_juice+pin_price | close | pin $1k+ | 6-4 | 60.0 | 11.0 | 10.5 |
| fd_move+pin_value | close | pin $1k+ | 62-54 | 53.4 | 3.3 | 0.7 |
| fd_move+pin_price | close | pin $1k+ | 13-10 | 56.5 | 6.9 | 6.5 |
| fd_juice+pin_lead | close | pin $1k+ | 2-1 | 66.7 | 18.5 | 4.6 |
| fd_juice+pin_value | close | pin $1k+ | 2-1 | 66.7 | 18.5 | 4.6 |
| pin_price+td_steam | close | pin $1k+ | 0-2 | 0.0 | -23.3 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 47.6 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 13-28 | 31.7 | -18.0 | -41.5 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.2 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-6 | 33.3 | -18.0 | -39.9 |
| fd_move+pin_value | close | pin $400-1k | 30-34 | 46.9 | -3.3 | -11.6 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -53.3 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -53.3 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -15.9 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 8-9 | 47.1 | -3.9 | -16.0 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -6.1 | 4.1 |
| fd_juice+pin_lead | close | receptions | 2-0 | 100.0 | 52.4 | 56.9 |
| fd_juice+pin_value | close | receptions | 2-0 | 100.0 | 52.4 | 56.9 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 52.4 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 31-35 | 47.0 | -3.2 | -11.5 |
| fd_move+pin_value | close | recv_yds | 54-55 | 49.5 | -0.7 | -6.6 |
| fd_move+pin_price | close | recv_yds | 11-8 | 57.9 | 6.8 | 9.1 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 47.6 | 88.5 |
| fd_move+pin_value | close | rush_yds | 27-21 | 56.2 | 6.2 | 6.0 |
| pin_lead+pin_value | close | rush_yds | 12-18 | 40.0 | -9.7 | -24.6 |
| fd_move+pin_price | close | rush_yds | 5-1 | 83.3 | 33.6 | 57.1 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -49.1 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -49.1 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -6.5 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.2 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.4 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.4 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 47.6 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.7 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 16.7 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 46.9 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -31.4 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -2.4 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.9 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 50.9 | 114.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 24.2 | 72.0 |
| fd_move | early | pass_yds | 10-5 | 66.7 | 16.2 | 25.1 |
| fd_move | early | pin $400-1k | 0-2 | 0.0 | -50.8 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.4 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 1.2 | 14.0 |
| fd_move | early | recv_yds | 39-21 | 65.0 | 14.3 | 22.1 |
| fd_move | early | rush_yds | 27-19 | 58.7 | 8.5 | 10.2 |
| fd_juice | early | pass_tds | 7-6 | 53.8 | 4.4 | 1.4 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -47.6 | -100.0 |
| fd_juice | early | receptions | 36-22 | 62.1 | 12.1 | 15.8 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 52.4 | 76.9 |
| fd_juice | early | rush_yds | 1-1 | 50.0 | 0.0 | -10.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -23.3 | -100.0 |
