# NFL prop scorecard

Generated 2026-11-30 02:59 UTC. 1707 graded props (352 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 817 on or after it (forward).**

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

Base rate: the over hit **43.9%** of 1707 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 48.3% of 580
- **receptions**: over hit 43.5% of 469
- **rush_yds**: over hit 49.3% of 290
- **anytime_td**: over hit 20.6% of 180
- **pass_yds**: over hit 53.3% of 105
- **pass_tds**: over hit 36.1% of 83

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=817, over rate 42.8% of 817.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 1-1 | 50.0 | 47.9 | 2.1 | -0.12 | -6.2 | -1.0 | -0.1 | 0.0 | keep collecting (2/50) |
| pin_price | 1-2 | 33.3 | 41.2 | -7.8 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 27-14 | 65.9 | 49.2 | 16.6 | +10.32 | 25.2 | 0.59 | -0.07 | 4.9 | keep collecting (41/50) |
| fd_juice | 15-11 | 57.7 | 50.7 | 7.0 | +1.47 | 5.7 | 0.12 | -0.19 | 42.3 | keep collecting (26/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 104-93 | 52.8 | 50.4 | 2.4 | -2.28 | -1.2 |  |  |  | no edge shown yet |
| pin_price | 23-78 | 22.8 | 25.0 | -2.3 | -43.04 | -42.6 |  |  |  | DROP: below break-even |
| fd_move | 228-218 | 51.1 | 49.6 | 1.5 | -12.28 | -2.8 |  |  |  | no edge shown yet |
| fd_juice | 127-98 | 56.4 | 51.6 | 4.8 | +0.99 | 0.4 |  |  |  | no edge shown yet |
| pin_lead | 28-18 | 60.9 | 50.0 | 10.9 | +6.48 | 14.1 |  |  |  | keep collecting (46/50) |
| td_steam | 7-34 | 17.1 | 14.3 | 2.8 | -13.87 | -33.8 |  |  |  | keep collecting (41/50) |
| fd_move+pin_value | 29-23 | 55.8 | 50.2 | 5.6 | +2.66 | 5.1 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 15-13 | 53.6 | 50.4 | 3.2 | -0.03 | -0.1 |  |  |  | keep collecting (28/50) |
| fd_juice+pin_price | 2-2 | 50.0 | 49.5 | 0.5 | -0.29 | -7.3 |  |  |  | keep collecting (4/50) |
| fd_move+pin_price | 4-3 | 57.1 | 47.1 | 10.0 | +0.54 | 7.7 |  |  |  | keep collecting (7/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 47.7 | 2.3 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 47.7 | 2.3 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |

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
| pin_value | 18-13 | 58.1 | 50.2 | 7.8 | +2.68 | 8.6 | -0.58 | -0.03 | 0.0 | keep collecting (31/50) |
| pin_price | 7-5 | 58.3 | 38.8 | 19.6 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 44-21 | 67.7 | 49.5 | 18.2 | +18.16 | 27.9 | 1.58 | -0.11 | 3.1 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 29-15 | 65.9 | 50.2 | 15.7 | +11.27 | 25.6 | 0.05 | 1.47 | 50.0 | keep collecting (44/50) |
| td_steam | 0-1 | 0.0 | 20.6 | -20.6 | -1.0 | -100.0 | 0.0 | 8.3 | 100.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 245-220 | 52.7 | 50.0 | 2.6 | -6.74 | -1.4 |  |  |  | no edge shown yet |
| pin_price | 74-135 | 35.4 | 35.0 | 0.4 | -35.0 | -16.7 |  |  |  | DROP: below break-even |
| fd_move | 468-449 | 51.0 | 50.0 | 1.1 | -26.26 | -2.9 |  |  |  | no edge shown yet |
| fd_juice | 255-200 | 56.0 | 51.7 | 4.3 | +6.07 | 1.3 |  |  |  | beats break-even but not its base rate -- directional bias, not signal |
| pin_lead | 50-40 | 55.6 | 50.0 | 5.5 | +3.52 | 3.9 |  |  |  | no edge shown yet |
| td_steam | 16-58 | 21.6 | 20.6 | 1.1 | -14.05 | -19.0 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 33-29 | 53.2 | 50.3 | 2.9 | -0.53 | -0.9 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-4 | 63.6 | 52.3 | 11.3 | +1.65 | 15.0 |  |  |  | keep collecting (11/50) |
| fd_move+pin_value | 53-40 | 57.0 | 49.9 | 7.1 | +6.9 | 7.4 |  |  |  | no edge shown yet |
| fd_move+pin_price | 14-10 | 58.3 | 48.3 | 10.0 | +4.03 | 16.8 |  |  |  | keep collecting (24/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 52.2 | -18.9 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 52.2 | -18.9 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 4-2 | 66.7 | 16.7 | -4.5 |
| pin_value | close | pass_yds | 21-25 | 45.7 | -5.7 | -13.9 |
| pin_value | close | pin $1k+ | 172-146 | 54.1 | 4.0 | 0.9 |
| pin_value | close | pin $400-1k | 67-66 | 50.4 | 0.5 | -5.3 |
| pin_value | close | pin limit <$400 | 6-8 | 42.9 | -7.1 | -19.6 |
| pin_value | close | receptions | 8-5 | 61.5 | 13.0 | -1.2 |
| pin_value | close | recv_yds | 142-121 | 54.0 | 4.0 | 1.9 |
| pin_value | close | rush_yds | 70-67 | 51.1 | 1.2 | -3.6 |
| pin_price | close | anytime_td | 21-85 | 19.8 | -0.7 | -35.2 |
| pin_price | close | pass_tds | 4-8 | 33.3 | -21.3 | -23.1 |
| pin_price | close | pass_yds | 3-5 | 37.5 | -12.5 | -29.3 |
| pin_price | close | pin $1k+ | 50-94 | 34.7 | 0.2 | -15.7 |
| pin_price | close | pin $400-1k | 22-37 | 37.3 | 0.7 | -18.2 |
| pin_price | close | pin limit <$400 | 2-4 | 33.3 | 0.5 | -28.2 |
| pin_price | close | receptions | 20-20 | 50.0 | 0.7 | 3.3 |
| pin_price | close | recv_yds | 16-12 | 57.1 | 8.4 | 7.7 |
| pin_price | close | rush_yds | 10-5 | 66.7 | 16.7 | 26.5 |
| fd_move | close | pass_tds | 1-6 | 14.3 | -41.7 | -62.6 |
| fd_move | close | pass_yds | 49-42 | 53.8 | 5.0 | 1.5 |
| fd_move | close | pin $1k+ | 280-270 | 50.9 | 1.0 | -3.2 |
| fd_move | close | pin $400-1k | 135-138 | 49.5 | -0.5 | -5.4 |
| fd_move | close | pin limit <$400 | 15-14 | 51.7 | 2.2 | -1.3 |
| fd_move | close | receptions | 38-44 | 46.3 | -4.0 | -1.4 |
| fd_move | close | recv_yds | 258-244 | 51.4 | 1.4 | -3.3 |
| fd_move | close | rush_yds | 122-113 | 51.9 | 1.9 | -2.3 |
| fd_juice | close | pass_tds | 40-29 | 58.0 | 6.2 | 8.0 |
| fd_juice | close | pin $1k+ | 160-118 | 57.6 | 5.5 | 3.0 |
| fd_juice | close | pin $400-1k | 77-66 | 53.8 | 2.9 | -1.3 |
| fd_juice | close | pin limit <$400 | 4-3 | 57.1 | 4.4 | -0.1 |
| fd_juice | close | receptions | 206-163 | 55.8 | 4.1 | 0.5 |
| fd_juice | close | recv_yds | 2-3 | 40.0 | -11.7 | -29.5 |
| fd_juice | close | rush_yds | 7-5 | 58.3 | 8.3 | 0.6 |
| pin_lead | close | pass_tds | 1-1 | 50.0 | -13.9 | -27.2 |
| pin_lead | close | pass_yds | 7-6 | 53.8 | 4.1 | 1.5 |
| pin_lead | close | pin $1k+ | 39-22 | 63.9 | 13.9 | 19.3 |
| pin_lead | close | pin $400-1k | 11-18 | 37.9 | -12.0 | -28.5 |
| pin_lead | close | receptions | 1-0 | 100.0 | 56.5 | 58.1 |
| pin_lead | close | recv_yds | 27-19 | 58.7 | 8.9 | 10.6 |
| pin_lead | close | rush_yds | 14-14 | 50.0 | 0.2 | -5.8 |
| td_steam | close | anytime_td | 16-58 | 21.6 | 1.1 | -19.0 |
| td_steam | close | pin $1k+ | 5-12 | 29.4 | 8.9 | -37.8 |
| td_steam | close | pin $400-1k | 1-1 | 50.0 | 29.4 | -27.2 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 29.4 | -33.4 |
| pin_lead+pin_value | close | pass_tds | 1-1 | 50.0 | -13.9 | -27.2 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -63.9 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -63.9 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -36.1 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 5-3 | 62.5 | 12.5 | 17.8 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -13.3 | -37.2 |
| fd_move+pin_value | close | pass_yds | 6-5 | 54.5 | 4.2 | 2.8 |
| pin_lead+pin_value | close | pin $1k+ | 26-16 | 61.9 | 11.5 | 14.9 |
| fd_juice+pin_price | close | pin $1k+ | 4-2 | 66.7 | 15.7 | 20.7 |
| fd_move+pin_value | close | pin $1k+ | 36-25 | 59.0 | 9.0 | 11.2 |
| fd_move+pin_price | close | pin $1k+ | 9-7 | 56.2 | 7.9 | 6.0 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 3.6 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 3.6 | -21.0 |
| pin_lead+pin_value | close | pin $400-1k | 7-13 | 35.0 | -15.2 | -34.0 |
| fd_move+pin_price | close | pin $400-1k | 4-1 | 80.0 | 29.9 | 78.1 |
| fd_juice+pin_price | close | pin $400-1k | 3-2 | 60.0 | 6.1 | 8.1 |
| fd_move+pin_value | close | pin $400-1k | 15-14 | 51.7 | 2.1 | -2.5 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -63.9 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -63.9 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -11.8 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 2-1 | 66.7 | 17.2 | 25.7 |
| fd_juice+pin_price | close | receptions | 7-3 | 70.0 | 16.1 | 26.5 |
| fd_move+pin_price | close | receptions | 2-3 | 40.0 | -6.1 | 8.2 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 56.5 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 56.5 | 58.1 |
| pin_lead+pin_value | close | receptions | 1-0 | 100.0 | 56.5 | 58.1 |
| pin_lead+pin_value | close | recv_yds | 19-15 | 55.9 | 5.8 | 5.3 |
| fd_move+pin_value | close | recv_yds | 34-24 | 58.6 | 8.8 | 10.5 |
| fd_move+pin_price | close | recv_yds | 8-5 | 61.5 | 12.5 | 16.0 |
| fd_move+pin_value | close | rush_yds | 13-11 | 54.2 | 4.3 | 2.1 |
| pin_lead+pin_value | close | rush_yds | 7-10 | 41.2 | -8.5 | -22.4 |
| fd_move+pin_price | close | rush_yds | 3-0 | 100.0 | 49.8 | 88.5 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -49.3 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -49.3 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -3.3 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.5 | 24.7 |
| pin_value | early | pin $400-1k | 0-1 | 0.0 | -48.3 | -100.0 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.5 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 43.5 | 64.9 |
| pin_value | early | recv_yds | 9-7 | 56.2 | 6.5 | 6.0 |
| pin_value | early | rush_yds | 7-5 | 58.3 | 8.6 | 9.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 19.4 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.5 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -28.2 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -6.5 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 14.5 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 50.7 | 114.0 |
| fd_move | early | pass_yds | 5-2 | 71.4 | 22.9 | 34.1 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.4 | 25.1 |
| fd_move | early | receptions | 1-1 | 50.0 | 6.5 | 22.0 |
| fd_move | early | recv_yds | 25-12 | 67.6 | 18.0 | 26.8 |
| fd_move | early | rush_yds | 13-6 | 68.4 | 18.2 | 28.5 |
| fd_juice | early | pass_tds | 4-0 | 100.0 | 50.0 | 102.5 |
| fd_juice | early | receptions | 24-15 | 61.5 | 11.4 | 16.4 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 48.3 | 76.9 |
| td_steam | early | anytime_td | 0-1 | 0.0 | -20.6 | -100.0 |
