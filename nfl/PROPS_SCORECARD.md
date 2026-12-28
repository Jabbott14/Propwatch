# NFL prop scorecard

Generated 2026-12-28 06:00 UTC. 3647 graded props (387 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2757 on or after it (forward).**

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

Base rate: the over hit **46.9%** of 3647 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 51.6% of 1225
- **receptions**: over hit 48.7% of 1027
- **rush_yds**: over hit 48.8% of 603
- **anytime_td**: over hit 21.8% of 380
- **pass_yds**: over hit 53.9% of 230
- **pass_tds**: over hit 43.4% of 182

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2757, over rate 47.6% of 2757.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.0 | 24.0 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-3 | 25.0 | 42.4 | -17.4 | -2.02 | -50.5 | 0.0 | 2.7 | 50.0 | keep collecting (4/50) |
| fd_move | 71-53 | 57.3 | 50.4 | 6.9 | +11.95 | 9.6 | 0.97 | 0.18 | 6.5 | no edge shown yet |
| fd_juice | 38-29 | 56.7 | 49.9 | 6.9 | +1.59 | 2.4 | 0.15 | -0.29 | 43.3 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 19.9 | -19.9 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |
| fd_move+pin_price | 0-1 | 0.0 | 51.3 | -51.3 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 338-365 | 48.1 | 50.1 | -2.0 | -72.75 | -10.3 |  |  |  | DROP: below break-even |
| pin_price | 94-247 | 27.6 | 32.1 | -4.5 | -75.61 | -22.2 |  |  |  | DROP: below break-even |
| fd_move | 783-741 | 51.4 | 49.9 | 1.5 | -29.64 | -1.9 |  |  |  | no edge shown yet |
| fd_juice | 435-339 | 56.2 | 50.0 | 6.2 | +1.46 | 0.2 |  |  |  | no edge shown yet |
| pin_lead | 89-82 | 52.0 | 50.2 | 1.8 | -3.7 | -2.2 |  |  |  | no edge shown yet |
| td_steam | 30-82 | 26.8 | 19.9 | 6.9 | -11.52 | -10.3 |  |  |  | no edge shown yet |
| fd_move+pin_value | 89-97 | 47.8 | 50.1 | -2.2 | -18.18 | -9.8 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 46-50 | 47.9 | 50.0 | -2.1 | -11.01 | -11.5 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 6-10 | 37.5 | 49.0 | -11.5 | -4.98 | -31.1 |  |  |  | keep collecting (16/50) |
| fd_move+pin_price | 17-11 | 60.7 | 50.4 | 10.3 | +4.43 | 15.8 |  |  |  | keep collecting (28/50) |
| fd_juice+pin_lead | 3-3 | 50.0 | 49.9 | 0.1 | -0.68 | -11.4 |  |  |  | keep collecting (6/50) |
| fd_juice+pin_value | 2-2 | 50.0 | 49.8 | 0.2 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| pin_price+td_steam | 1-3 | 25.0 | 19.9 | 5.1 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 52.6 | 47.4 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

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
| pin_value | 20-13 | 60.6 | 50.2 | 10.4 | +4.45 | 13.5 | -0.42 | -0.03 | 0.0 | keep collecting (33/50) |
| pin_price | 7-6 | 53.8 | 39.4 | 14.5 | +4.07 | 31.3 | 0.0 | 1.17 | 46.2 | keep collecting (13/50) |
| fd_move | 88-60 | 59.5 | 50.1 | 9.4 | +19.79 | 13.4 | 1.34 | 0.12 | 5.4 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 52-33 | 61.2 | 50.0 | 11.2 | +11.38 | 13.4 | 0.11 | 0.59 | 47.1 | no edge shown yet |
| td_steam | 0-2 | 0.0 | 21.8 | -21.8 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |
| fd_move+pin_price | 0-1 | 0.0 | 51.2 | -51.2 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 479-492 | 49.3 | 50.1 | -0.7 | -77.2 | -8.0 |  |  |  | DROP: below break-even |
| pin_price | 145-304 | 32.3 | 35.2 | -2.9 | -67.57 | -15.0 |  |  |  | no edge shown yet |
| fd_move | 1023-972 | 51.3 | 50.0 | 1.3 | -43.62 | -2.2 |  |  |  | no edge shown yet |
| fd_juice | 563-441 | 56.1 | 50.3 | 5.7 | +6.53 | 0.7 |  |  |  | no edge shown yet |
| pin_lead | 111-104 | 51.6 | 50.1 | 1.6 | -6.66 | -3.1 |  |  |  | no edge shown yet |
| td_steam | 39-106 | 26.9 | 21.8 | 5.1 | -11.71 | -8.1 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 64-66 | 49.2 | 50.0 | -0.8 | -11.51 | -8.9 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 11-12 | 47.8 | 50.1 | -2.2 | -3.04 | -13.2 |  |  |  | keep collecting (23/50) |
| fd_move+pin_value | 113-114 | 49.8 | 50.1 | -0.4 | -13.94 | -6.1 |  |  |  | no edge shown yet |
| fd_move+pin_price | 27-18 | 60.0 | 49.9 | 10.1 | +7.92 | 17.6 |  |  |  | keep collecting (45/50) |
| fd_juice+pin_lead | 3-4 | 42.9 | 50.2 | -7.4 | -1.68 | -24.0 |  |  |  | keep collecting (7/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 50.3 | -10.3 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 1-3 | 25.0 | 21.8 | 3.2 | -1.05 | -26.2 |  |  |  | keep collecting (4/50) |
| pin_lead+pin_price | 2-0 | 100.0 | 51.6 | 48.4 | +1.77 | 88.5 |  |  |  | keep collecting (2/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 6-6 | 50.0 | 0.0 | -29.2 |
| pin_value | close | pass_yds | 55-66 | 45.5 | -5.4 | -14.3 |
| pin_value | close | pin $1k+ | 304-296 | 50.7 | 0.5 | -5.7 |
| pin_value | close | pin $400-1k | 164-187 | 46.7 | -3.2 | -12.5 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 5.0 | 3.4 |
| pin_value | close | receptions | 25-14 | 64.1 | 14.4 | 2.2 |
| pin_value | close | recv_yds | 265-272 | 49.3 | -0.6 | -6.9 |
| pin_value | close | rush_yds | 128-134 | 48.9 | -1.1 | -7.8 |
| pin_price | close | anytime_td | 45-194 | 18.8 | -3.0 | -23.8 |
| pin_price | close | pass_tds | 10-21 | 32.3 | -18.8 | -27.5 |
| pin_price | close | pass_yds | 5-6 | 45.5 | -5.6 | -14.3 |
| pin_price | close | pin $1k+ | 87-158 | 35.5 | -0.5 | -7.2 |
| pin_price | close | pin $400-1k | 55-133 | 29.3 | -5.5 | -24.9 |
| pin_price | close | pin limit <$400 | 3-13 | 18.8 | -10.0 | -19.9 |
| pin_price | close | receptions | 40-49 | 44.9 | -5.2 | -8.5 |
| pin_price | close | recv_yds | 26-22 | 54.2 | 3.3 | 2.1 |
| pin_price | close | rush_yds | 19-12 | 61.3 | 11.5 | 19.2 |
| fd_move | close | pass_tds | 9-8 | 52.9 | 1.8 | 43.9 |
| fd_move | close | pass_yds | 113-93 | 54.9 | 5.7 | 3.4 |
| fd_move | close | pin $1k+ | 557-524 | 51.5 | 1.6 | -1.7 |
| fd_move | close | pin $400-1k | 377-353 | 51.6 | 1.6 | -1.3 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.3 | -20.4 |
| fd_move | close | receptions | 85-98 | 46.4 | -3.6 | -3.2 |
| fd_move | close | recv_yds | 551-530 | 51.0 | 1.0 | -4.0 |
| fd_move | close | rush_yds | 265-243 | 52.2 | 2.1 | -1.7 |
| fd_juice | close | pass_tds | 88-64 | 57.9 | 7.2 | 6.0 |
| fd_juice | close | pin $1k+ | 296-224 | 56.9 | 6.5 | 1.3 |
| fd_juice | close | pin $400-1k | 216-177 | 55.0 | 4.7 | -0.9 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 452-355 | 56.0 | 5.7 | 0.1 |
| fd_juice | close | recv_yds | 6-11 | 35.3 | -13.9 | -32.8 |
| fd_juice | close | rush_yds | 17-11 | 60.7 | 10.5 | 6.8 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.7 | 44.4 |
| pin_lead | close | pass_yds | 12-14 | 46.2 | -3.5 | -13.0 |
| pin_lead | close | pin $1k+ | 78-58 | 57.4 | 7.2 | 7.1 |
| pin_lead | close | pin $400-1k | 33-46 | 41.8 | -8.2 | -20.7 |
| pin_lead | close | receptions | 5-2 | 71.4 | 22.4 | 21.7 |
| pin_lead | close | recv_yds | 61-55 | 52.6 | 2.3 | -0.9 |
| pin_lead | close | rush_yds | 30-32 | 48.4 | -1.3 | -9.0 |
| td_steam | close | anytime_td | 39-106 | 26.9 | 5.1 | -8.1 |
| td_steam | close | pin $1k+ | 11-20 | 35.5 | 13.6 | -23.2 |
| td_steam | close | pin $400-1k | 8-5 | 61.5 | 39.7 | 45.6 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 28.2 | -33.4 |
| pin_price+td_steam | close | anytime_td | 1-3 | 25.0 | 3.2 | -26.2 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 10.1 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 6.6 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 7.7 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -12.8 | -37.2 |
| fd_move+pin_value | close | pass_yds | 19-18 | 51.4 | 1.2 | -3.2 |
| pin_lead+pin_value | close | pin $1k+ | 51-36 | 58.6 | 8.5 | 8.6 |
| fd_juice+pin_price | close | pin $1k+ | 8-6 | 57.1 | 7.5 | 3.9 |
| fd_move+pin_value | close | pin $1k+ | 73-69 | 51.4 | 1.2 | -3.1 |
| fd_move+pin_price | close | pin $1k+ | 19-11 | 63.3 | 13.6 | 20.7 |
| fd_juice+pin_lead | close | pin $1k+ | 3-2 | 60.0 | 10.8 | 6.3 |
| fd_juice+pin_value | close | pin $1k+ | 2-1 | 66.7 | 18.0 | 4.6 |
| pin_price+td_steam | close | pin $1k+ | 0-3 | 0.0 | -21.8 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 2-0 | 100.0 | 48.4 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 13-30 | 30.2 | -19.6 | -44.2 |
| fd_move+pin_price | close | pin $400-1k | 7-5 | 58.3 | 7.8 | 21.3 |
| fd_juice+pin_price | close | pin $400-1k | 3-6 | 33.3 | -17.4 | -39.9 |
| fd_move+pin_value | close | pin $400-1k | 37-43 | 46.2 | -3.8 | -12.8 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -52.7 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -52.7 | -100.0 |
| pin_price+td_steam | close | pin $400-1k | 1-0 | 100.0 | 78.2 | 195.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -16.3 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 10-11 | 47.6 | -3.1 | -15.3 |
| fd_move+pin_price | close | receptions | 5-4 | 55.6 | 6.0 | 27.2 |
| fd_juice+pin_lead | close | receptions | 3-1 | 75.0 | 25.7 | 32.9 |
| fd_juice+pin_value | close | receptions | 2-0 | 100.0 | 51.3 | 56.9 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 51.3 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 36-38 | 48.6 | -1.4 | -8.3 |
| fd_move+pin_value | close | recv_yds | 63-69 | 47.7 | -2.4 | -10.0 |
| fd_move+pin_price | close | recv_yds | 13-9 | 59.1 | 8.2 | 11.4 |
| pin_lead+pin_price | close | recv_yds | 2-0 | 100.0 | 48.4 | 88.5 |
| fd_move+pin_value | close | rush_yds | 31-27 | 53.4 | 3.3 | 0.8 |
| pin_lead+pin_value | close | rush_yds | 14-21 | 40.0 | -9.6 | -24.6 |
| fd_move+pin_price | close | rush_yds | 8-3 | 72.7 | 23.3 | 37.1 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -48.8 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -48.8 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -3.9 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.5 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.3 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.1 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 48.7 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.8 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 18.2 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.8 | 115.6 |
| pin_price | early | pin $400-1k | 0-4 | 0.0 | -35.9 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -1.3 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 16.2 | 27.2 |
| pin_price | early | rush_yds | 1-1 | 50.0 | 0.0 | 7.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 23.3 | 72.0 |
| fd_move | early | pass_yds | 13-7 | 65.0 | 14.6 | 22.0 |
| fd_move | early | pin $400-1k | 0-3 | 0.0 | -50.5 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.3 | 25.1 |
| fd_move | early | receptions | 3-2 | 60.0 | 10.8 | 35.2 |
| fd_move | early | recv_yds | 41-24 | 63.1 | 12.8 | 18.4 |
| fd_move | early | rush_yds | 29-26 | 52.7 | 2.5 | -0.9 |
| fd_juice | early | pass_tds | 9-6 | 60.0 | 10.4 | 9.5 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -48.7 | -100.0 |
| fd_juice | early | receptions | 39-26 | 60.0 | 9.9 | 12.2 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 51.6 | 76.9 |
| fd_juice | early | rush_yds | 3-1 | 75.0 | 25.0 | 31.6 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -21.8 | -100.0 |
| fd_move+pin_price | early | pin $400-1k | 0-1 | 0.0 | -51.2 | -100.0 |
| fd_move+pin_price | early | rush_yds | 0-1 | 0.0 | -51.2 | -100.0 |
