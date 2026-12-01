# NFL prop scorecard

Generated 2026-12-01 05:02 UTC. 1819 graded props (256 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 929 on or after it (forward).**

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

Base rate: the over hit **44.4%** of 1819 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 48.7% of 618
- **receptions**: over hit 43.9% of 497
- **rush_yds**: over hit 49.0% of 314
- **anytime_td**: over hit 21.4% of 187
- **pass_yds**: over hit 53.1% of 113
- **pass_tds**: over hit 37.8% of 90

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=929, over rate 43.8% of 929.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 1-1 | 50.0 | 48.8 | 1.2 | -0.12 | -6.2 | -1.0 | -0.1 | 0.0 | keep collecting (2/50) |
| pin_price | 1-2 | 33.3 | 41.4 | -8.0 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 28-16 | 63.6 | 49.2 | 14.4 | +9.2 | 20.9 | 0.61 | 0.59 | 6.8 | keep collecting (44/50) |
| fd_juice | 17-11 | 60.7 | 50.9 | 9.8 | +3.79 | 13.5 | 0.11 | 0.1 | 42.9 | keep collecting (28/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 122-105 | 53.7 | 50.3 | 3.5 | +1.34 | 0.6 |  |  |  | no edge shown yet |
| pin_price | 26-84 | 23.6 | 26.1 | -2.5 | -41.17 | -37.4 |  |  |  | DROP: below break-even |
| fd_move | 259-252 | 50.7 | 49.7 | 1.0 | -17.87 | -3.5 |  |  |  | no edge shown yet |
| fd_juice | 149-105 | 58.7 | 51.5 | 7.2 | +10.89 | 4.3 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 35-22 | 61.4 | 50.0 | 11.4 | +8.67 | 15.2 |  |  |  | no edge shown yet |
| td_steam | 8-34 | 19.0 | 16.0 | 3.1 | -10.17 | -24.2 |  |  |  | keep collecting (42/50) |
| fd_move+pin_value | 34-27 | 55.7 | 50.0 | 5.7 | +3.09 | 5.1 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 19-16 | 54.3 | 50.1 | 4.1 | +0.51 | 1.5 |  |  |  | keep collecting (35/50) |
| fd_juice+pin_price | 2-2 | 50.0 | 50.0 | -0.0 | -0.29 | -7.3 |  |  |  | keep collecting (4/50) |
| fd_move+pin_price | 4-3 | 57.1 | 47.8 | 9.4 | +0.54 | 7.7 |  |  |  | keep collecting (7/50) |
| fd_juice+pin_lead | 1-1 | 50.0 | 47.6 | 2.4 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |
| fd_juice+pin_value | 1-1 | 50.0 | 47.6 | 2.4 | -0.42 | -21.0 |  |  |  | keep collecting (2/50) |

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
| pin_value | 18-13 | 58.1 | 50.2 | 7.9 | +2.68 | 8.6 | -0.58 | -0.03 | 0.0 | keep collecting (31/50) |
| pin_price | 7-5 | 58.3 | 39.0 | 19.3 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 45-23 | 66.2 | 49.4 | 16.8 | +17.04 | 25.1 | 1.56 | 0.32 | 4.4 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 31-15 | 67.4 | 50.3 | 17.1 | +13.59 | 29.5 | 0.04 | 1.57 | 50.0 | keep collecting (46/50) |
| td_steam | 0-1 | 0.0 | 21.4 | -21.4 | -1.0 | -100.0 | 0.0 | 8.3 | 100.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 263-232 | 53.1 | 50.1 | 3.1 | -3.12 | -0.6 |  |  |  | no edge shown yet |
| pin_price | 77-141 | 35.3 | 35.2 | 0.1 | -33.13 | -15.2 |  |  |  | DROP: below break-even |
| fd_move | 499-483 | 50.8 | 49.9 | 0.9 | -31.85 | -3.2 |  |  |  | no edge shown yet |
| fd_juice | 277-207 | 57.2 | 51.6 | 5.6 | +15.97 | 3.3 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 57-44 | 56.4 | 50.0 | 6.4 | +5.71 | 5.7 |  |  |  | no edge shown yet |
| td_steam | 17-58 | 22.7 | 21.4 | 1.3 | -10.35 | -13.8 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 37-32 | 53.6 | 50.2 | 3.4 | +0.01 | 0.0 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-4 | 63.6 | 52.2 | 11.4 | +1.65 | 15.0 |  |  |  | keep collecting (11/50) |
| fd_move+pin_value | 58-44 | 56.9 | 49.9 | 7.0 | +7.33 | 7.2 |  |  |  | no edge shown yet |
| fd_move+pin_price | 14-10 | 58.3 | 48.5 | 9.8 | +4.03 | 16.8 |  |  |  | keep collecting (24/50) |
| fd_juice+pin_lead | 1-2 | 33.3 | 51.7 | -18.4 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |
| fd_juice+pin_value | 1-2 | 33.3 | 51.7 | -18.4 | -1.42 | -47.3 |  |  |  | keep collecting (3/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 4-3 | 57.1 | 5.4 | -18.1 |
| pin_value | close | pass_yds | 23-26 | 46.9 | -4.1 | -11.5 |
| pin_value | close | pin $1k+ | 187-158 | 54.2 | 4.1 | 1.2 |
| pin_value | close | pin $400-1k | 70-66 | 51.5 | 1.6 | -3.2 |
| pin_value | close | pin limit <$400 | 6-8 | 42.9 | -7.0 | -19.6 |
| pin_value | close | receptions | 9-5 | 64.3 | 15.2 | 3.0 |
| pin_value | close | recv_yds | 150-128 | 54.0 | 4.0 | 1.8 |
| pin_value | close | rush_yds | 77-70 | 52.4 | 2.5 | -1.2 |
| pin_price | close | anytime_td | 23-89 | 20.5 | -0.9 | -30.9 |
| pin_price | close | pass_tds | 4-9 | 30.8 | -22.1 | -29.0 |
| pin_price | close | pass_yds | 3-5 | 37.5 | -12.5 | -29.3 |
| pin_price | close | pin $1k+ | 53-95 | 35.8 | 0.8 | -10.6 |
| pin_price | close | pin $400-1k | 22-42 | 34.4 | -1.4 | -24.6 |
| pin_price | close | pin limit <$400 | 2-4 | 33.3 | -0.1 | -28.2 |
| pin_price | close | receptions | 21-21 | 50.0 | 0.9 | 3.4 |
| pin_price | close | recv_yds | 16-12 | 57.1 | 8.1 | 7.7 |
| pin_price | close | rush_yds | 10-5 | 66.7 | 16.7 | 26.5 |
| fd_move | close | pass_tds | 2-6 | 25.0 | -28.1 | -31.2 |
| fd_move | close | pass_yds | 53-46 | 53.5 | 4.5 | 0.9 |
| fd_move | close | pin $1k+ | 306-298 | 50.7 | 0.8 | -3.5 |
| fd_move | close | pin $400-1k | 137-144 | 48.8 | -1.3 | -6.8 |
| fd_move | close | pin limit <$400 | 15-14 | 51.7 | 2.0 | -1.3 |
| fd_move | close | receptions | 40-47 | 46.0 | -4.1 | -2.7 |
| fd_move | close | recv_yds | 277-256 | 52.0 | 2.0 | -2.3 |
| fd_move | close | rush_yds | 127-128 | 49.8 | -0.2 | -6.3 |
| fd_juice | close | pass_tds | 43-32 | 57.3 | 4.9 | 6.5 |
| fd_juice | close | pin $1k+ | 178-124 | 58.9 | 7.0 | 5.2 |
| fd_juice | close | pin $400-1k | 79-67 | 54.1 | 3.2 | -0.9 |
| fd_juice | close | pin limit <$400 | 4-3 | 57.1 | 4.5 | -0.1 |
| fd_juice | close | receptions | 224-167 | 57.3 | 5.7 | 3.0 |
| fd_juice | close | recv_yds | 2-3 | 40.0 | -11.3 | -29.5 |
| fd_juice | close | rush_yds | 8-5 | 61.5 | 11.5 | 6.1 |
| pin_lead | close | pass_tds | 1-1 | 50.0 | -12.2 | -27.2 |
| pin_lead | close | pass_yds | 7-6 | 53.8 | 4.1 | 1.5 |
| pin_lead | close | pin $1k+ | 45-26 | 63.4 | 13.4 | 18.4 |
| pin_lead | close | pin $400-1k | 12-18 | 40.0 | -10.0 | -24.6 |
| pin_lead | close | receptions | 1-0 | 100.0 | 56.1 | 58.1 |
| pin_lead | close | recv_yds | 32-21 | 60.4 | 10.5 | 13.8 |
| pin_lead | close | rush_yds | 16-16 | 50.0 | 0.4 | -5.8 |
| td_steam | close | anytime_td | 17-58 | 22.7 | 1.3 | -13.8 |
| td_steam | close | pin $1k+ | 6-12 | 33.3 | 11.9 | -15.2 |
| td_steam | close | pin $400-1k | 1-1 | 50.0 | 28.6 | -27.2 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 28.6 | -33.4 |
| pin_lead+pin_value | close | pass_tds | 1-1 | 50.0 | -12.2 | -27.2 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -62.2 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -62.2 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 0-1 | 0.0 | -37.8 | -100.0 |
| pin_lead+pin_value | close | pass_yds | 5-3 | 62.5 | 12.5 | 17.8 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -13.6 | -37.2 |
| fd_move+pin_value | close | pass_yds | 7-6 | 53.8 | 3.6 | 1.5 |
| pin_lead+pin_value | close | pin $1k+ | 30-19 | 61.2 | 11.0 | 13.9 |
| fd_juice+pin_price | close | pin $1k+ | 4-2 | 66.7 | 15.6 | 20.7 |
| fd_move+pin_value | close | pin $1k+ | 39-29 | 57.4 | 7.4 | 8.1 |
| fd_move+pin_price | close | pin $1k+ | 9-7 | 56.2 | 7.7 | 6.0 |
| fd_juice+pin_lead | close | pin $1k+ | 1-1 | 50.0 | 3.5 | -21.0 |
| fd_juice+pin_value | close | pin $1k+ | 1-1 | 50.0 | 3.5 | -21.0 |
| pin_lead+pin_value | close | pin $400-1k | 7-13 | 35.0 | -15.2 | -34.0 |
| fd_move+pin_price | close | pin $400-1k | 4-1 | 80.0 | 29.8 | 78.1 |
| fd_juice+pin_price | close | pin $400-1k | 3-2 | 60.0 | 6.3 | 8.1 |
| fd_move+pin_value | close | pin $400-1k | 17-14 | 54.8 | 5.2 | 3.4 |
| fd_juice+pin_lead | close | pin $400-1k | 0-1 | 0.0 | -62.2 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-1 | 0.0 | -62.2 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -12.1 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 2-1 | 66.7 | 17.1 | 25.7 |
| fd_juice+pin_price | close | receptions | 7-3 | 70.0 | 16.3 | 26.5 |
| fd_move+pin_price | close | receptions | 2-3 | 40.0 | -6.3 | 8.2 |
| fd_juice+pin_lead | close | receptions | 1-0 | 100.0 | 56.1 | 58.1 |
| fd_juice+pin_value | close | receptions | 1-0 | 100.0 | 56.1 | 58.1 |
| pin_lead+pin_value | close | receptions | 1-0 | 100.0 | 56.1 | 58.1 |
| pin_lead+pin_value | close | recv_yds | 21-17 | 55.3 | 5.2 | 4.2 |
| fd_move+pin_value | close | recv_yds | 37-25 | 59.7 | 9.9 | 12.5 |
| fd_move+pin_price | close | recv_yds | 8-5 | 61.5 | 12.2 | 16.0 |
| fd_move+pin_value | close | rush_yds | 14-13 | 51.9 | 2.0 | -2.3 |
| pin_lead+pin_value | close | rush_yds | 9-11 | 45.0 | -4.6 | -15.2 |
| fd_move+pin_price | close | rush_yds | 3-0 | 100.0 | 49.7 | 88.5 |
| fd_juice+pin_lead | close | rush_yds | 0-1 | 0.0 | -49.0 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-1 | 0.0 | -49.0 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -3.1 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.5 | 24.7 |
| pin_value | early | pin $400-1k | 0-1 | 0.0 | -48.7 | -100.0 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.4 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 43.9 | 64.9 |
| pin_value | early | recv_yds | 9-7 | 56.2 | 6.4 | 6.0 |
| pin_value | early | rush_yds | 7-5 | 58.3 | 8.7 | 9.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 18.6 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.2 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -28.9 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -6.1 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 14.6 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.0 | 114.0 |
| fd_move | early | pass_tds | 0-1 | 0.0 | -37.8 | -100.0 |
| fd_move | early | pass_yds | 5-2 | 71.4 | 22.8 | 34.1 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.3 | 25.1 |
| fd_move | early | receptions | 1-1 | 50.0 | 6.1 | 22.0 |
| fd_move | early | recv_yds | 26-12 | 68.4 | 18.8 | 28.4 |
| fd_move | early | rush_yds | 13-7 | 65.0 | 14.8 | 22.0 |
| fd_juice | early | pass_tds | 5-0 | 100.0 | 47.6 | 101.6 |
| fd_juice | early | receptions | 25-15 | 62.5 | 12.5 | 19.3 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 48.7 | 76.9 |
| td_steam | early | anytime_td | 0-1 | 0.0 | -21.4 | -100.0 |
