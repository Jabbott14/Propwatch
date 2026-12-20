# NFL prop scorecard

Generated 2026-12-20 19:40 UTC. 2825 graded props (610 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1935 on or after it (forward).**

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

Base rate: the over hit **47.1%** of 2825 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 52.3% of 944
- **receptions**: over hit 47.3% of 789
- **rush_yds**: over hit 49.0% of 469
- **anytime_td**: over hit 22.5% of 307
- **pass_yds**: over hit 58.5% of 176
- **pass_tds**: over hit 44.3% of 140

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1935, over rate 48.1% of 1935.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.3 | 23.7 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-2 | 33.3 | 40.2 | -6.9 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 56-39 | 58.9 | 51.2 | 7.8 | +12.43 | 13.1 | 0.81 | 0.18 | 5.3 | no edge shown yet |
| fd_juice | 29-25 | 53.7 | 50.0 | 3.7 | -1.65 | -3.1 | 0.06 | -0.2 | 42.6 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 20.1 | -20.1 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 226-237 | 48.8 | 50.1 | -1.3 | -42.0 | -9.1 |  |  |  | DROP: below break-even |
| pin_price | 65-178 | 26.7 | 31.8 | -5.1 | -55.0 | -22.6 |  |  |  | DROP: below break-even |
| fd_move | 531-534 | 49.9 | 49.6 | 0.2 | -52.64 | -4.9 |  |  |  | DROP: below break-even |
| fd_juice | 295-237 | 55.5 | 50.1 | 5.3 | -6.88 | -1.3 |  |  |  | no edge shown yet |
| pin_lead | 66-58 | 53.2 | 50.5 | 2.7 | -0.02 | -0.0 |  |  |  | no edge shown yet |
| td_steam | 25-66 | 27.5 | 20.1 | 7.4 | -3.34 | -3.7 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 59-61 | 49.2 | 49.7 | -0.6 | -8.79 | -7.3 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 36-38 | 48.6 | 50.1 | -1.5 | -7.53 | -10.2 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 4-6 | 40.0 | 49.5 | -9.5 | -2.49 | -24.9 |  |  |  | keep collecting (10/50) |
| fd_move+pin_price | 9-8 | 52.9 | 50.6 | 2.4 | -0.04 | -0.3 |  |  |  | keep collecting (17/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 49.5 | 0.5 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 49.5 | 0.5 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| pin_price+td_steam | 0-2 | 0.0 | 20.1 | -20.1 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 54.2 | 45.8 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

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
| pin_value | 20-13 | 60.6 | 50.6 | 10.0 | +4.45 | 13.5 | -0.42 | -0.03 | 0.0 | keep collecting (33/50) |
| pin_price | 7-5 | 58.3 | 38.9 | 19.4 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 73-46 | 61.3 | 50.3 | 11.0 | +20.27 | 17.0 | 1.31 | 0.11 | 4.2 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 43-29 | 59.7 | 50.0 | 9.8 | +8.14 | 11.3 | 0.03 | 0.81 | 47.2 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 22.5 | -22.5 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 367-364 | 50.2 | 50.2 | 0.0 | -46.46 | -6.4 |  |  |  | no edge shown yet |
| pin_price | 116-235 | 33.0 | 35.8 | -2.7 | -46.96 | -13.4 |  |  |  | DROP: below break-even |
| fd_move | 771-765 | 50.2 | 49.8 | 0.4 | -66.62 | -4.3 |  |  |  | DROP: below break-even |
| fd_juice | 423-339 | 55.5 | 50.6 | 4.9 | -1.8 | -0.2 |  |  |  | beats break-even but not its base rate -- directional bias, not signal |
| pin_lead | 88-80 | 52.4 | 50.1 | 2.3 | -2.98 | -1.8 |  |  |  | no edge shown yet |
| td_steam | 34-90 | 27.4 | 22.5 | 4.9 | -3.53 | -2.8 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 54-54 | 50.0 | 50.0 | -0.0 | -8.03 | -7.4 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 9-8 | 52.9 | 50.1 | 2.8 | -0.54 | -3.2 |  |  |  | keep collecting (17/50) |
| fd_move+pin_value | 83-78 | 51.6 | 50.0 | 1.5 | -4.55 | -2.8 |  |  |  | no edge shown yet |
| fd_move+pin_price | 19-15 | 55.9 | 49.6 | 6.3 | +3.45 | 10.1 |  |  |  | keep collecting (34/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 50.7 | -17.3 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 50.7 | -17.3 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| pin_price+td_steam | 0-2 | 0.0 | 22.5 | -22.5 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 52.3 | 47.7 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-3 | 62.5 | 11.1 | -11.2 |
| pin_value | close | pass_yds | 38-44 | 46.3 | -5.3 | -12.6 |
| pin_value | close | pin $1k+ | 248-237 | 51.1 | 0.8 | -4.9 |
| pin_value | close | pin $400-1k | 108-118 | 47.8 | -1.9 | -10.4 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.6 | 3.4 |
| pin_value | close | receptions | 19-11 | 63.3 | 14.1 | 0.3 |
| pin_value | close | recv_yds | 206-206 | 50.0 | -0.0 | -5.6 |
| pin_value | close | rush_yds | 99-100 | 49.7 | -0.2 | -6.1 |
| pin_price | close | anytime_td | 35-150 | 18.9 | -3.6 | -23.0 |
| pin_price | close | pass_tds | 8-16 | 33.3 | -18.1 | -24.4 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.7 | -5.8 |
| pin_price | close | pin $1k+ | 72-142 | 33.6 | -1.6 | -9.6 |
| pin_price | close | pin $400-1k | 42-88 | 32.3 | -4.2 | -18.2 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -8.9 | -38.4 |
| pin_price | close | receptions | 32-38 | 45.7 | -4.2 | -7.0 |
| pin_price | close | recv_yds | 21-19 | 52.5 | 1.2 | -1.0 |
| pin_price | close | rush_yds | 15-7 | 68.2 | 18.3 | 33.7 |
| fd_move | close | pass_tds | 5-6 | 45.5 | -5.1 | 19.1 |
| fd_move | close | pass_yds | 84-74 | 53.2 | 5.2 | 0.2 |
| fd_move | close | pin $1k+ | 440-433 | 50.4 | 0.7 | -3.9 |
| fd_move | close | pin $400-1k | 254-255 | 49.9 | -0.1 | -4.7 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.3 | -20.4 |
| fd_move | close | receptions | 65-82 | 44.2 | -5.9 | -7.3 |
| fd_move | close | recv_yds | 416-412 | 50.2 | 0.3 | -5.4 |
| fd_move | close | rush_yds | 201-191 | 51.3 | 1.2 | -3.4 |
| fd_juice | close | pass_tds | 69-49 | 58.5 | 7.4 | 8.5 |
| fd_juice | close | pin $1k+ | 237-180 | 56.8 | 6.1 | 1.5 |
| fd_juice | close | pin $400-1k | 148-129 | 53.4 | 3.0 | -3.6 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 339-274 | 55.3 | 4.7 | -1.1 |
| fd_juice | close | recv_yds | 3-7 | 30.0 | -17.7 | -47.1 |
| fd_juice | close | rush_yds | 12-9 | 57.1 | 7.1 | -0.4 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 22.1 | 44.4 |
| pin_lead | close | pass_yds | 10-12 | 45.5 | -3.8 | -14.3 |
| pin_lead | close | pin $1k+ | 61-45 | 57.5 | 7.3 | 7.2 |
| pin_lead | close | pin $400-1k | 27-35 | 43.5 | -6.3 | -17.2 |
| pin_lead | close | receptions | 3-1 | 75.0 | 27.7 | 19.6 |
| pin_lead | close | recv_yds | 48-41 | 53.9 | 3.3 | 1.7 |
| pin_lead | close | rush_yds | 24-25 | 49.0 | -0.7 | -7.9 |
| td_steam | close | anytime_td | 34-90 | 27.4 | 4.9 | -2.8 |
| td_steam | close | pin $1k+ | 11-17 | 39.3 | 16.8 | -15.0 |
| td_steam | close | pin $400-1k | 3-5 | 37.5 | 15.0 | -23.7 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.5 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-2 | 0.0 | -22.5 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 11.0 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -55.7 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -55.7 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 5.7 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 8.4 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -8.1 | -37.2 |
| fd_move+pin_value | close | pass_yds | 10-10 | 50.0 | 0.9 | -5.7 |
| pin_lead+pin_value | close | pin $1k+ | 42-30 | 58.3 | 8.1 | 8.1 |
| fd_juice+pin_price | close | pin $1k+ | 6-4 | 60.0 | 10.6 | 10.5 |
| fd_move+pin_value | close | pin $1k+ | 54-52 | 50.9 | 0.8 | -4.0 |
| fd_move+pin_price | close | pin $1k+ | 12-10 | 54.5 | 5.2 | 2.8 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 1.8 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 1.8 | -21.0 |
| pin_price+td_steam | close | pin $1k+ | 0-2 | 0.0 | -22.5 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 47.7 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 12-24 | 33.3 | -16.2 | -38.6 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.2 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-4 | 42.9 | -8.3 | -22.8 |
| fd_move+pin_value | close | pin $400-1k | 26-24 | 52.0 | 2.1 | -2.0 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -55.7 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -55.7 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -15.6 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 8-7 | 53.3 | 2.4 | -4.8 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -6.0 | 4.1 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 52.7 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 52.7 | 58.1 |
| pin_lead+pin_value | close | receptions | 3-0 | 100.0 | 52.7 | 59.4 |
| pin_lead+pin_value | close | recv_yds | 30-30 | 50.0 | -0.3 | -5.8 |
| fd_move+pin_value | close | recv_yds | 50-47 | 51.5 | 1.3 | -2.8 |
| fd_move+pin_price | close | recv_yds | 11-8 | 57.9 | 6.8 | 9.1 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 47.7 | 88.5 |
| fd_move+pin_value | close | rush_yds | 23-21 | 52.3 | 2.3 | -1.5 |
| pin_lead+pin_value | close | rush_yds | 11-17 | 39.3 | -10.4 | -25.9 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.2 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -49.0 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -49.0 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -8.5 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.2 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.3 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.7 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 47.3 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.8 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.5 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.3 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -30.7 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -2.7 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.8 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.0 | 114.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 22.4 | 72.0 |
| fd_move | early | pass_yds | 10-4 | 71.4 | 20.2 | 34.1 |
| fd_move | early | pin $400-1k | 0-2 | 0.0 | -50.7 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.3 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 1.4 | 14.0 |
| fd_move | early | recv_yds | 37-20 | 64.9 | 14.2 | 21.9 |
| fd_move | early | rush_yds | 22-19 | 53.7 | 3.5 | 0.8 |
| fd_juice | early | pass_tds | 7-6 | 53.8 | 4.3 | 1.4 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -47.3 | -100.0 |
| fd_juice | early | receptions | 34-22 | 60.7 | 10.6 | 13.2 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 52.3 | 76.9 |
| fd_juice | early | rush_yds | 1-1 | 50.0 | 0.0 | -10.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.5 | -100.0 |
