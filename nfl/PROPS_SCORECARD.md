# NFL prop scorecard

Generated 2026-12-17 09:41 UTC. 2708 graded props (298 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1818 on or after it (forward).**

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

Base rate: the over hit **46.8%** of 2708 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 51.8% of 912
- **receptions**: over hit 46.8% of 763
- **rush_yds**: over hit 49.2% of 451
- **anytime_td**: over hit 22.1% of 276
- **pass_yds**: over hit 57.1% of 170
- **pass_tds**: over hit 43.4% of 136

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1818, over rate 47.7% of 1818.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.0 | 24.0 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-2 | 33.3 | 40.3 | -7.0 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 51-38 | 57.3 | 51.0 | 6.3 | +7.63 | 8.6 | 0.9 | 0.21 | 4.5 | no edge shown yet |
| fd_juice | 27-23 | 54.0 | 50.0 | 4.0 | -1.01 | -2.0 | 0.06 | -0.28 | 44.0 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 19.2 | -19.2 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 213-211 | 50.2 | 50.2 | 0.0 | -27.66 | -6.5 |  |  |  | no edge shown yet |
| pin_price | 59-163 | 26.6 | 31.9 | -5.3 | -60.59 | -27.3 |  |  |  | DROP: below break-even |
| fd_move | 502-509 | 49.7 | 49.7 | -0.0 | -55.05 | -5.4 |  |  |  | DROP: below break-even |
| fd_juice | 280-227 | 55.2 | 50.3 | 4.9 | -8.63 | -1.7 |  |  |  | no edge shown yet |
| pin_lead | 65-54 | 54.6 | 50.5 | 4.1 | +3.1 | 2.6 |  |  |  | no edge shown yet |
| td_steam | 22-54 | 28.9 | 19.2 | 9.7 | -0.11 | -0.1 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 54-52 | 50.9 | 50.0 | 1.0 | -4.21 | -4.0 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 36-34 | 51.4 | 50.3 | 1.2 | -3.53 | -5.0 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 4-6 | 40.0 | 49.4 | -9.4 | -2.49 | -24.9 |  |  |  | keep collecting (10/50) |
| fd_move+pin_price | 8-8 | 50.0 | 50.7 | -0.7 | -0.93 | -5.8 |  |  |  | keep collecting (16/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 49.3 | 0.7 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 49.3 | 0.7 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| pin_price+td_steam | 0-1 | 0.0 | 19.2 | -19.2 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 53.4 | 46.6 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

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
| pin_price | 7-5 | 58.3 | 38.8 | 19.5 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 68-45 | 60.2 | 50.3 | 9.9 | +15.47 | 13.7 | 1.41 | 0.13 | 3.5 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 41-27 | 60.3 | 49.9 | 10.4 | +8.78 | 12.9 | 0.03 | 0.82 | 48.5 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 22.1 | -22.1 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 354-338 | 51.2 | 50.2 | 1.0 | -32.12 | -4.6 |  |  |  | no edge shown yet |
| pin_price | 110-220 | 33.3 | 36.0 | -2.7 | -52.55 | -15.9 |  |  |  | DROP: below break-even |
| fd_move | 742-740 | 50.1 | 49.9 | 0.2 | -69.03 | -4.7 |  |  |  | DROP: below break-even |
| fd_juice | 408-329 | 55.4 | 50.8 | 4.6 | -3.55 | -0.5 |  |  |  | beats break-even but not its base rate -- directional bias, not signal |
| pin_lead | 87-76 | 53.4 | 50.1 | 3.2 | +0.14 | 0.1 |  |  |  | no edge shown yet |
| td_steam | 31-78 | 28.4 | 22.1 | 6.3 | -0.29 | -0.3 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 54-50 | 51.9 | 50.1 | 1.8 | -4.03 | -3.9 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 9-8 | 52.9 | 50.2 | 2.8 | -0.54 | -3.2 |  |  |  | keep collecting (17/50) |
| fd_move+pin_value | 78-69 | 53.1 | 50.1 | 2.9 | +0.03 | 0.0 |  |  |  | no edge shown yet |
| fd_move+pin_price | 18-15 | 54.5 | 49.6 | 5.0 | +2.56 | 7.8 |  |  |  | keep collecting (33/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 50.9 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 50.9 | -17.5 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| pin_price+td_steam | 0-1 | 0.0 | 22.1 | -22.1 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 51.8 | 48.2 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-3 | 62.5 | 10.8 | -11.2 |
| pin_value | close | pass_yds | 36-40 | 47.4 | -4.3 | -10.7 |
| pin_value | close | pin $1k+ | 236-211 | 52.8 | 2.4 | -1.9 |
| pin_value | close | pin $400-1k | 107-118 | 47.6 | -2.2 | -10.9 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.6 | 3.4 |
| pin_value | close | receptions | 19-10 | 65.5 | 16.3 | 3.7 |
| pin_value | close | recv_yds | 198-193 | 50.6 | 0.6 | -4.4 |
| pin_value | close | rush_yds | 96-92 | 51.1 | 1.1 | -3.6 |
| pin_price | close | anytime_td | 30-138 | 17.9 | -4.2 | -29.9 |
| pin_price | close | pass_tds | 8-15 | 34.8 | -16.7 | -21.1 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.4 | -5.8 |
| pin_price | close | pin $1k+ | 67-132 | 33.7 | -1.7 | -14.5 |
| pin_price | close | pin $400-1k | 41-83 | 33.1 | -4.0 | -17.0 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -8.6 | -38.4 |
| pin_price | close | receptions | 32-37 | 46.4 | -3.5 | -5.7 |
| pin_price | close | recv_yds | 20-18 | 52.6 | 1.6 | -0.8 |
| pin_price | close | rush_yds | 15-7 | 68.2 | 18.3 | 33.7 |
| fd_move | close | pass_tds | 3-6 | 33.3 | -18.9 | -10.2 |
| fd_move | close | pass_yds | 82-71 | 53.6 | 5.3 | 1.0 |
| fd_move | close | pin $1k+ | 413-410 | 50.2 | 0.4 | -4.4 |
| fd_move | close | pin $400-1k | 254-253 | 50.1 | 0.1 | -4.4 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.3 | -20.4 |
| fd_move | close | receptions | 64-78 | 45.1 | -5.2 | -5.8 |
| fd_move | close | recv_yds | 402-399 | 50.2 | 0.2 | -5.5 |
| fd_move | close | rush_yds | 191-186 | 50.7 | 0.6 | -4.6 |
| fd_juice | close | pass_tds | 67-49 | 57.8 | 6.5 | 7.0 |
| fd_juice | close | pin $1k+ | 225-171 | 56.8 | 5.9 | 1.4 |
| fd_juice | close | pin $400-1k | 148-129 | 53.4 | 2.9 | -3.6 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 326-267 | 55.0 | 4.2 | -1.7 |
| fd_juice | close | recv_yds | 3-5 | 37.5 | -10.7 | -33.8 |
| fd_juice | close | rush_yds | 12-8 | 60.0 | 9.9 | 4.6 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.7 | 44.4 |
| pin_lead | close | pass_yds | 10-11 | 47.6 | -2.0 | -10.2 |
| pin_lead | close | pin $1k+ | 60-41 | 59.4 | 9.2 | 10.7 |
| pin_lead | close | pin $400-1k | 27-35 | 43.5 | -6.4 | -17.2 |
| pin_lead | close | receptions | 3-1 | 75.0 | 28.2 | 19.6 |
| pin_lead | close | recv_yds | 48-39 | 55.2 | 4.7 | 4.0 |
| pin_lead | close | rush_yds | 23-24 | 48.9 | -0.8 | -8.0 |
| td_steam | close | anytime_td | 31-78 | 28.4 | 6.3 | -0.3 |
| td_steam | close | pin $1k+ | 9-13 | 40.9 | 18.8 | -9.0 |
| td_steam | close | pin $400-1k | 3-4 | 42.9 | 20.8 | -12.8 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.9 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-1 | 0.0 | -22.1 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 10.0 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 6.6 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-5 | 61.5 | 12.1 | 16.0 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -9.6 | -37.2 |
| fd_move+pin_value | close | pass_yds | 10-9 | 52.6 | 3.0 | -0.8 |
| pin_lead+pin_value | close | pin $1k+ | 42-26 | 61.8 | 11.5 | 14.5 |
| fd_juice+pin_price | close | pin $1k+ | 6-4 | 60.0 | 10.7 | 10.5 |
| fd_move+pin_value | close | pin $1k+ | 49-43 | 53.3 | 3.0 | 0.4 |
| fd_move+pin_price | close | pin $1k+ | 11-10 | 52.4 | 3.0 | -1.3 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 2.0 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 2.0 | -21.0 |
| pin_price+td_steam | close | pin $1k+ | 0-1 | 0.0 | -22.1 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 48.2 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 12-24 | 33.3 | -16.4 | -38.6 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.2 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-4 | 42.9 | -8.5 | -22.8 |
| fd_move+pin_value | close | pin $400-1k | 26-24 | 52.0 | 2.1 | -2.0 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -15.1 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 8-7 | 53.3 | 2.3 | -4.8 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -5.8 | 4.1 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 53.2 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 53.2 | 58.1 |
| pin_lead+pin_value | close | receptions | 3-0 | 100.0 | 53.2 | 59.4 |
| pin_lead+pin_value | close | recv_yds | 30-28 | 51.7 | 1.5 | -2.5 |
| fd_move+pin_value | close | recv_yds | 47-42 | 52.8 | 2.5 | -0.5 |
| fd_move+pin_price | close | recv_yds | 10-8 | 55.6 | 4.6 | 4.7 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 48.2 | 88.5 |
| fd_move+pin_value | close | rush_yds | 21-18 | 53.8 | 3.9 | 1.5 |
| pin_lead+pin_value | close | rush_yds | 11-16 | 40.7 | -8.9 | -23.2 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.2 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -49.2 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -49.2 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -7.1 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.2 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.4 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.6 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 46.8 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.7 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.9 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.3 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -30.3 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -3.2 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.6 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 50.8 | 114.0 |
| fd_move | early | pass_tds | 0-1 | 0.0 | -43.4 | -100.0 |
| fd_move | early | pass_yds | 10-4 | 71.4 | 20.4 | 34.1 |
| fd_move | early | pin $400-1k | 0-2 | 0.0 | -50.5 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.4 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 1.6 | 14.0 |
| fd_move | early | recv_yds | 35-19 | 64.8 | 14.3 | 21.7 |
| fd_move | early | rush_yds | 21-19 | 52.5 | 2.4 | -1.4 |
| fd_juice | early | pass_tds | 7-6 | 53.8 | 4.4 | 1.4 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -46.8 | -100.0 |
| fd_juice | early | receptions | 32-21 | 60.4 | 10.3 | 13.3 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 51.8 | 76.9 |
| fd_juice | early | rush_yds | 1-0 | 100.0 | 49.2 | 80.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.1 | -100.0 |
