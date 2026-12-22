# NFL prop scorecard

Generated 2026-12-22 12:06 UTC. 3174 graded props (331 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2284 on or after it (forward).**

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

Base rate: the over hit **47.6%** of 3174 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 52.6% of 1072
- **receptions**: over hit 48.2% of 893
- **rush_yds**: over hit 49.2% of 528
- **anytime_td**: over hit 23.4% of 321
- **pass_yds**: over hit 56.2% of 201
- **pass_tds**: over hit 43.4% of 159

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2284, over rate 48.6% of 2284.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.2 | 23.8 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-3 | 25.0 | 42.7 | -17.7 | -2.02 | -50.5 | 0.0 | 2.7 | 50.0 | keep collecting (4/50) |
| fd_move | 66-42 | 61.1 | 50.8 | 10.3 | +18.32 | 17.0 | 1.09 | 0.18 | 6.5 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 32-25 | 56.1 | 49.8 | 6.3 | +0.76 | 1.3 | 0.07 | -0.07 | 43.9 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 21.3 | -21.3 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 277-300 | 48.0 | 50.1 | -2.1 | -60.98 | -10.6 |  |  |  | DROP: below break-even |
| pin_price | 75-195 | 27.8 | 32.9 | -5.2 | -52.1 | -19.3 |  |  |  | DROP: below break-even |
| fd_move | 646-622 | 50.9 | 49.8 | 1.2 | -37.18 | -2.9 |  |  |  | no edge shown yet |
| fd_juice | 361-280 | 56.3 | 50.0 | 6.3 | +2.01 | 0.3 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 75-71 | 51.4 | 50.3 | 1.1 | -5.38 | -3.7 |  |  |  | no edge shown yet |
| td_steam | 26-66 | 28.3 | 21.3 | 6.9 | -2.57 | -2.8 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 77-81 | 48.7 | 49.8 | -1.1 | -12.86 | -8.1 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 40-47 | 46.0 | 50.1 | -4.2 | -13.32 | -15.3 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 4-8 | 33.3 | 49.1 | -15.8 | -4.49 | -37.4 |  |  |  | keep collecting (12/50) |
| fd_move+pin_price | 10-9 | 52.6 | 50.8 | 1.8 | -0.16 | -0.8 |  |  |  | keep collecting (19/50) |
| fd_juice+pin_lead | 2-2 | 50.0 | 50.0 | 0.0 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| fd_juice+pin_value | 2-2 | 50.0 | 50.0 | 0.0 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| pin_price+td_steam | 0-2 | 0.0 | 21.3 | -21.3 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 54.3 | 45.7 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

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
| pin_price | 7-6 | 53.8 | 40.0 | 13.8 | +4.07 | 31.3 | 0.0 | 1.17 | 46.2 | keep collecting (13/50) |
| fd_move | 83-49 | 62.9 | 50.3 | 12.6 | +26.15 | 19.8 | 1.49 | 0.12 | 5.3 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 46-29 | 61.3 | 49.8 | 11.5 | +10.56 | 14.1 | 0.04 | 0.88 | 48.0 | PROMOTE: beats break-even and its own base rate |
| td_steam | 0-2 | 0.0 | 23.4 | -23.4 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |
| fd_move+pin_price | 0-1 | 0.0 | 50.8 | -50.8 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 418-427 | 49.5 | 50.1 | -0.7 | -65.43 | -7.7 |  |  |  | DROP: below break-even |
| pin_price | 126-252 | 33.3 | 36.3 | -3.0 | -44.06 | -11.7 |  |  |  | DROP: below break-even |
| fd_move | 886-853 | 50.9 | 49.9 | 1.1 | -51.16 | -2.9 |  |  |  | no edge shown yet |
| fd_juice | 489-382 | 56.1 | 50.5 | 5.7 | +7.09 | 0.8 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 97-93 | 51.1 | 50.1 | 1.0 | -8.34 | -4.4 |  |  |  | no edge shown yet |
| td_steam | 35-90 | 28.0 | 23.4 | 4.6 | -2.76 | -2.2 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 58-63 | 47.9 | 50.1 | -2.1 | -13.82 | -11.4 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 9-10 | 47.4 | 50.0 | -2.6 | -2.54 | -13.4 |  |  |  | keep collecting (19/50) |
| fd_move+pin_value | 101-98 | 50.8 | 50.1 | 0.7 | -8.62 | -4.3 |  |  |  | no edge shown yet |
| fd_move+pin_price | 20-16 | 55.6 | 50.0 | 5.6 | +3.33 | 9.3 |  |  |  | keep collecting (36/50) |
| fd_juice+pin_lead | 2-3 | 40.0 | 50.3 | -10.3 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 50.3 | -10.3 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 0-2 | 0.0 | 23.4 | -23.4 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 52.6 | 47.4 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-4 | 55.6 | 3.4 | -21.1 |
| pin_value | close | pass_yds | 47-55 | 46.1 | -5.1 | -13.1 |
| pin_value | close | pin $1k+ | 273-261 | 51.1 | 0.8 | -4.8 |
| pin_value | close | pin $400-1k | 134-157 | 46.0 | -3.8 | -13.8 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.8 | 3.4 |
| pin_value | close | receptions | 23-11 | 67.6 | 18.3 | 7.0 |
| pin_value | close | recv_yds | 232-241 | 49.0 | -0.9 | -7.4 |
| pin_value | close | rush_yds | 111-116 | 48.9 | -1.1 | -7.7 |
| pin_price | close | anytime_td | 40-158 | 20.2 | -3.2 | -17.9 |
| pin_price | close | pass_tds | 8-19 | 29.6 | -22.1 | -32.8 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.2 | -5.8 |
| pin_price | close | pin $1k+ | 73-145 | 33.5 | -2.5 | -10.4 |
| pin_price | close | pin $400-1k | 50-96 | 34.2 | -3.2 | -13.8 |
| pin_price | close | pin limit <$400 | 3-11 | 21.4 | -9.3 | -8.5 |
| pin_price | close | receptions | 34-42 | 44.7 | -5.2 | -9.1 |
| pin_price | close | recv_yds | 23-19 | 54.8 | 3.4 | 3.2 |
| pin_price | close | rush_yds | 16-9 | 64.0 | 14.0 | 25.2 |
| fd_move | close | pass_tds | 7-7 | 50.0 | 0.0 | 33.6 |
| fd_move | close | pass_yds | 97-81 | 54.5 | 5.9 | 2.7 |
| fd_move | close | pin $1k+ | 482-466 | 50.8 | 1.1 | -3.1 |
| fd_move | close | pin $400-1k | 325-307 | 51.4 | 1.4 | -1.8 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.4 | -20.4 |
| fd_move | close | receptions | 69-88 | 43.9 | -6.2 | -8.4 |
| fd_move | close | recv_yds | 479-467 | 50.6 | 0.6 | -4.7 |
| fd_move | close | rush_yds | 234-210 | 52.7 | 2.7 | -0.7 |
| fd_juice | close | pass_tds | 74-59 | 55.6 | 4.9 | 2.6 |
| fd_juice | close | pin $1k+ | 260-195 | 57.1 | 6.6 | 1.9 |
| fd_juice | close | pin $400-1k | 188-154 | 55.0 | 4.7 | -1.3 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 398-306 | 56.5 | 6.1 | 1.1 |
| fd_juice | close | recv_yds | 4-7 | 36.4 | -11.0 | -35.5 |
| fd_juice | close | rush_yds | 13-10 | 56.5 | 6.6 | -1.3 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.7 | 44.4 |
| pin_lead | close | pass_yds | 12-13 | 48.0 | -1.3 | -9.5 |
| pin_lead | close | pin $1k+ | 67-50 | 57.3 | 7.0 | 6.6 |
| pin_lead | close | pin $400-1k | 30-43 | 41.1 | -8.8 | -21.9 |
| pin_lead | close | receptions | 4-1 | 80.0 | 31.8 | 26.8 |
| pin_lead | close | recv_yds | 52-48 | 52.0 | 1.5 | -2.0 |
| pin_lead | close | rush_yds | 26-30 | 46.4 | -3.3 | -12.7 |
| td_steam | close | anytime_td | 35-90 | 28.0 | 4.6 | -2.2 |
| td_steam | close | pin $1k+ | 11-18 | 37.9 | 14.6 | -18.0 |
| td_steam | close | pin $400-1k | 4-4 | 50.0 | 26.6 | -1.6 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 26.6 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-2 | 0.0 | -23.4 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 10.1 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 6.6 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 8.0 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -10.4 | -37.2 |
| fd_move+pin_value | close | pass_yds | 16-15 | 51.6 | 1.8 | -2.7 |
| pin_lead+pin_value | close | pin $1k+ | 45-34 | 57.0 | 6.7 | 5.3 |
| fd_juice+pin_price | close | pin $1k+ | 6-4 | 60.0 | 11.0 | 10.5 |
| fd_move+pin_value | close | pin $1k+ | 65-60 | 52.0 | 1.9 | -2.0 |
| fd_move+pin_price | close | pin $1k+ | 13-10 | 56.5 | 6.7 | 6.5 |
| fd_juice+pin_lead | close | pin $1k+ | 2-1 | 66.7 | 18.2 | 4.6 |
| fd_juice+pin_value | close | pin $1k+ | 2-1 | 66.7 | 18.2 | 4.6 |
| pin_price+td_steam | close | pin $1k+ | 0-2 | 0.0 | -23.4 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 47.4 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 13-29 | 31.0 | -18.7 | -42.9 |
| fd_move+pin_price | close | pin $400-1k | 6-4 | 60.0 | 9.6 | 26.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-6 | 33.3 | -17.7 | -39.9 |
| fd_move+pin_value | close | pin $400-1k | 33-36 | 47.8 | -2.2 | -9.8 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -52.9 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -52.9 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -16.3 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 8-9 | 47.1 | -3.7 | -16.0 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -6.4 | 4.1 |
| fd_juice+pin_lead | close | receptions | 2-0 | 100.0 | 51.8 | 56.9 |
| fd_juice+pin_value | close | receptions | 2-0 | 100.0 | 51.8 | 56.9 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 51.8 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 32-36 | 47.1 | -3.2 | -11.3 |
| fd_move+pin_value | close | recv_yds | 57-61 | 48.3 | -1.9 | -8.9 |
| fd_move+pin_price | close | recv_yds | 11-8 | 57.9 | 6.7 | 9.1 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 47.4 | 88.5 |
| fd_move+pin_value | close | rush_yds | 28-22 | 56.0 | 6.0 | 5.6 |
| pin_lead+pin_value | close | rush_yds | 12-20 | 37.5 | -12.3 | -29.3 |
| fd_move+pin_price | close | rush_yds | 5-2 | 71.4 | 21.5 | 34.6 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -49.2 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -49.2 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -6.2 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.2 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.4 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.3 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 48.2 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.7 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 16.6 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.0 | 115.6 |
| pin_price | early | pin $400-1k | 0-4 | 0.0 | -36.4 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -1.8 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 16.1 | 27.2 |
| pin_price | early | rush_yds | 1-1 | 50.0 | 0.0 | 7.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 23.3 | 72.0 |
| fd_move | early | pass_yds | 12-5 | 70.6 | 20.2 | 32.5 |
| fd_move | early | pin $400-1k | 0-3 | 0.0 | -50.9 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.4 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 0.9 | 14.0 |
| fd_move | early | recv_yds | 39-21 | 65.0 | 14.2 | 22.1 |
| fd_move | early | rush_yds | 28-20 | 58.3 | 8.2 | 9.6 |
| fd_juice | early | pass_tds | 8-6 | 57.1 | 8.1 | 5.8 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -48.2 | -100.0 |
| fd_juice | early | receptions | 36-22 | 62.1 | 12.1 | 15.8 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 52.6 | 76.9 |
| fd_juice | early | rush_yds | 1-1 | 50.0 | 0.0 | -10.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -23.4 | -100.0 |
| fd_move+pin_price | early | pin $400-1k | 0-1 | 0.0 | -50.8 | -100.0 |
| fd_move+pin_price | early | rush_yds | 0-1 | 0.0 | -50.8 | -100.0 |
