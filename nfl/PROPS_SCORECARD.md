# NFL prop scorecard

Generated 2026-12-19 17:14 UTC. 2746 graded props (305 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1856 on or after it (forward).**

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

Base rate: the over hit **46.9%** of 2746 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 52.0% of 922
- **receptions**: over hit 47.0% of 771
- **rush_yds**: over hit 48.8% of 457
- **anytime_td**: over hit 22.4% of 286
- **pass_yds**: over hit 57.6% of 172
- **pass_tds**: over hit 44.2% of 138

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1856, over rate 47.8% of 1856.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.2 | 23.8 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-2 | 33.3 | 40.3 | -7.0 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 54-38 | 58.7 | 51.1 | 7.6 | +11.68 | 12.7 | 0.87 | 0.22 | 5.4 | no edge shown yet |
| fd_juice | 29-23 | 55.8 | 50.0 | 5.7 | +0.35 | 0.7 | 0.06 | -0.27 | 42.3 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 19.7 | -19.7 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 216-221 | 49.4 | 50.1 | -0.7 | -34.95 | -8.0 |  |  |  | no edge shown yet |
| pin_price | 60-168 | 26.3 | 32.0 | -5.6 | -63.19 | -27.7 |  |  |  | DROP: below break-even |
| fd_move | 513-519 | 49.7 | 49.7 | 0.0 | -54.07 | -5.2 |  |  |  | DROP: below break-even |
| fd_juice | 284-228 | 55.5 | 50.2 | 5.3 | -7.02 | -1.4 |  |  |  | no edge shown yet |
| pin_lead | 65-55 | 54.2 | 50.5 | 3.7 | +2.1 | 1.7 |  |  |  | no edge shown yet |
| td_steam | 24-58 | 29.3 | 19.7 | 9.5 | +3.99 | 4.9 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 54-55 | 49.5 | 49.9 | -0.4 | -7.21 | -6.6 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 36-35 | 50.7 | 50.2 | 0.5 | -4.53 | -6.4 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 4-6 | 40.0 | 49.6 | -9.6 | -2.49 | -24.9 |  |  |  | keep collecting (10/50) |
| fd_move+pin_price | 8-8 | 50.0 | 50.6 | -0.6 | -0.93 | -5.8 |  |  |  | keep collecting (16/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 49.1 | 0.9 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 49.1 | 0.9 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| pin_price+td_steam | 0-2 | 0.0 | 19.7 | -19.7 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 53.7 | 46.3 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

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
| pin_price | 7-5 | 58.3 | 38.9 | 19.4 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 71-45 | 61.2 | 50.3 | 10.9 | +19.52 | 16.8 | 1.37 | 0.14 | 4.3 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 43-27 | 61.4 | 50.0 | 11.5 | +10.14 | 14.5 | 0.03 | 0.8 | 47.1 | PROMOTE: beats break-even and its own base rate |
| td_steam | 0-2 | 0.0 | 22.4 | -22.4 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 357-348 | 50.6 | 50.1 | 0.5 | -39.4 | -5.6 |  |  |  | no edge shown yet |
| pin_price | 111-225 | 33.0 | 36.0 | -3.0 | -55.15 | -16.4 |  |  |  | DROP: below break-even |
| fd_move | 753-750 | 50.1 | 49.9 | 0.2 | -68.05 | -4.5 |  |  |  | DROP: below break-even |
| fd_juice | 412-330 | 55.5 | 50.7 | 4.8 | -1.94 | -0.3 |  |  |  | beats break-even but not its base rate -- directional bias, not signal |
| pin_lead | 87-77 | 53.0 | 50.1 | 3.0 | -0.86 | -0.5 |  |  |  | no edge shown yet |
| td_steam | 33-82 | 28.7 | 22.4 | 6.3 | +3.81 | 3.3 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 54-51 | 51.4 | 50.0 | 1.4 | -5.03 | -4.8 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 9-8 | 52.9 | 50.2 | 2.7 | -0.54 | -3.2 |  |  |  | keep collecting (17/50) |
| fd_move+pin_value | 78-72 | 52.0 | 50.1 | 1.9 | -2.97 | -2.0 |  |  |  | no edge shown yet |
| fd_move+pin_price | 18-15 | 54.5 | 49.6 | 5.0 | +2.56 | 7.8 |  |  |  | keep collecting (33/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 50.5 | -17.2 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 50.5 | -17.2 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| pin_price+td_steam | 0-2 | 0.0 | 22.4 | -22.4 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 52.0 | 48.0 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-3 | 62.5 | 11.1 | -11.2 |
| pin_value | close | pass_yds | 36-42 | 46.2 | -5.4 | -13.0 |
| pin_value | close | pin $1k+ | 238-221 | 51.9 | 1.5 | -3.6 |
| pin_value | close | pin $400-1k | 108-118 | 47.8 | -2.0 | -10.4 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.7 | 3.4 |
| pin_value | close | receptions | 19-10 | 65.5 | 16.3 | 3.7 |
| pin_value | close | recv_yds | 200-198 | 50.3 | 0.2 | -5.2 |
| pin_value | close | rush_yds | 97-95 | 50.5 | 0.6 | -4.6 |
| pin_price | close | anytime_td | 31-142 | 17.9 | -4.5 | -30.0 |
| pin_price | close | pass_tds | 8-15 | 34.8 | -16.5 | -21.1 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.5 | -5.8 |
| pin_price | close | pin $1k+ | 67-137 | 32.8 | -2.5 | -16.6 |
| pin_price | close | pin $400-1k | 42-83 | 33.6 | -3.4 | -15.0 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -8.7 | -38.4 |
| pin_price | close | receptions | 32-38 | 45.7 | -4.2 | -7.0 |
| pin_price | close | recv_yds | 20-18 | 52.6 | 1.5 | -0.8 |
| pin_price | close | rush_yds | 15-7 | 68.2 | 18.3 | 33.7 |
| fd_move | close | pass_tds | 5-6 | 45.5 | -5.1 | 19.1 |
| fd_move | close | pass_yds | 84-71 | 54.2 | 5.9 | 2.2 |
| fd_move | close | pin $1k+ | 423-419 | 50.2 | 0.5 | -4.2 |
| fd_move | close | pin $400-1k | 254-254 | 50.0 | -0.0 | -4.5 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.3 | -20.4 |
| fd_move | close | receptions | 64-80 | 44.4 | -5.7 | -7.1 |
| fd_move | close | recv_yds | 405-405 | 50.0 | 0.0 | -5.9 |
| fd_move | close | rush_yds | 195-188 | 50.9 | 0.9 | -4.1 |
| fd_juice | close | pass_tds | 67-49 | 57.8 | 6.7 | 7.0 |
| fd_juice | close | pin $1k+ | 227-172 | 56.9 | 6.0 | 1.5 |
| fd_juice | close | pin $400-1k | 148-129 | 53.4 | 2.9 | -3.6 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 330-268 | 55.2 | 4.5 | -1.4 |
| fd_juice | close | recv_yds | 3-5 | 37.5 | -10.5 | -33.8 |
| fd_juice | close | rush_yds | 12-8 | 60.0 | 9.9 | 4.6 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 22.1 | 44.4 |
| pin_lead | close | pass_yds | 10-11 | 47.6 | -2.0 | -10.2 |
| pin_lead | close | pin $1k+ | 60-42 | 58.8 | 8.6 | 9.6 |
| pin_lead | close | pin $400-1k | 27-35 | 43.5 | -6.3 | -17.2 |
| pin_lead | close | receptions | 3-1 | 75.0 | 28.0 | 19.6 |
| pin_lead | close | recv_yds | 48-40 | 54.5 | 4.1 | 2.8 |
| pin_lead | close | rush_yds | 23-24 | 48.9 | -0.6 | -8.0 |
| td_steam | close | anytime_td | 33-82 | 28.7 | 6.3 | 3.3 |
| td_steam | close | pin $1k+ | 10-16 | 38.5 | 16.1 | -14.9 |
| td_steam | close | pin $400-1k | 3-4 | 42.9 | 20.5 | -12.8 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.6 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-2 | 0.0 | -22.4 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 10.9 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -55.8 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -55.8 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 5.8 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-5 | 61.5 | 12.1 | 16.0 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -9.1 | -37.2 |
| fd_move+pin_value | close | pass_yds | 10-9 | 52.6 | 3.0 | -0.8 |
| pin_lead+pin_value | close | pin $1k+ | 42-27 | 60.9 | 10.6 | 12.9 |
| fd_juice+pin_price | close | pin $1k+ | 6-4 | 60.0 | 10.5 | 10.5 |
| fd_move+pin_value | close | pin $1k+ | 49-46 | 51.6 | 1.4 | -2.8 |
| fd_move+pin_price | close | pin $1k+ | 11-10 | 52.4 | 3.0 | -1.3 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 2.1 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 2.1 | -21.0 |
| pin_price+td_steam | close | pin $1k+ | 0-2 | 0.0 | -22.4 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 48.0 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 12-24 | 33.3 | -16.3 | -38.6 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.2 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-4 | 42.9 | -8.4 | -22.8 |
| fd_move+pin_value | close | pin $400-1k | 26-24 | 52.0 | 2.1 | -2.0 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -55.8 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -55.8 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -15.3 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 8-7 | 53.3 | 2.3 | -4.8 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -5.8 | 4.1 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 53.0 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 53.0 | 58.1 |
| pin_lead+pin_value | close | receptions | 3-0 | 100.0 | 53.0 | 59.4 |
| pin_lead+pin_value | close | recv_yds | 30-29 | 50.8 | 0.6 | -4.2 |
| fd_move+pin_value | close | recv_yds | 47-44 | 51.6 | 1.3 | -2.6 |
| fd_move+pin_price | close | recv_yds | 10-8 | 55.6 | 4.5 | 4.7 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 48.0 | 88.5 |
| fd_move+pin_value | close | rush_yds | 21-19 | 52.5 | 2.6 | -1.0 |
| pin_lead+pin_value | close | rush_yds | 11-16 | 40.7 | -8.8 | -23.2 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.2 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -48.8 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -48.8 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -7.6 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.3 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.3 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.6 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 47.0 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.8 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.6 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.3 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -30.6 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -3.0 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.7 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.2 | 114.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 22.5 | 72.0 |
| fd_move | early | pass_yds | 10-4 | 71.4 | 20.3 | 34.1 |
| fd_move | early | pin $400-1k | 0-2 | 0.0 | -50.4 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.3 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 1.5 | 14.0 |
| fd_move | early | recv_yds | 36-19 | 65.5 | 14.9 | 22.9 |
| fd_move | early | rush_yds | 21-19 | 52.5 | 2.3 | -1.4 |
| fd_juice | early | pass_tds | 7-6 | 53.8 | 4.3 | 1.4 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -47.0 | -100.0 |
| fd_juice | early | receptions | 34-21 | 61.8 | 11.8 | 15.3 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 52.0 | 76.9 |
| fd_juice | early | rush_yds | 1-0 | 100.0 | 48.8 | 80.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.4 | -100.0 |
