# NFL prop scorecard

Generated 2026-12-13 19:42 UTC. 2333 graded props (598 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 1443 on or after it (forward).**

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

Base rate: the over hit **45.7%** of 2333 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 51.0% of 783
- **receptions**: over hit 46.2% of 652
- **rush_yds**: over hit 48.7% of 384
- **anytime_td**: over hit 19.8% of 253
- **pass_yds**: over hit 56.2% of 144
- **pass_tds**: over hit 41.0% of 117

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=1443, over rate 46.2% of 1443.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 1-1 | 50.0 | 52.6 | -2.6 | -0.12 | -6.2 | -1.0 | -0.1 | 0.0 | keep collecting (2/50) |
| pin_price | 1-2 | 33.3 | 39.4 | -6.0 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 36-26 | 58.1 | 50.4 | 7.7 | +6.46 | 10.4 | 0.27 | 0.42 | 6.5 | no edge shown yet |
| fd_juice | 20-16 | 55.6 | 50.3 | 5.3 | +0.93 | 2.6 | 0.08 | -0.39 | 41.7 | keep collecting (36/50) |
| td_steam | 0-1 | 0.0 | 15.7 | -15.7 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 175-165 | 51.5 | 50.3 | 1.2 | -13.78 | -4.1 |  |  |  | no edge shown yet |
| pin_price | 41-136 | 23.2 | 27.8 | -4.6 | -62.8 | -35.5 |  |  |  | DROP: below break-even |
| fd_move | 392-404 | 49.2 | 49.6 | -0.4 | -48.81 | -6.1 |  |  |  | DROP: below break-even |
| fd_juice | 219-174 | 55.7 | 50.5 | 5.2 | -5.86 | -1.5 |  |  |  | no edge shown yet |
| pin_lead | 48-38 | 55.8 | 50.0 | 5.8 | +4.67 | 5.4 |  |  |  | no edge shown yet |
| td_steam | 15-56 | 21.1 | 15.7 | 5.5 | -17.78 | -25.0 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 46-44 | 51.1 | 50.0 | 1.1 | -3.29 | -3.7 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 25-27 | 48.1 | 49.9 | -1.8 | -5.75 | -11.1 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 2-2 | 50.0 | 49.2 | 0.8 | -0.29 | -7.3 |  |  |  | keep collecting (4/50) |
| fd_move+pin_price | 6-6 | 50.0 | 49.8 | 0.2 | -0.7 | -5.8 |  |  |  | keep collecting (12/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 48.7 | 1.3 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 48.7 | 1.3 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| pin_price+td_steam | 0-1 | 0.0 | 15.7 | -15.7 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |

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
| pin_value | 18-13 | 58.1 | 50.4 | 7.6 | +2.68 | 8.6 | -0.58 | -0.03 | 0.0 | keep collecting (31/50) |
| pin_price | 7-5 | 58.3 | 37.9 | 20.4 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 53-33 | 61.6 | 49.9 | 11.7 | +14.3 | 16.6 | 1.12 | 0.25 | 4.7 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 34-20 | 63.0 | 50.3 | 12.7 | +10.73 | 19.9 | 0.04 | 1.03 | 48.1 | PROMOTE: beats break-even and its own base rate |
| td_steam | 0-2 | 0.0 | 19.8 | -19.8 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 316-292 | 52.0 | 50.1 | 1.8 | -18.24 | -3.0 |  |  |  | no edge shown yet |
| pin_price | 92-193 | 32.3 | 34.1 | -1.8 | -54.76 | -19.2 |  |  |  | DROP: below break-even |
| fd_move | 632-635 | 49.9 | 49.9 | -0.0 | -62.79 | -5.0 |  |  |  | DROP: below break-even |
| fd_juice | 347-276 | 55.7 | 51.0 | 4.7 | -0.78 | -0.1 |  |  |  | beats break-even but not its base rate -- directional bias, not signal |
| pin_lead | 70-60 | 53.8 | 49.9 | 4.0 | +1.71 | 1.3 |  |  |  | no edge shown yet |
| td_steam | 24-80 | 23.1 | 19.8 | 3.3 | -17.96 | -17.3 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 43-43 | 50.0 | 49.9 | 0.1 | -6.25 | -7.3 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-4 | 63.6 | 51.3 | 12.4 | +1.65 | 15.0 |  |  |  | keep collecting (11/50) |
| fd_move+pin_value | 70-61 | 53.4 | 50.1 | 3.3 | +0.95 | 0.7 |  |  |  | no edge shown yet |
| fd_move+pin_price | 16-13 | 55.2 | 49.2 | 6.0 | +2.79 | 9.6 |  |  |  | keep collecting (29/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 51.3 | -17.9 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 51.3 | -17.9 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| pin_price+td_steam | 0-1 | 0.0 | 19.8 | -19.8 | -1.0 | -100.0 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 4-3 | 57.1 | 5.9 | -18.1 |
| pin_value | close | pass_yds | 31-34 | 47.7 | -3.9 | -10.1 |
| pin_value | close | pin $1k+ | 215-192 | 52.8 | 2.5 | -1.7 |
| pin_value | close | pin $400-1k | 94-91 | 50.8 | 1.0 | -4.6 |
| pin_value | close | pin limit <$400 | 7-9 | 43.8 | -6.7 | -17.9 |
| pin_value | close | receptions | 16-7 | 69.6 | 20.7 | 10.6 |
| pin_value | close | recv_yds | 179-167 | 51.7 | 1.7 | -2.4 |
| pin_value | close | rush_yds | 86-81 | 51.5 | 1.6 | -2.8 |
| pin_price | close | anytime_td | 26-124 | 17.3 | -2.4 | -34.7 |
| pin_price | close | pass_tds | 6-13 | 31.6 | -19.8 | -28.5 |
| pin_price | close | pass_yds | 4-5 | 44.4 | -6.2 | -16.2 |
| pin_price | close | pin $1k+ | 57-117 | 32.8 | -1.0 | -19.0 |
| pin_price | close | pin $400-1k | 33-71 | 31.7 | -2.9 | -18.2 |
| pin_price | close | pin limit <$400 | 2-5 | 28.6 | -7.4 | -38.4 |
| pin_price | close | receptions | 27-30 | 47.4 | -2.0 | -2.2 |
| pin_price | close | recv_yds | 17-15 | 53.1 | 2.5 | 0.1 |
| pin_price | close | rush_yds | 12-6 | 66.7 | 17.0 | 30.0 |
| fd_move | close | pass_tds | 3-6 | 33.3 | -19.7 | -10.2 |
| fd_move | close | pass_yds | 69-59 | 53.9 | 5.7 | 1.6 |
| fd_move | close | pin $1k+ | 365-364 | 50.1 | 0.3 | -4.5 |
| fd_move | close | pin $400-1k | 203-208 | 49.4 | -0.7 | -5.7 |
| fd_move | close | pin limit <$400 | 15-19 | 44.1 | -6.0 | -15.8 |
| fd_move | close | receptions | 56-69 | 44.8 | -5.6 | -6.1 |
| fd_move | close | recv_yds | 342-344 | 49.9 | -0.1 | -6.2 |
| fd_move | close | rush_yds | 162-157 | 50.8 | 0.7 | -4.4 |
| fd_juice | close | pass_tds | 58-41 | 58.6 | 7.0 | 8.6 |
| fd_juice | close | pin $1k+ | 195-152 | 56.2 | 4.9 | -0.1 |
| fd_juice | close | pin $400-1k | 125-102 | 55.1 | 4.6 | -0.3 |
| fd_juice | close | pin limit <$400 | 4-3 | 57.1 | 5.5 | -0.1 |
| fd_juice | close | receptions | 277-224 | 55.3 | 4.3 | -1.4 |
| fd_juice | close | recv_yds | 3-5 | 37.5 | -11.5 | -33.8 |
| fd_juice | close | rush_yds | 9-6 | 60.0 | 9.7 | 4.0 |
| pin_lead | close | pass_tds | 2-1 | 66.7 | 13.7 | 46.8 |
| pin_lead | close | pass_yds | 8-10 | 44.4 | -4.9 | -16.2 |
| pin_lead | close | pin $1k+ | 49-34 | 59.0 | 9.1 | 9.7 |
| pin_lead | close | pin $400-1k | 21-26 | 44.7 | -5.0 | -13.5 |
| pin_lead | close | receptions | 3-0 | 100.0 | 53.8 | 59.4 |
| pin_lead | close | recv_yds | 39-27 | 59.1 | 8.9 | 11.4 |
| pin_lead | close | rush_yds | 18-22 | 45.0 | -4.6 | -15.2 |
| td_steam | close | anytime_td | 24-80 | 23.1 | 3.3 | -17.3 |
| td_steam | close | pin $1k+ | 7-13 | 35.0 | 15.2 | -15.9 |
| td_steam | close | pin $400-1k | 3-4 | 42.9 | 23.1 | -12.8 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 30.2 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-1 | 0.0 | -19.8 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 1-1 | 50.0 | -9.0 | -27.2 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -59.0 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -59.0 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -41.0 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 6-5 | 54.5 | 5.1 | 2.8 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -10.4 | -37.2 |
| fd_move+pin_value | close | pass_yds | 8-7 | 53.3 | 2.9 | 0.5 |
| pin_lead+pin_value | close | pin $1k+ | 34-25 | 57.6 | 7.6 | 6.4 |
| fd_juice+pin_price | close | pin $1k+ | 4-2 | 66.7 | 16.2 | 20.7 |
| fd_move+pin_value | close | pin $1k+ | 44-40 | 52.4 | 2.2 | -1.3 |
| fd_move+pin_price | close | pin $1k+ | 9-8 | 52.9 | 4.2 | -0.2 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 2.6 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 2.6 | -21.0 |
| pin_price+td_steam | close | pin $1k+ | 0-1 | 0.0 | -19.8 | -100.0 |
| pin_lead+pin_value | close | pin $400-1k | 9-18 | 33.3 | -16.2 | -37.2 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.3 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-2 | 60.0 | 7.7 | 8.1 |
| fd_move+pin_value | close | pin $400-1k | 24-19 | 55.8 | 5.9 | 5.2 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -59.0 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -59.0 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -14.4 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 2-2 | 50.0 | 0.0 | -5.8 |
| fd_juice+pin_price | close | receptions | 7-3 | 70.0 | 17.7 | 26.5 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -5.5 | 4.1 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 53.8 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 53.8 | 58.1 |
| pin_lead+pin_value | close | receptions | 3-0 | 100.0 | 53.8 | 59.4 |
| pin_lead+pin_value | close | recv_yds | 24-21 | 53.3 | 3.3 | 0.5 |
| fd_move+pin_value | close | recv_yds | 45-38 | 54.2 | 4.1 | 2.2 |
| fd_move+pin_price | close | recv_yds | 8-6 | 57.1 | 6.6 | 7.7 |
| fd_move+pin_value | close | rush_yds | 17-16 | 51.5 | 1.6 | -2.9 |
| pin_lead+pin_value | close | rush_yds | 9-16 | 36.0 | -13.5 | -32.1 |
| fd_move+pin_price | close | rush_yds | 4-1 | 80.0 | 30.3 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -48.7 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -48.7 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -6.2 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.4 | 24.7 |
| pin_value | early | pin $400-1k | 0-1 | 0.0 | -51.0 | -100.0 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.5 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 46.2 | 64.9 |
| pin_value | early | recv_yds | 9-7 | 56.2 | 6.1 | 6.0 |
| pin_value | early | rush_yds | 7-5 | 58.3 | 8.8 | 9.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 20.2 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 48.3 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -28.6 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -3.8 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 15.4 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.3 | 114.0 |
| fd_move | early | pass_tds | 0-1 | 0.0 | -41.0 | -100.0 |
| fd_move | early | pass_yds | 6-3 | 66.7 | 17.4 | 25.1 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.2 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 1.9 | 14.0 |
| fd_move | early | recv_yds | 28-16 | 63.6 | 13.5 | 19.5 |
| fd_move | early | rush_yds | 17-11 | 60.7 | 10.4 | 14.0 |
| fd_juice | early | pass_tds | 6-2 | 75.0 | 25.0 | 46.3 |
| fd_juice | early | receptions | 26-18 | 59.1 | 8.7 | 12.4 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 51.0 | 76.9 |
| fd_juice | early | rush_yds | 1-0 | 100.0 | 48.7 | 80.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -19.8 | -100.0 |
