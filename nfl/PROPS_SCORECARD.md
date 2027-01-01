# NFL prop scorecard

Generated 2027-01-01 12:02 UTC. 3715 graded props (386 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2825 on or after it (forward).**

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

Base rate: the over hit **46.9%** of 3715 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 51.8% of 1246
- **receptions**: over hit 49.0% of 1045
- **rush_yds**: over hit 48.2% of 614
- **anytime_td**: over hit 21.5% of 391
- **pass_yds**: over hit 54.1% of 233
- **pass_tds**: over hit 43.0% of 186

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2825, over rate 47.6% of 2825.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 4-1 | 80.0 | 50.4 | 29.6 | +2.52 | 50.5 | 0.6 | -0.08 | 0.0 | keep collecting (5/50) |
| pin_price | 1-3 | 25.0 | 42.3 | -17.3 | -2.02 | -50.5 | 0.0 | 2.7 | 50.0 | keep collecting (4/50) |
| fd_move | 73-54 | 57.5 | 50.5 | 7.0 | +12.71 | 10.0 | 0.94 | 0.18 | 6.3 | no edge shown yet |
| fd_juice | 39-29 | 57.4 | 49.7 | 7.6 | +2.69 | 4.0 | 0.15 | -0.18 | 44.1 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 19.5 | -19.5 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |
| fd_move+pin_price | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 352-377 | 48.3 | 50.1 | -1.8 | -72.84 | -10.0 |  |  |  | DROP: below break-even |
| pin_price | 95-257 | 27.0 | 31.7 | -4.7 | -84.37 | -24.0 |  |  |  | DROP: below break-even |
| fd_move | 799-761 | 51.2 | 49.9 | 1.3 | -35.24 | -2.3 |  |  |  | no edge shown yet |
| fd_juice | 446-345 | 56.4 | 49.9 | 6.5 | +3.47 | 0.4 |  |  |  | no edge shown yet |
| pin_lead | 92-85 | 52.0 | 50.2 | 1.7 | -3.98 | -2.2 |  |  |  | no edge shown yet |
| td_steam | 31-85 | 26.7 | 19.5 | 7.2 | -13.88 | -12.0 |  |  |  | no edge shown yet |
| fd_move+pin_value | 95-101 | 48.5 | 50.2 | -1.7 | -16.87 | -8.6 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 47-51 | 48.0 | 50.0 | -2.1 | -11.06 | -11.3 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 7-10 | 41.2 | 48.9 | -7.7 | -3.74 | -22.0 |  |  |  | keep collecting (17/50) |
| fd_move+pin_price | 17-11 | 60.7 | 50.3 | 10.4 | +4.43 | 15.8 |  |  |  | keep collecting (28/50) |
| fd_juice+pin_lead | 3-3 | 50.0 | 49.7 | 0.3 | -0.68 | -11.4 |  |  |  | keep collecting (6/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 49.4 | -9.4 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 1-4 | 20.0 | 19.5 | 0.5 | -2.05 | -41.0 |  |  |  | keep collecting (5/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 53.0 | 47.0 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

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
| pin_value | 21-13 | 61.8 | 50.1 | 11.7 | +5.32 | 15.7 | -0.38 | -0.04 | 0.0 | keep collecting (34/50) |
| pin_price | 7-6 | 53.8 | 39.2 | 14.7 | +4.07 | 31.3 | 0.0 | 1.17 | 46.2 | keep collecting (13/50) |
| fd_move | 90-61 | 59.6 | 50.2 | 9.4 | +20.55 | 13.6 | 1.31 | 0.12 | 5.3 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 53-33 | 61.6 | 49.9 | 11.8 | +12.48 | 14.5 | 0.1 | 0.67 | 47.7 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 21.5 | -21.5 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |
| fd_move+pin_price | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 493-504 | 49.4 | 50.1 | -0.6 | -77.3 | -7.8 |  |  |  | DROP: below break-even |
| pin_price | 146-314 | 31.7 | 34.9 | -3.1 | -76.33 | -16.6 |  |  |  | no edge shown yet |
| fd_move | 1039-992 | 51.2 | 50.0 | 1.2 | -49.22 | -2.4 |  |  |  | no edge shown yet |
| fd_juice | 574-447 | 56.2 | 50.3 | 5.9 | +8.54 | 0.8 |  |  |  | no edge shown yet |
| pin_lead | 114-107 | 51.6 | 50.1 | 1.5 | -6.94 | -3.1 |  |  |  | no edge shown yet |
| td_steam | 40-109 | 26.8 | 21.5 | 5.4 | -14.06 | -9.4 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 65-67 | 49.2 | 50.0 | -0.8 | -11.56 | -8.8 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 12-12 | 50.0 | 49.8 | 0.2 | -1.8 | -7.5 |  |  |  | keep collecting (24/50) |
| fd_move+pin_value | 119-118 | 50.2 | 50.2 | 0.0 | -12.63 | -5.3 |  |  |  | no edge shown yet |
| fd_move+pin_price | 27-18 | 60.0 | 50.0 | 10.0 | +7.92 | 17.6 |  |  |  | keep collecting (45/50) |
| fd_juice+pin_lead | 3-4 | 42.9 | 50.2 | -7.3 | -1.68 | -24.0 |  |  |  | keep collecting (7/50) |
| fd_juice+pin_value | 2-4 | 33.3 | 50.4 | -17.1 | -2.86 | -47.7 |  |  |  | keep collecting (6/50) |
| pin_price+td_steam | 1-4 | 20.0 | 21.5 | -1.5 | -2.05 | -41.0 |  |  |  | keep collecting (5/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 51.8 | 48.2 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 6-6 | 50.0 | 0.0 | -29.2 |
| pin_value | close | pass_yds | 57-67 | 46.0 | -4.8 | -13.4 |
| pin_value | close | pin $1k+ | 315-303 | 51.0 | 0.8 | -5.1 |
| pin_value | close | pin $400-1k | 167-192 | 46.5 | -3.5 | -12.9 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 5.1 | 3.4 |
| pin_value | close | receptions | 27-16 | 62.8 | 13.0 | 0.4 |
| pin_value | close | recv_yds | 271-279 | 49.3 | -0.7 | -7.0 |
| pin_value | close | rush_yds | 132-136 | 49.3 | -0.7 | -7.1 |
| pin_price | close | anytime_td | 45-202 | 18.2 | -3.3 | -26.3 |
| pin_price | close | pass_tds | 10-21 | 32.3 | -18.9 | -27.5 |
| pin_price | close | pass_yds | 5-6 | 45.5 | -5.7 | -14.3 |
| pin_price | close | pin $1k+ | 87-159 | 35.4 | -0.5 | -7.6 |
| pin_price | close | pin $400-1k | 56-142 | 28.3 | -5.9 | -27.5 |
| pin_price | close | pin limit <$400 | 3-13 | 18.8 | -9.7 | -19.9 |
| pin_price | close | receptions | 41-50 | 45.1 | -5.0 | -8.1 |
| pin_price | close | recv_yds | 26-22 | 54.2 | 3.2 | 2.1 |
| pin_price | close | rush_yds | 19-13 | 59.4 | 9.7 | 15.5 |
| fd_move | close | pass_tds | 9-9 | 50.0 | -0.8 | 35.9 |
| fd_move | close | pass_yds | 114-95 | 54.5 | 5.3 | 2.8 |
| fd_move | close | pin $1k+ | 568-535 | 51.5 | 1.6 | -1.7 |
| fd_move | close | pin $400-1k | 381-360 | 51.4 | 1.4 | -1.7 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.4 | -20.4 |
| fd_move | close | receptions | 86-101 | 46.0 | -4.1 | -4.2 |
| fd_move | close | recv_yds | 561-538 | 51.0 | 1.0 | -3.9 |
| fd_move | close | rush_yds | 269-249 | 51.9 | 1.9 | -2.2 |
| fd_juice | close | pass_tds | 90-65 | 58.1 | 7.4 | 6.1 |
| fd_juice | close | pin $1k+ | 301-227 | 57.0 | 6.6 | 1.4 |
| fd_juice | close | pin $400-1k | 221-178 | 55.4 | 5.2 | -0.1 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 461-360 | 56.2 | 5.9 | 0.3 |
| fd_juice | close | recv_yds | 6-11 | 35.3 | -13.7 | -32.8 |
| fd_juice | close | rush_yds | 17-11 | 60.7 | 10.5 | 6.8 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.5 | 44.4 |
| pin_lead | close | pass_yds | 12-14 | 46.2 | -3.5 | -13.0 |
| pin_lead | close | pin $1k+ | 79-60 | 56.8 | 6.7 | 6.2 |
| pin_lead | close | pin $400-1k | 35-47 | 42.7 | -7.3 | -18.9 |
| pin_lead | close | receptions | 5-2 | 71.4 | 22.1 | 21.7 |
| pin_lead | close | recv_yds | 64-57 | 52.9 | 2.5 | -0.2 |
| pin_lead | close | rush_yds | 30-33 | 47.6 | -1.8 | -10.4 |
| td_steam | close | anytime_td | 40-109 | 26.8 | 5.4 | -9.4 |
| td_steam | close | pin $1k+ | 11-20 | 35.5 | 14.0 | -23.2 |
| td_steam | close | pin $400-1k | 9-8 | 52.9 | 31.5 | 21.0 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 28.5 | -33.4 |
| pin_price+td_steam | close | anytime_td | 1-4 | 20.0 | -1.5 | -41.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 9.7 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -57.0 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -57.0 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 7.0 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 7.7 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -12.6 | -37.2 |
| fd_move+pin_value | close | pass_yds | 20-19 | 51.3 | 1.2 | -3.3 |
| pin_lead+pin_value | close | pin $1k+ | 51-36 | 58.6 | 8.5 | 8.6 |
| fd_juice+pin_price | close | pin $1k+ | 8-6 | 57.1 | 7.7 | 3.9 |
| fd_move+pin_value | close | pin $1k+ | 77-71 | 52.0 | 1.8 | -1.9 |
| fd_move+pin_price | close | pin $1k+ | 19-11 | 63.3 | 13.6 | 20.7 |
| fd_juice+pin_lead | close | pin $1k+ | 3-2 | 60.0 | 10.8 | 6.3 |
| fd_juice+pin_value | close | pin $1k+ | 2-2 | 50.0 | 0.7 | -21.6 |
| pin_price+td_steam | close | pin $1k+ | 0-3 | 0.0 | -21.5 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 2-0 | 100.0 | 48.2 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 14-31 | 31.1 | -18.7 | -42.4 |
| fd_move+pin_price | close | pin $400-1k | 7-5 | 58.3 | 7.8 | 21.3 |
| fd_juice+pin_price | close | pin $400-1k | 4-6 | 40.0 | -10.4 | -23.5 |
| fd_move+pin_value | close | pin $400-1k | 39-45 | 46.4 | -3.8 | -12.5 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -52.6 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -52.6 | -100.0 |
| pin_price+td_steam | close | pin $400-1k | 1-1 | 50.0 | 28.5 | 47.5 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -16.6 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.4 | 13.1 |
| fd_juice+pin_price | close | receptions | 11-11 | 50.0 | -0.5 | -9.0 |
| fd_move+pin_price | close | receptions | 5-4 | 55.6 | 5.9 | 27.2 |
| fd_juice+pin_lead | close | receptions | 3-1 | 75.0 | 25.5 | 32.9 |
| fd_juice+pin_value | close | receptions | 2-1 | 66.7 | 17.0 | 4.6 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 51.0 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 37-39 | 48.7 | -1.5 | -8.2 |
| fd_move+pin_value | close | recv_yds | 67-72 | 48.2 | -2.0 | -9.1 |
| fd_move+pin_price | close | recv_yds | 13-9 | 59.1 | 8.1 | 11.4 |
| pin_lead+pin_price | close | recv_yds | 2-0 | 100.0 | 48.2 | 88.5 |
| fd_move+pin_value | close | rush_yds | 32-27 | 54.2 | 4.0 | 2.3 |
| pin_lead+pin_value | close | rush_yds | 14-21 | 40.0 | -9.4 | -24.6 |
| fd_move+pin_price | close | rush_yds | 8-3 | 72.7 | 23.5 | 37.1 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -48.2 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -48.2 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -4.1 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.6 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.1 | 25.7 |
| pin_value | early | pin limit <$400 | 3-4 | 42.9 | -7.2 | -19.6 |
| pin_value | early | receptions | 1-0 | 100.0 | 49.0 | 64.9 |
| pin_value | early | recv_yds | 11-7 | 61.1 | 11.1 | 15.1 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 12.0 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 18.5 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 48.0 | 115.6 |
| pin_price | early | pin $400-1k | 0-4 | 0.0 | -35.9 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -1.0 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 16.3 | 27.2 |
| pin_price | early | rush_yds | 1-1 | 50.0 | 0.0 | 7.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 23.7 | 72.0 |
| fd_move | early | pass_yds | 13-7 | 65.0 | 14.6 | 22.0 |
| fd_move | early | pin $400-1k | 0-3 | 0.0 | -50.6 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.1 | 25.1 |
| fd_move | early | receptions | 3-2 | 60.0 | 10.6 | 35.2 |
| fd_move | early | recv_yds | 42-24 | 63.6 | 13.2 | 19.5 |
| fd_move | early | rush_yds | 30-27 | 52.6 | 2.3 | -1.1 |
| fd_juice | early | pass_tds | 10-6 | 62.5 | 13.4 | 15.8 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -49.0 | -100.0 |
| fd_juice | early | receptions | 39-26 | 60.0 | 10.0 | 12.2 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 51.8 | 76.9 |
| fd_juice | early | rush_yds | 3-1 | 75.0 | 25.0 | 31.6 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -21.5 | -100.0 |
| fd_move+pin_price | early | pin $400-1k | 0-1 | 0.0 | -51.8 | -100.0 |
| fd_move+pin_price | early | rush_yds | 0-1 | 0.0 | -51.8 | -100.0 |
