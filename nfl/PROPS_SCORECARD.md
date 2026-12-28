# NFL prop scorecard

Generated 2026-12-28 00:58 UTC. 3562 graded props (556 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2672 on or after it (forward).**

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

Base rate: the over hit **47.1%** of 3562 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 51.9% of 1196
- **receptions**: over hit 48.6% of 999
- **rush_yds**: over hit 49.4% of 589
- **anytime_td**: over hit 22.1% of 375
- **pass_yds**: over hit 54.2% of 225
- **pass_tds**: over hit 42.7% of 178

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2672, over rate 47.9% of 2672.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 50.9 | 24.1 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-3 | 25.0 | 42.2 | -17.2 | -2.02 | -50.5 | 0.0 | 2.7 | 50.0 | keep collecting (4/50) |
| fd_move | 70-50 | 58.3 | 50.4 | 8.0 | +13.75 | 11.5 | 0.93 | 0.15 | 5.8 | no edge shown yet |
| fd_juice | 36-28 | 56.2 | 49.8 | 6.4 | +0.72 | 1.1 | 0.05 | 0.3 | 45.3 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 20.2 | -20.2 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.4 | -50.4 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 320-354 | 47.5 | 50.0 | -2.5 | -77.68 | -11.5 |  |  |  | DROP: below break-even |
| pin_price | 92-245 | 27.3 | 32.1 | -4.8 | -75.47 | -22.4 |  |  |  | DROP: below break-even |
| fd_move | 757-710 | 51.6 | 49.8 | 1.8 | -22.54 | -1.5 |  |  |  | no edge shown yet |
| fd_juice | 420-331 | 55.9 | 50.0 | 5.9 | -2.75 | -0.4 |  |  |  | no edge shown yet |
| pin_lead | 89-81 | 52.4 | 50.3 | 2.1 | -2.7 | -1.6 |  |  |  | no edge shown yet |
| td_steam | 30-77 | 28.0 | 20.2 | 7.8 | -6.52 | -6.1 |  |  |  | no edge shown yet |
| fd_move+pin_value | 85-95 | 47.2 | 49.9 | -2.7 | -19.72 | -11.0 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 46-50 | 47.9 | 50.1 | -2.2 | -11.01 | -11.5 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 6-10 | 37.5 | 48.9 | -11.4 | -4.98 | -31.1 |  |  |  | keep collecting (16/50) |
| fd_move+pin_price | 15-9 | 62.5 | 50.6 | 11.9 | +4.56 | 19.0 |  |  |  | keep collecting (24/50) |
| fd_juice+pin_lead | 3-3 | 50.0 | 50.2 | -0.2 | -0.68 | -11.4 |  |  |  | keep collecting (6/50) |
| fd_juice+pin_value | 2-2 | 50.0 | 50.3 | -0.3 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| pin_price+td_steam | 1-3 | 25.0 | 20.2 | 4.8 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 53.1 | 46.9 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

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
| pin_value | 20-13 | 60.6 | 50.3 | 10.3 | +4.45 | 13.5 | -0.42 | -0.03 | 0.0 | keep collecting (33/50) |
| pin_price | 7-6 | 53.8 | 39.5 | 14.4 | +4.07 | 31.3 | 0.0 | 1.17 | 46.2 | keep collecting (13/50) |
| fd_move | 87-57 | 60.4 | 50.1 | 10.3 | +21.59 | 15.0 | 1.32 | 0.09 | 4.9 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 50-32 | 61.0 | 49.9 | 11.0 | +10.52 | 12.8 | 0.02 | 1.09 | 48.8 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 22.1 | -22.1 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.6 | -50.6 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 461-481 | 48.9 | 50.1 | -1.1 | -82.13 | -8.7 |  |  |  | DROP: below break-even |
| pin_price | 143-302 | 32.1 | 35.3 | -3.1 | -67.44 | -15.2 |  |  |  | no edge shown yet |
| fd_move | 997-941 | 51.4 | 49.9 | 1.5 | -36.52 | -1.9 |  |  |  | no edge shown yet |
| fd_juice | 548-433 | 55.9 | 50.4 | 5.5 | +2.33 | 0.2 |  |  |  | no edge shown yet |
| pin_lead | 111-103 | 51.9 | 50.1 | 1.7 | -5.66 | -2.6 |  |  |  | no edge shown yet |
| td_steam | 39-101 | 27.9 | 22.1 | 5.7 | -6.71 | -4.8 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 64-66 | 49.2 | 50.1 | -0.8 | -11.51 | -8.9 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 11-12 | 47.8 | 50.0 | -2.2 | -3.04 | -13.2 |  |  |  | keep collecting (23/50) |
| fd_move+pin_value | 109-112 | 49.3 | 50.1 | -0.8 | -15.48 | -7.0 |  |  |  | no edge shown yet |
| fd_move+pin_price | 25-16 | 61.0 | 50.0 | 10.9 | +8.05 | 19.6 |  |  |  | keep collecting (41/50) |
| fd_juice+pin_lead | 3-4 | 42.9 | 50.5 | -7.6 | -1.68 | -24.0 |  |  |  | keep collecting (7/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 50.7 | -10.7 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 1-3 | 25.0 | 22.1 | 2.9 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 51.9 | 48.1 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 6-6 | 50.0 | 0.0 | -29.2 |
| pin_value | close | pass_yds | 55-63 | 46.6 | -4.2 | -12.1 |
| pin_value | close | pin $1k+ | 297-290 | 50.6 | 0.4 | -5.8 |
| pin_value | close | pin $400-1k | 153-182 | 45.7 | -4.2 | -14.5 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.9 | 3.4 |
| pin_value | close | receptions | 25-13 | 65.8 | 16.1 | 4.9 |
| pin_value | close | recv_yds | 253-267 | 48.7 | -1.3 | -8.2 |
| pin_value | close | rush_yds | 122-132 | 48.0 | -2.0 | -9.4 |
| pin_price | close | anytime_td | 45-194 | 18.8 | -3.3 | -23.8 |
| pin_price | close | pass_tds | 10-21 | 32.3 | -18.9 | -27.5 |
| pin_price | close | pass_yds | 5-6 | 45.5 | -5.7 | -14.3 |
| pin_price | close | pin $1k+ | 85-157 | 35.1 | -0.9 | -7.6 |
| pin_price | close | pin $400-1k | 55-132 | 29.4 | -5.4 | -24.5 |
| pin_price | close | pin limit <$400 | 3-13 | 18.8 | -10.2 | -19.9 |
| pin_price | close | receptions | 39-49 | 44.3 | -5.8 | -9.7 |
| pin_price | close | recv_yds | 25-21 | 54.3 | 3.3 | 2.4 |
| pin_price | close | rush_yds | 19-11 | 63.3 | 13.4 | 23.2 |
| fd_move | close | pass_tds | 9-8 | 52.9 | 1.7 | 43.9 |
| fd_move | close | pass_yds | 110-91 | 54.7 | 5.7 | 3.2 |
| fd_move | close | pin $1k+ | 542-512 | 51.4 | 1.5 | -1.9 |
| fd_move | close | pin $400-1k | 367-338 | 52.1 | 2.1 | -0.5 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.4 | -20.4 |
| fd_move | close | receptions | 80-94 | 46.0 | -4.1 | -4.1 |
| fd_move | close | recv_yds | 537-515 | 51.0 | 1.0 | -3.9 |
| fd_move | close | rush_yds | 261-233 | 52.8 | 2.8 | -0.5 |
| fd_juice | close | pass_tds | 84-64 | 56.8 | 5.9 | 4.1 |
| fd_juice | close | pin $1k+ | 289-220 | 56.8 | 6.3 | 1.0 |
| fd_juice | close | pin $400-1k | 209-173 | 54.7 | 4.5 | -1.5 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | -0.0 | -11.6 |
| fd_juice | close | receptions | 441-347 | 56.0 | 5.6 | -0.0 |
| fd_juice | close | recv_yds | 6-11 | 35.3 | -13.7 | -32.8 |
| fd_juice | close | rush_yds | 17-11 | 60.7 | 10.6 | 6.8 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.3 | 44.4 |
| pin_lead | close | pass_yds | 12-14 | 46.2 | -3.5 | -13.0 |
| pin_lead | close | pin $1k+ | 78-58 | 57.4 | 7.2 | 7.1 |
| pin_lead | close | pin $400-1k | 33-45 | 42.3 | -7.7 | -19.7 |
| pin_lead | close | receptions | 5-2 | 71.4 | 22.4 | 21.7 |
| pin_lead | close | recv_yds | 61-54 | 53.0 | 2.7 | -0.0 |
| pin_lead | close | rush_yds | 30-32 | 48.4 | -1.4 | -9.0 |
| td_steam | close | anytime_td | 39-101 | 27.9 | 5.7 | -4.8 |
| td_steam | close | pin $1k+ | 11-19 | 36.7 | 14.5 | -20.7 |
| td_steam | close | pin $400-1k | 8-5 | 61.5 | 39.4 | 45.6 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 27.9 | -33.4 |
| pin_price+td_steam | close | anytime_td | 1-3 | 25.0 | 2.9 | -26.2 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 9.4 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -57.3 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -57.3 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 7.3 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 7.7 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -12.4 | -37.2 |
| fd_move+pin_value | close | pass_yds | 19-17 | 52.8 | 2.8 | -0.5 |
| pin_lead+pin_value | close | pin $1k+ | 51-36 | 58.6 | 8.5 | 8.6 |
| fd_juice+pin_price | close | pin $1k+ | 8-6 | 57.1 | 7.6 | 3.9 |
| fd_move+pin_value | close | pin $1k+ | 71-69 | 50.7 | 0.5 | -4.4 |
| fd_move+pin_price | close | pin $1k+ | 17-10 | 63.0 | 13.1 | 19.8 |
| fd_juice+pin_lead | close | pin $1k+ | 3-2 | 60.0 | 10.7 | 6.3 |
| fd_juice+pin_value | close | pin $1k+ | 2-1 | 66.7 | 17.8 | 4.6 |
| pin_price+td_steam | close | pin $1k+ | 0-3 | 0.0 | -22.1 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 2-0 | 100.0 | 48.1 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 13-30 | 30.2 | -19.6 | -44.2 |
| fd_move+pin_price | close | pin $400-1k | 7-4 | 63.6 | 13.2 | 32.3 |
| fd_juice+pin_price | close | pin $400-1k | 3-6 | 33.3 | -17.4 | -39.9 |
| fd_move+pin_value | close | pin $400-1k | 35-41 | 46.1 | -3.9 | -13.2 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -53.4 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -53.4 | -100.0 |
| pin_price+td_steam | close | pin $400-1k | 1-0 | 100.0 | 77.9 | 195.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -16.4 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.1 | 13.1 |
| fd_juice+pin_price | close | receptions | 10-11 | 47.6 | -3.1 | -15.3 |
| fd_move+pin_price | close | receptions | 4-4 | 50.0 | 0.3 | 18.3 |
| fd_juice+pin_lead | close | receptions | 3-1 | 75.0 | 25.7 | 32.9 |
| fd_juice+pin_value | close | receptions | 2-0 | 100.0 | 51.4 | 56.9 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 51.4 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 36-38 | 48.6 | -1.5 | -8.3 |
| fd_move+pin_value | close | recv_yds | 60-68 | 46.9 | -3.2 | -11.6 |
| fd_move+pin_price | close | recv_yds | 12-8 | 60.0 | 9.0 | 13.1 |
| pin_lead+pin_price | close | recv_yds | 2-0 | 100.0 | 48.1 | 88.5 |
| fd_move+pin_value | close | rush_yds | 30-27 | 52.6 | 2.6 | -0.7 |
| pin_lead+pin_value | close | rush_yds | 14-21 | 40.0 | -9.8 | -24.6 |
| fd_move+pin_price | close | rush_yds | 8-2 | 80.0 | 30.2 | 50.8 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -49.4 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -49.4 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -4.2 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.4 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.5 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.0 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 48.6 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.7 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 17.9 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.5 | 115.6 |
| pin_price | early | pin $400-1k | 0-4 | 0.0 | -35.9 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -1.4 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 16.2 | 27.2 |
| pin_price | early | rush_yds | 1-1 | 50.0 | 0.0 | 7.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 24.0 | 72.0 |
| fd_move | early | pass_yds | 13-6 | 68.4 | 18.2 | 28.4 |
| fd_move | early | pin $400-1k | 0-3 | 0.0 | -50.6 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.5 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 0.7 | 14.0 |
| fd_move | early | recv_yds | 41-23 | 64.1 | 13.6 | 20.2 |
| fd_move | early | rush_yds | 29-25 | 53.7 | 3.6 | 0.9 |
| fd_juice | early | pass_tds | 9-6 | 60.0 | 10.5 | 9.5 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -48.6 | -100.0 |
| fd_juice | early | receptions | 38-25 | 60.3 | 10.3 | 12.3 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 51.9 | 76.9 |
| fd_juice | early | rush_yds | 2-1 | 66.7 | 16.5 | 19.4 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -22.1 | -100.0 |
| fd_move+pin_price | early | pin $400-1k | 0-1 | 0.0 | -50.6 | -100.0 |
| fd_move+pin_price | early | rush_yds | 0-1 | 0.0 | -50.6 | -100.0 |
