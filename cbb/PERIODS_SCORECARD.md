# CBB period scorecard — halves and half team totals

Generated 2026-12-22 19:31 UTC. 4347 graded period markets (452 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3228 on or after it (forward).** Every signal and threshold here was chosen by looking at the
fit markets, so a label there is a **hypothesis**; only the forward table is
**evidence**. Base rates are measured separately in each period.

Retail lines from the FanDuel event feed, sharp reference from Pinnacle at
period 1. Second-half markets settle **including overtime**, which is how
FanDuel grades them, and the finals file carries `h1a`/`h1h` so the second half
is simply final minus first half.

**There are no tickets/money splits on any period market** — the Action Network
splits feed is full-game only — so every signal here is handicap or price.
Pinnacle covers the first half only, so 2nd-half markets run on FanDuel's own
movement alone.

Base rates on this sample:

- **spread**: default side won 48.2% (n=1275)
- **total**: default side won 48.7% (n=864)
- **ml**: default side won 70.8% (n=761)
- **tt_home**: default side won 50.8% (n=715)
- **tt_away**: default side won 52.5% (n=701)
- **2h_tt_ot**: default side won 87.9% (n=66)
- **2h_tt_no_ot**: default side won 49.9% (n=1350)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 126-120 | 51.2 | 49.6 | 1.6 | -10.86 | -4.4 | 0.26 | no edge shown yet |
| pin_price | 15-50-3 | 23.1 | 32.4 | -9.3 | -28.45 | -41.8 | 0.54 | no edge shown yet |
| follow_move | 213-197-7 | 52.0 | 49.5 | 2.5 | +8.1 | 1.9 | -0.06 | no edge shown yet |
| fd_juice | 40-46 | 46.5 | 50.2 | -3.7 | -12.29 | -14.3 | 0.31 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.0 | -49.0 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 348-309 | 53.0 | 49.7 | 3.3 | -8.7 | -1.3 |  | no edge shown yet |
| pin_price | 38-112-6 | 25.3 | 31.6 | -6.2 | -14.56 | -9.3 |  | no edge shown yet |
| follow_move | 1190-1247-22 | 48.8 | 49.8 | -1.0 | -139.15 | -5.7 |  | DROP: below break-even |
| fd_juice | 195-183 | 51.6 | 50.2 | 1.4 | -20.54 | -5.4 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |
| follow_move+pin_price | 12-34-2 | 26.1 | 31.4 | -5.3 | +14.55 | 30.3 |  | keep collecting (46/50) |
| follow_move+pin_value | 35-31 | 53.0 | 50.1 | 3.0 | -0.35 | -0.5 |  | no edge shown yet |

# FIT (in-sample — this is the hypothesis)

## EARLY  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 69-61 | 53.1 | 49.9 | 3.1 | -1.14 | -0.9 | 0.22 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 9-27 | 25.0 | 28.9 | -3.9 | +10.86 | 30.2 | 0.51 | keep collecting (36/50) |
| follow_move | 135-116-3 | 53.8 | 51.5 | 2.3 | -2.06 | -0.8 | -0.04 | HYPOTHESIS (in-sample) -- no edge shown yet |
| fd_juice | 17-29 | 37.0 | 50.1 | -13.1 | -15.07 | -32.8 | 0.15 | keep collecting (46/50) |
| follow_move+pin_value | 3-3 | 50.0 | 50.1 | -0.1 | -0.29 | -4.9 | 0.17 | keep collecting (6/50) |
| follow_move+pin_price | 1-0 | 100.0 | 28.3 | 71.7 | +5.9 | 590.0 | -1.2 | keep collecting (1/50) |

## CLOSE  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 143-109 | 56.7 | 49.9 | 6.9 | +15.18 | 6.0 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 13-46-1 | 22.0 | 29.0 | -6.9 | +12.84 | 21.4 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | 381-434-6 | 46.7 | 49.3 | -2.5 | -48.02 | -5.8 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| fd_juice | 59-75 | 44.0 | 49.8 | -5.8 | -26.14 | -19.5 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_price | 6-11-1 | 35.3 | 28.3 | 7.0 | +22.8 | 126.7 |  | keep collecting (17/50) |
| follow_move+pin_value | 13-13 | 50.0 | 49.9 | 0.1 | -1.48 | -5.7 |  | keep collecting (26/50) |

# Pooled (contaminated — mixes fit and forward)

## EARLY  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 195-181 | 51.9 | 49.7 | 2.2 | -12.0 | -3.2 | 0.24 | no edge shown yet |
| pin_price | 24-77-3 | 23.8 | 31.3 | -7.5 | -17.59 | -16.9 | 0.53 | no edge shown yet |
| follow_move | 348-313-10 | 52.6 | 50.2 | 2.5 | +6.04 | 0.9 | -0.05 | no edge shown yet |
| fd_juice | 57-75 | 43.2 | 49.9 | -6.7 | -27.36 | -20.7 | 0.26 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.1 | -20.1 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.2 | 4.2 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 491-418 | 54.0 | 49.7 | 4.3 | +6.48 | 0.7 |  | no edge shown yet |
| pin_price | 51-158-7 | 24.4 | 30.9 | -6.5 | -1.72 | -0.8 |  | no edge shown yet |
| follow_move | 1571-1681-28 | 48.3 | 49.6 | -1.3 | -187.17 | -5.7 |  | DROP: below break-even |
| fd_juice | 254-258 | 49.6 | 50.1 | -0.5 | -46.68 | -9.1 |  | DROP: below break-even |
| follow_move+pin_price | 18-45-3 | 28.6 | 30.6 | -2.0 | +37.35 | 56.6 |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_value | 48-44 | 52.2 | 50.1 | 2.1 | -1.84 | -2.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 491-418 | 54.0 | 4.3 | 0.7 |
| pin_value | close | 1h\|spread | 225-201 | 52.8 | 3.0 | -1.9 |
| pin_value | close | 1h\|total | 266-217 | 55.1 | 5.4 | 3.0 |
| pin_price | close | 1h | 51-158-7 | 24.4 | -6.5 | -0.8 |
| pin_price | close | 1h\|ml | 46-152-7 | 23.2 | -6.6 | -0.3 |
| pin_price | close | 1h\|spread | 5-4 | 55.6 | 5.4 | 9.8 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.3 | -100.0 |
| follow_move | close | 1h | 865-895-28 | 49.1 | -0.2 | -3.0 |
| follow_move | close | 1h\|ml | 339-354-28 | 48.9 | 0.9 | 1.4 |
| follow_move | close | 1h\|spread | 229-213 | 51.8 | 1.7 | -0.2 |
| follow_move | close | 1h\|total | 297-328 | 47.5 | -2.6 | -9.9 |
| follow_move | close | 2h | 706-786 | 47.3 | -2.7 | -9.0 |
| follow_move | close | 2h OT game | 25-30 | 45.5 | -4.5 | -13.2 |
| follow_move | close | 2h no OT | 681-756 | 47.4 | -2.6 | -8.8 |
| follow_move | close | 2h\|spread | 235-247 | 48.8 | -1.4 | -6.3 |
| follow_move | close | 2h\|tt_away | 221-274 | 44.6 | -5.4 | -14.2 |
| follow_move | close | 2h\|tt_home | 250-265 | 48.5 | -1.4 | -6.5 |
| fd_juice | close | 1h | 27-22 | 55.1 | 4.8 | 1.1 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.8 | 4.8 |
| fd_juice | close | 1h\|total | 3-4 | 42.9 | -7.0 | -21.6 |
| fd_juice | close | 2h | 227-236 | 49.0 | -1.0 | -10.2 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.4 | 6.5 |
| fd_juice | close | 2h no OT | 212-225 | 48.5 | -1.5 | -11.2 |
| fd_juice | close | 2h\|spread | 30-27 | 52.6 | 2.6 | -3.3 |
| fd_juice | close | 2h\|tt_away | 100-106 | 48.5 | -1.7 | -11.2 |
| fd_juice | close | 2h\|tt_home | 97-103 | 48.5 | -1.4 | -11.2 |
| follow_move+pin_price | close | 1h | 18-45-3 | 28.6 | -2.0 | 56.6 |
| follow_move+pin_value | close | 1h | 48-44 | 52.2 | 2.1 | -2.0 |
| fd_juice+pin_value | close | 1h | 5-3 | 62.5 | 13.0 | 14.4 |
| follow_move+pin_price | close | 1h\|ml | 16-45-3 | 26.2 | -3.6 | 55.3 |
| follow_move+pin_value | close | 1h\|spread | 17-10 | 63.0 | 12.6 | 17.9 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.3 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.2 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 31-34 | 47.7 | -2.2 | -10.3 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 195-181 | 51.9 | 2.2 | -3.2 |
| pin_value | early | 1h\|spread | 96-73 | 56.8 | 6.9 | 5.8 |
| pin_value | early | 1h\|total | 99-108 | 47.8 | -1.7 | -10.6 |
| pin_price | early | 1h | 24-77-3 | 23.8 | -7.5 | -16.9 |
| pin_price | early | 1h\|ml | 20-75-3 | 21.1 | -9.0 | -19.9 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.6 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.9 | -35.2 |
| follow_move | early | 1h | 214-194-10 | 52.5 | 2.1 | -0.1 |
| follow_move | early | 1h\|ml | 90-84-10 | 51.7 | 1.0 | -2.1 |
| follow_move | early | 1h\|spread | 61-45 | 57.5 | 7.7 | 11.1 |
| follow_move | early | 1h\|total | 63-65 | 49.2 | -1.0 | -6.5 |
| follow_move | early | 2h | 134-119 | 53.0 | 3.1 | 2.5 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.7 | 22.7 |
| follow_move | early | 2h no OT | 127-115 | 52.5 | 2.7 | 1.6 |
| follow_move | early | 2h\|spread | 39-32 | 54.9 | 5.1 | 5.5 |
| follow_move | early | 2h\|tt_away | 44-43 | 50.6 | 0.8 | -1.6 |
| follow_move | early | 2h\|tt_home | 51-44 | 53.7 | 3.7 | 4.1 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.4 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 17.9 | 22.2 |
| fd_juice | early | 2h | 52-71 | 42.3 | -7.7 | -22.4 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 47.7 | 85.1 |
| fd_juice | early | 2h no OT | 49-71 | 40.8 | -9.1 | -25.1 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.4 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 25-31 | 44.6 | -5.2 | -17.4 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.1 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.2 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.2 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.5 | -73.1 |
