# NFL prop scorecard

Generated 2026-12-22 02:03 UTC. 3146 graded props (369 had no nflverse result and are not graded).

## Read this first: fit vs forward

**890 props before 2026-11-17 (fit) · 2256 on or after it (forward).**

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

Base rate: the over hit **47.4%** of 3146 graded props, but `expected %`
uses **each stat's own rate**, not that pooled one. A yardage over is near a coin
flip; an anytime-TD over 0.5 is a longshot. Scored against one pooled number every
anytime-TD signal would be charged an expectation it could never meet:

- **recv_yds**: over hit 52.4% of 1062
- **receptions**: over hit 48.1% of 881
- **rush_yds**: over hit 48.9% of 524
- **anytime_td**: over hit 23.1% of 321
- **pass_yds**: over hit 56.3% of 199
- **pass_tds**: over hit 43.4% of 159

Proposals appear at 50 decided props. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

Props for games kicking off on or after 2026-11-17. n=2256, over rate 48.4% of 2256.

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 3-1 | 75.0 | 51.3 | 23.7 | +1.65 | 41.2 | 0.5 | -0.05 | 0.0 | keep collecting (4/50) |
| pin_price | 1-2 | 33.3 | 40.0 | -6.6 | -1.02 | -34.0 | 0.0 | 3.6 | 66.7 | keep collecting (3/50) |
| fd_move | 66-41 | 61.7 | 50.8 | 10.8 | +19.32 | 18.1 | 1.1 | 0.18 | 6.5 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 32-25 | 56.1 | 49.8 | 6.3 | +0.76 | 1.3 | 0.07 | -0.07 | 43.9 | no edge shown yet |
| td_steam | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.0 | 0.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 273-292 | 48.3 | 50.2 | -1.8 | -56.52 | -10.0 |  |  |  | DROP: below break-even |
| pin_price | 74-195 | 27.5 | 32.6 | -5.1 | -59.6 | -22.2 |  |  |  | DROP: below break-even |
| fd_move | 642-610 | 51.3 | 49.8 | 1.5 | -28.72 | -2.3 |  |  |  | no edge shown yet |
| fd_juice | 356-276 | 56.3 | 50.0 | 6.4 | +1.7 | 0.3 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 73-70 | 51.0 | 50.3 | 0.8 | -6.15 | -4.3 |  |  |  | no edge shown yet |
| td_steam | 26-66 | 28.3 | 20.9 | 7.3 | -2.57 | -2.8 |  |  |  | DROP: below break-even |
| fd_move+pin_value | 76-77 | 49.7 | 50.0 | -0.3 | -9.74 | -6.4 |  |  |  | no edge shown yet |
| pin_lead+pin_value | 39-46 | 45.9 | 50.1 | -4.2 | -13.2 | -15.5 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 4-8 | 33.3 | 49.1 | -15.8 | -4.49 | -37.4 |  |  |  | keep collecting (12/50) |
| fd_move+pin_price | 10-8 | 55.6 | 50.7 | 4.9 | +0.84 | 4.7 |  |  |  | keep collecting (18/50) |
| fd_juice+pin_lead | 2-2 | 50.0 | 49.7 | 0.3 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| fd_juice+pin_value | 2-2 | 50.0 | 49.7 | 0.3 | -0.86 | -21.6 |  |  |  | keep collecting (4/50) |
| pin_price+td_steam | 0-2 | 0.0 | 20.9 | -20.9 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 54.1 | 45.9 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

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
| pin_price | 7-5 | 58.3 | 39.0 | 19.3 | +5.07 | 42.3 | 0.0 | 1.27 | 50.0 | keep collecting (12/50) |
| fd_move | 83-48 | 63.4 | 50.3 | 13.1 | +27.15 | 20.7 | 1.5 | 0.12 | 5.3 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 46-29 | 61.3 | 49.8 | 11.5 | +10.56 | 14.1 | 0.04 | 0.88 | 48.0 | PROMOTE: beats break-even and its own base rate |
| td_steam | 0-2 | 0.0 | 23.1 | -23.1 | -2.0 | -100.0 | 0.0 | 4.15 | 50.0 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV pts | CLV price | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| pin_value | 414-419 | 49.7 | 50.2 | -0.5 | -60.97 | -7.3 |  |  |  | DROP: below break-even |
| pin_price | 125-252 | 33.2 | 36.1 | -3.0 | -51.56 | -13.7 |  |  |  | DROP: below break-even |
| fd_move | 882-841 | 51.2 | 49.9 | 1.3 | -42.7 | -2.5 |  |  |  | no edge shown yet |
| fd_juice | 484-378 | 56.1 | 50.5 | 5.7 | +6.78 | 0.8 |  |  |  | PROMOTE: beats break-even and its own base rate |
| pin_lead | 95-92 | 50.8 | 50.1 | 0.7 | -9.11 | -4.9 |  |  |  | no edge shown yet |
| td_steam | 35-90 | 28.0 | 23.1 | 4.9 | -2.76 | -2.2 |  |  |  | DROP: below break-even |
| pin_lead+pin_value | 57-62 | 47.9 | 50.0 | -2.1 | -13.7 | -11.5 |  |  |  | no edge shown yet |
| fd_juice+pin_price | 9-10 | 47.4 | 50.0 | -2.6 | -2.54 | -13.4 |  |  |  | keep collecting (19/50) |
| fd_move+pin_value | 100-94 | 51.5 | 50.1 | 1.4 | -5.5 | -2.8 |  |  |  | no edge shown yet |
| fd_move+pin_price | 20-15 | 57.1 | 49.9 | 7.3 | +4.33 | 12.4 |  |  |  | keep collecting (35/50) |
| fd_juice+pin_lead | 2-3 | 40.0 | 50.1 | -10.1 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| fd_juice+pin_value | 2-3 | 40.0 | 50.1 | -10.1 | -1.86 | -37.3 |  |  |  | keep collecting (5/50) |
| pin_price+td_steam | 0-2 | 0.0 | 23.1 | -23.1 | -2.0 | -100.0 |  |  |  | keep collecting (2/50) |
| pin_lead+pin_price | 1-0 | 100.0 | 52.4 | 47.6 | +0.89 | 88.5 |  |  |  | keep collecting (1/50) |

## By Pinnacle limit and by stat (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | pass_tds | 5-4 | 55.6 | 3.4 | -21.1 |
| pin_value | close | pass_yds | 45-55 | 45.0 | -6.3 | -15.2 |
| pin_value | close | pin $1k+ | 269-254 | 51.4 | 1.1 | -4.3 |
| pin_value | close | pin $400-1k | 134-156 | 46.2 | -3.6 | -13.5 |
| pin_value | close | pin limit <$400 | 11-9 | 55.0 | 4.8 | 3.4 |
| pin_value | close | receptions | 23-11 | 67.6 | 18.3 | 7.0 |
| pin_value | close | recv_yds | 230-236 | 49.4 | -0.7 | -6.8 |
| pin_value | close | rush_yds | 111-113 | 49.6 | -0.4 | -6.5 |
| pin_price | close | anytime_td | 39-159 | 19.7 | -3.4 | -22.2 |
| pin_price | close | pass_tds | 8-19 | 29.6 | -22.1 | -32.8 |
| pin_price | close | pass_yds | 5-5 | 50.0 | -1.3 | -5.8 |
| pin_price | close | pin $1k+ | 73-145 | 33.5 | -2.3 | -10.4 |
| pin_price | close | pin $400-1k | 50-95 | 34.5 | -2.7 | -13.2 |
| pin_price | close | pin limit <$400 | 2-12 | 14.3 | -16.2 | -69.2 |
| pin_price | close | receptions | 34-42 | 44.7 | -5.2 | -9.1 |
| pin_price | close | recv_yds | 23-19 | 54.8 | 3.5 | 3.2 |
| pin_price | close | rush_yds | 16-8 | 66.7 | 16.8 | 30.4 |
| fd_move | close | pass_tds | 7-7 | 50.0 | 0.0 | 33.6 |
| fd_move | close | pass_yds | 96-80 | 54.5 | 5.9 | 2.8 |
| fd_move | close | pin $1k+ | 478-456 | 51.2 | 1.4 | -2.5 |
| fd_move | close | pin $400-1k | 325-305 | 51.6 | 1.6 | -1.5 |
| fd_move | close | pin limit <$400 | 18-25 | 41.9 | -8.4 | -20.4 |
| fd_move | close | receptions | 69-85 | 44.8 | -5.3 | -6.6 |
| fd_move | close | recv_yds | 478-461 | 50.9 | 0.9 | -4.2 |
| fd_move | close | rush_yds | 232-208 | 52.7 | 2.7 | -0.7 |
| fd_juice | close | pass_tds | 74-59 | 55.6 | 4.9 | 2.6 |
| fd_juice | close | pin $1k+ | 255-191 | 57.2 | 6.6 | 1.9 |
| fd_juice | close | pin $400-1k | 188-154 | 55.0 | 4.7 | -1.3 |
| fd_juice | close | pin limit <$400 | 6-6 | 50.0 | 0.0 | -11.6 |
| fd_juice | close | receptions | 393-302 | 56.5 | 6.1 | 1.1 |
| fd_juice | close | recv_yds | 4-7 | 36.4 | -11.2 | -35.5 |
| fd_juice | close | rush_yds | 13-10 | 56.5 | 6.6 | -1.3 |
| pin_lead | close | pass_tds | 3-1 | 75.0 | 21.7 | 44.4 |
| pin_lead | close | pass_yds | 12-13 | 48.0 | -1.2 | -9.5 |
| pin_lead | close | pin $1k+ | 65-49 | 57.0 | 6.8 | 6.0 |
| pin_lead | close | pin $400-1k | 30-43 | 41.1 | -8.7 | -21.9 |
| pin_lead | close | receptions | 4-1 | 80.0 | 31.9 | 26.8 |
| pin_lead | close | recv_yds | 50-47 | 51.5 | 1.1 | -2.8 |
| pin_lead | close | rush_yds | 26-30 | 46.4 | -3.2 | -12.7 |
| td_steam | close | anytime_td | 35-90 | 28.0 | 4.9 | -2.2 |
| td_steam | close | pin $1k+ | 11-18 | 37.9 | 14.9 | -18.0 |
| td_steam | close | pin $400-1k | 4-4 | 50.0 | 26.9 | -1.6 |
| td_steam | close | pin limit <$400 | 1-1 | 50.0 | 26.9 | -33.4 |
| pin_price+td_steam | close | anytime_td | 0-2 | 0.0 | -23.1 | -100.0 |
| pin_lead+pin_value | close | pass_tds | 2-1 | 66.7 | 10.1 | -5.8 |
| fd_juice+pin_lead | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_value | close | pass_tds | 0-1 | 0.0 | -56.6 | -100.0 |
| fd_juice+pin_price | close | pass_tds | 1-1 | 50.0 | 6.6 | 9.0 |
| pin_lead+pin_value | close | pass_yds | 8-6 | 57.1 | 8.0 | 7.7 |
| fd_move+pin_price | close | pass_yds | 1-2 | 33.3 | -10.4 | -37.2 |
| fd_move+pin_value | close | pass_yds | 15-15 | 50.0 | 0.0 | -5.8 |
| pin_lead+pin_value | close | pin $1k+ | 44-33 | 57.1 | 6.9 | 5.6 |
| fd_juice+pin_price | close | pin $1k+ | 6-4 | 60.0 | 10.9 | 10.5 |
| fd_move+pin_value | close | pin $1k+ | 64-57 | 52.9 | 2.7 | -0.3 |
| fd_move+pin_price | close | pin $1k+ | 13-10 | 56.5 | 6.8 | 6.5 |
| fd_juice+pin_lead | close | pin $1k+ | 2-1 | 66.7 | 18.3 | 4.6 |
| fd_juice+pin_value | close | pin $1k+ | 2-1 | 66.7 | 18.3 | 4.6 |
| pin_price+td_steam | close | pin $1k+ | 0-2 | 0.0 | -23.1 | -100.0 |
| pin_lead+pin_price | close | pin $1k+ | 1-0 | 100.0 | 47.6 | 88.5 |
| pin_lead+pin_value | close | pin $400-1k | 13-29 | 31.0 | -18.7 | -42.9 |
| fd_move+pin_price | close | pin $400-1k | 6-3 | 66.7 | 16.3 | 40.7 |
| fd_juice+pin_price | close | pin $400-1k | 3-6 | 33.3 | -17.7 | -39.9 |
| fd_move+pin_value | close | pin $400-1k | 33-35 | 48.5 | -1.5 | -8.5 |
| fd_juice+pin_lead | close | pin $400-1k | 0-2 | 0.0 | -52.7 | -100.0 |
| fd_juice+pin_value | close | pin $400-1k | 0-2 | 0.0 | -52.7 | -100.0 |
| fd_move+pin_price | close | pin limit <$400 | 1-2 | 33.3 | -16.2 | -28.0 |
| fd_move+pin_value | close | pin limit <$400 | 3-2 | 60.0 | 10.2 | 13.1 |
| fd_juice+pin_price | close | receptions | 8-9 | 47.1 | -3.7 | -16.0 |
| fd_move+pin_price | close | receptions | 3-4 | 42.9 | -6.3 | 4.1 |
| fd_juice+pin_lead | close | receptions | 2-0 | 100.0 | 51.9 | 56.9 |
| fd_juice+pin_value | close | receptions | 2-0 | 100.0 | 51.9 | 56.9 |
| pin_lead+pin_value | close | receptions | 4-0 | 100.0 | 51.9 | 58.5 |
| pin_lead+pin_value | close | recv_yds | 31-35 | 47.0 | -3.3 | -11.5 |
| fd_move+pin_value | close | recv_yds | 57-58 | 49.6 | -0.7 | -6.6 |
| fd_move+pin_price | close | recv_yds | 11-8 | 57.9 | 6.7 | 9.1 |
| pin_lead+pin_price | close | recv_yds | 1-0 | 100.0 | 47.6 | 88.5 |
| fd_move+pin_value | close | rush_yds | 28-21 | 57.1 | 7.1 | 7.7 |
| pin_lead+pin_value | close | rush_yds | 12-20 | 37.5 | -12.1 | -29.3 |
| fd_move+pin_price | close | rush_yds | 5-1 | 83.3 | 33.7 | 57.1 |
| fd_juice+pin_lead | close | rush_yds | 0-2 | 0.0 | -48.9 | -100.0 |
| fd_juice+pin_value | close | rush_yds | 0-2 | 0.0 | -48.9 | -100.0 |
| pin_value | early | pass_yds | 1-1 | 50.0 | -6.3 | -5.8 |
| pin_value | early | pin $1k+ | 16-8 | 66.7 | 16.3 | 24.7 |
| pin_value | early | pin $400-1k | 2-1 | 66.7 | 16.3 | 25.7 |
| pin_value | early | pin limit <$400 | 2-4 | 33.3 | -17.3 | -37.4 |
| pin_value | early | receptions | 1-0 | 100.0 | 48.1 | 64.9 |
| pin_value | early | recv_yds | 10-7 | 58.8 | 8.7 | 10.8 |
| pin_value | early | rush_yds | 8-5 | 61.5 | 11.8 | 15.9 |
| pin_price | early | anytime_td | 2-3 | 40.0 | 16.9 | 46.0 |
| pin_price | early | pin $1k+ | 6-1 | 85.7 | 47.2 | 115.6 |
| pin_price | early | pin $400-1k | 0-3 | 0.0 | -31.4 | -100.0 |
| pin_price | early | pin limit <$400 | 1-1 | 50.0 | -1.9 | -1.0 |
| pin_price | early | receptions | 4-2 | 66.7 | 16.0 | 27.2 |
| pin_price | early | rush_yds | 1-0 | 100.0 | 51.1 | 114.0 |
| fd_move | early | pass_tds | 2-1 | 66.7 | 23.3 | 72.0 |
| fd_move | early | pass_yds | 12-5 | 70.6 | 20.2 | 32.5 |
| fd_move | early | pin $400-1k | 0-2 | 0.0 | -50.7 | -100.0 |
| fd_move | early | pin limit <$400 | 2-1 | 66.7 | 16.3 | 25.1 |
| fd_move | early | receptions | 2-2 | 50.0 | 0.9 | 14.0 |
| fd_move | early | recv_yds | 39-21 | 65.0 | 14.3 | 22.1 |
| fd_move | early | rush_yds | 28-19 | 59.6 | 9.4 | 12.0 |
| fd_juice | early | pass_tds | 8-6 | 57.1 | 8.1 | 5.8 |
| fd_juice | early | pin $400-1k | 0-1 | 0.0 | -48.1 | -100.0 |
| fd_juice | early | receptions | 36-22 | 62.1 | 12.1 | 15.8 |
| fd_juice | early | recv_yds | 1-0 | 100.0 | 52.4 | 76.9 |
| fd_juice | early | rush_yds | 1-1 | 50.0 | 0.0 | -10.0 |
| td_steam | early | anytime_td | 0-2 | 0.0 | -23.1 | -100.0 |
