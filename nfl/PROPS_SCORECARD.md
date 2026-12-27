# NFL prop scorecard

Generated 2026-12-27 19:33 UTC. 3404 graded props (741 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2514 on or after it (forward).**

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

Base rate: the over hit **47.2%** of 3404 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 52.3% of 1141
- **receptions**: over hit 48.1% of 952
- **rush_yds**: over hit 49.2% of 561
- **anytime_td**: over hit 22.3% of 367
- **pass_yds**: over hit 55.4% of 213
- **pass_tds**: over hit 44.1% of 170

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2514, over rate 48.0% of 2514.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.1 | 23.9 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-3 | 25.0 | 42.6 | -17.6 | -2.02 | -50.5 | 0.0 | 2.7 | 50.0 | keep collecting (4/50) |
| fd_move | 68-44 | 60.7 | 50.7 | 10.1 | +17.99 | 16.1 | 1.0 | 0.17 | 6.2 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 34-26 | 56.7 | 49.9 | 6.8 | +1.52 | 2.5 | 0.05 | 0.16 | 43.3 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 20.4 | -20.4 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.6 | -50.6 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 301-326 | 48.0 | 50.1 | -2.1 | -66.32 | -10.6 |  |  |  | DROP: below break-even |
| pin_price | 90-234 | 27.8 | 31.7 | -3.9 | -67.96 | -21.0 |  |  |  | DROP: below break-even |
| fd_move | 710-667 | 51.6 | 49.8 | 1.8 | -23.0 | -1.7 |  |  |  | no edge shown yet |
| fd_juice | 395-308 | 56.2 | 50.0 | 6.2 | +0.69 | 0.1 |  |  |  | no edge shown yet |
| pin_lead | 86-80 | 51.8 | 50.3 | 1.5 | -4.35 | -2.6 |  |  |  | no edge shown yet |
| td_steam | 30-71 | 29.7 | 20.4 | 9.3 | -0.52 | -0.5 |  |  |  | no edge shown yet |
| fd_move+pin_value | 83-88 | 48.5 | 50.0 | -1.5 | -14.49 | -8.5 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 46-50 | 47.9 | 50.0 | -2.1 | -11.01 | -11.5 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 6-10 | 37.5 | 49.4 | -11.9 | -4.98 | -31.1 |  |  |  | keep collecting (16/50) |
| fd_move+pin_price | 14-9 | 60.9 | 50.5 | 10.4 | +3.68 | 16.0 |  |  |  | keep collecting (23/50) |
| fd_juice+pin_lead | 3-3 | 50.0 | 49.9 | 0.1 | -0.68 | -11.4 |  |  |  | keep collecting (6/50) |
| fd_juice+pin_value | 2-2 | 50.0 | 49.8 | 0.2 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| pin_price+td_steam | 1-3 | 25.0 | 20.4 | 4.6 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 53.8 | 46.2 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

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
| pin_value | 20-13 | 60.6 | 50.4 | 10.2 | +4.45 | 13.5 | -0.42 | -0.03 | 0.0 | keep collecting (33/50) |
| pin_price | 7-6 | 53.8 | 39.7 | 14.2 | +4.07 | 31.3 | 0.0 | 1.17 | 46.2 | keep collecting (13/50) |
| fd_move | 85-51 | 62.5 | 50.2 | 12.3 | +25.83 | 19.0 | 1.4 | 0.11 | 5.1 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 48-30 | 61.5 | 49.8 | 11.7 | +11.32 | 14.5 | 0.03 | 1.01 | 47.4 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 22.3 | -22.3 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.8 | -50.8 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 442-453 | 49.4 | 50.1 | -0.7 | -70.78 | -7.9 |  |  |  | DROP: below break-even |
| pin_price | 141-291 | 32.6 | 35.1 | -2.4 | -59.92 | -13.9 |  |  |  | no edge shown yet |
| fd_move | 950-898 | 51.4 | 49.9 | 1.5 | -36.98 | -2.0 |  |  |  | no edge shown yet |
| fd_juice | 523-410 | 56.1 | 50.5 | 5.6 | +5.76 | 0.6 |  |  |  | no edge shown yet |
| pin_lead | 108-102 | 51.4 | 50.1 | 1.3 | -7.31 | -3.5 |  |  |  | no edge shown yet |
| td_steam | 39-95 | 29.1 | 22.3 | 6.8 | -0.71 | -0.5 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 64-66 | 49.2 | 50.0 | -0.8 | -11.51 | -8.9 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 11-12 | 47.8 | 50.4 | -2.6 | -3.04 | -13.2 |  |  |  | keep collecting (23/50) |
| fd_move+pin_value | 107-105 | 50.5 | 50.2 | 0.3 | -10.25 | -4.8 |  |  |  | no edge shown yet |
| fd_move+pin_price | 24-16 | 60.0 | 49.9 | 10.1 | +7.17 | 17.9 |  |  |  | keep collecting (40/50) |
| fd_juice+pin_lead | 3-4 | 42.9 | 50.1 | -7.2 | -1.68 | -24.0 |  |  |  | keep collecting (7/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 50.1 | -10.1 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 1-3 | 25.0 | 22.3 | 2.7 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 52.3 | 47.7 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 6-5 | 54.5 | 4.0 | -22.7 |
| pin_value | close | pass_yds | 52-59 | 46.8 | -4.4 | -11.7 |
| pin_value | close | pin $1k+ | 296-284 | 51.0 | 0.8 | -5.0 |
| pin_value | close | pin $400-1k | 135-160 | 45.8 | -4.1 | -14.4 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.9 | 3.4 |
| pin_value | close | receptions | 24-12 | 66.7 | 17.3 | 5.9 |
| pin_value | close | recv_yds | 244-254 | 49.0 | -1.0 | -7.5 |
| pin_value | close | rush_yds | 116-123 | 48.5 | -1.5 | -8.4 |
| pin_price | close | anytime_td | 44-193 | 18.6 | -3.8 | -24.7 |
| pin_price | close | pass_tds | 10-19 | 34.5 | -16.5 | -22.5 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.1 | -5.8 |
| pin_price | close | pin $1k+ | 85-154 | 35.6 | -0.4 | -6.5 |
| pin_price | close | pin $400-1k | 53-124 | 29.9 | -4.4 | -23.3 |
| pin_price | close | pin limit <$400 | 3-13 | 18.8 | -10.3 | -19.9 |
| pin_price | close | receptions | 39-45 | 46.4 | -3.7 | -5.4 |
| pin_price | close | recv_yds | 24-20 | 54.5 | 3.4 | 2.8 |
| pin_price | close | rush_yds | 19-9 | 67.9 | 18.0 | 32.0 |
| fd_move | close | pass_tds | 8-8 | 50.0 | -0.7 | 34.2 |
| fd_move | close | pass_yds | 104-86 | 54.7 | 5.9 | 3.2 |
| fd_move | close | pin $1k+ | 537-506 | 51.5 | 1.6 | -1.8 |
| fd_move | close | pin $400-1k | 330-308 | 51.7 | 1.7 | -1.3 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.4 | -20.4 |
| fd_move | close | receptions | 77-93 | 45.3 | -4.9 | -5.6 |
| fd_move | close | recv_yds | 515-487 | 51.4 | 1.4 | -3.2 |
| fd_move | close | rush_yds | 246-224 | 52.3 | 2.3 | -1.4 |
| fd_juice | close | pass_tds | 79-62 | 56.0 | 5.3 | 2.9 |
| fd_juice | close | pin $1k+ | 286-218 | 56.7 | 6.2 | 1.1 |
| fd_juice | close | pin $400-1k | 193-154 | 55.6 | 5.3 | -0.2 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 422-326 | 56.4 | 6.0 | 0.8 |
| fd_juice | close | recv_yds | 5-11 | 31.2 | -17.3 | -40.4 |
| fd_juice | close | rush_yds | 17-11 | 60.7 | 10.6 | 6.8 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 22.1 | 44.4 |
| pin_lead | close | pass_yds | 12-13 | 48.0 | -1.4 | -9.5 |
| pin_lead | close | pin $1k+ | 78-58 | 57.4 | 7.2 | 7.1 |
| pin_lead | close | pin $400-1k | 30-44 | 40.5 | -9.3 | -23.0 |
| pin_lead | close | receptions | 5-2 | 71.4 | 22.8 | 21.7 |
| pin_lead | close | recv_yds | 60-54 | 52.6 | 2.2 | -0.8 |
| pin_lead | close | rush_yds | 28-32 | 46.7 | -3.1 | -12.2 |
| td_steam | close | anytime_td | 39-95 | 29.1 | 6.8 | -0.5 |
| td_steam | close | pin $1k+ | 11-19 | 36.7 | 14.3 | -20.7 |
| td_steam | close | pin $400-1k | 8-5 | 61.5 | 39.2 | 45.6 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.7 | -33.4 |
| pin_price+td_steam | close | anytime_td | 1-3 | 25.0 | 2.7 | -26.2 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 10.8 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -55.9 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -55.9 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 5.9 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 7.9 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -11.3 | -37.2 |
| fd_move+pin_value | close | pass_yds | 18-16 | 52.9 | 2.6 | -0.2 |
| pin_lead+pin_value | close | pin $1k+ | 51-36 | 58.6 | 8.5 | 8.6 |
| fd_juice+pin_price | close | pin $1k+ | 8-6 | 57.1 | 7.2 | 3.9 |
| fd_move+pin_value | close | pin $1k+ | 71-67 | 51.4 | 1.2 | -3.0 |
| fd_move+pin_price | close | pin $1k+ | 17-10 | 63.0 | 13.1 | 19.8 |
| fd_juice+pin_lead | close | pin $1k+ | 3-2 | 60.0 | 10.9 | 6.3 |
| fd_juice+pin_value | close | pin $1k+ | 2-1 | 66.7 | 18.2 | 4.6 |
| pin_price+td_steam | close | pin $1k+ | 0-3 | 0.0 | -22.3 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 2-0 | 100.0 | 47.7 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 13-30 | 30.2 | -19.4 | -44.2 |
| fd_move+pin_price | close | pin $400-1k | 6-4 | 60.0 | 9.6 | 26.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-6 | 33.3 | -17.7 | -39.9 |
| fd_move+pin_value | close | pin $400-1k | 33-36 | 47.8 | -2.2 | -9.8 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -52.5 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -52.5 | -100.0 |
| pin_price+td_steam | close | pin $400-1k | 1-0 | 100.0 | 77.7 | 195.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -16.2 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 10-11 | 47.6 | -3.4 | -15.3 |
| fd_move+pin_price | close | receptions | 4-4 | 50.0 | 0.5 | 18.3 |
| fd_juice+pin_lead | close | receptions | 3-1 | 75.0 | 25.9 | 32.9 |
| fd_juice+pin_value | close | receptions | 2-0 | 100.0 | 51.9 | 56.9 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 51.9 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 36-38 | 48.6 | -1.5 | -8.3 |
| fd_move+pin_value | close | recv_yds | 60-63 | 48.8 | -1.4 | -8.0 |
| fd_move+pin_price | close | recv_yds | 11-8 | 57.9 | 6.8 | 9.1 |
| pin_lead+pin_price | close | recv_yds | 2-0 | 100.0 | 47.7 | 88.5 |
| fd_move+pin_value | close | rush_yds | 29-26 | 52.7 | 2.7 | -0.5 |
| pin_lead+pin_value | close | rush_yds | 14-21 | 40.0 | -9.7 | -24.6 |
| fd_move+pin_price | close | rush_yds | 8-2 | 80.0 | 30.3 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -49.2 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -49.2 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -5.4 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.3 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.4 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.2 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 48.1 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.7 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.7 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.4 | 115.6 |
| pin_price | early | pin $400-1k | 0-4 | 0.0 | -35.9 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -1.9 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 16.0 | 27.2 |
| pin_price | early | rush_yds | 1-1 | 50.0 | 0.0 | 7.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 22.5 | 72.0 |
| fd_move | early | pass_yds | 12-5 | 70.6 | 20.3 | 32.5 |
| fd_move | early | pin $400-1k | 0-3 | 0.0 | -50.8 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.4 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 0.9 | 14.0 |
| fd_move | early | recv_yds | 40-21 | 65.6 | 14.9 | 23.1 |
| fd_move | early | rush_yds | 29-22 | 56.9 | 6.7 | 6.9 |
| fd_juice | early | pass_tds | 8-6 | 57.1 | 8.0 | 5.8 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -48.1 | -100.0 |
| fd_juice | early | receptions | 37-23 | 61.7 | 11.7 | 15.3 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 52.3 | 76.9 |
| fd_juice | early | rush_yds | 2-1 | 66.7 | 16.4 | 19.4 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.3 | -100.0 |
| fd_move+pin_price | early | pin $400-1k | 0-1 | 0.0 | -50.8 | -100.0 |
| fd_move+pin_price | early | rush_yds | 0-1 | 0.0 | -50.8 | -100.0 |
