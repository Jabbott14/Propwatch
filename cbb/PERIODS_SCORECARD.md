# CBB period scorecard — halves and half team totals

Generated 2026-12-31 23:48 UTC. 4876 graded period markets (452 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3757 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.3% (n=1421)
- **total**: default side won 49.2% (n=976)
- **ml**: default side won 71.2% (n=847)
- **tt_home**: default side won 50.6% (n=805)
- **tt_away**: default side won 52.3% (n=793)
- **2h_tt_ot**: default side won 88.1% (n=67)
- **2h_tt_no_ot**: default side won 49.8% (n=1531)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 147-135 | 52.1 | 49.8 | 2.4 | -7.77 | -2.8 | 0.25 | no edge shown yet |
| pin_price | 17-57-4 | 23.0 | 31.5 | -8.6 | -30.87 | -39.6 | 0.57 | no edge shown yet |
| follow_move | 233-219-7 | 51.5 | 49.6 | 1.9 | +5.83 | 1.3 | -0.08 | no edge shown yet |
| fd_juice | 42-47 | 47.2 | 50.2 | -3.0 | -11.51 | -12.9 | 0.3 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.4 | -49.4 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 402-363 | 52.5 | 49.8 | 2.8 | -16.04 | -2.1 |  | no edge shown yet |
| pin_price | 47-130-7 | 26.6 | 31.3 | -4.7 | -9.62 | -5.2 |  | no edge shown yet |
| follow_move | 1395-1462-24 | 48.8 | 49.6 | -0.8 | -165.89 | -5.8 |  | DROP: below break-even |
| fd_juice | 223-207 | 51.9 | 50.1 | 1.7 | -21.59 | -5.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.5 | 6.1 | +0.15 | 1.7 |  | keep collecting (9/50) |
| follow_move+pin_price | 15-42-2 | 26.3 | 30.9 | -4.6 | +12.18 | 20.6 |  | no edge shown yet |
| follow_move+pin_value | 42-37 | 53.2 | 50.0 | 3.2 | -0.3 | -0.4 |  | no edge shown yet |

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
| pin_value | 216-196 | 52.4 | 49.8 | 2.6 | -8.91 | -2.2 | 0.24 | no edge shown yet |
| pin_price | 26-84-4 | 23.6 | 30.7 | -7.1 | -20.01 | -17.6 | 0.55 | no edge shown yet |
| follow_move | 368-335-10 | 52.3 | 50.3 | 2.1 | +3.77 | 0.5 | -0.07 | no edge shown yet |
| fd_juice | 59-76 | 43.7 | 49.9 | -6.2 | -26.58 | -19.7 | 0.25 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.1 | -20.1 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 28.8 | 4.5 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 545-472 | 53.6 | 49.8 | 3.8 | -0.86 | -0.1 |  | no edge shown yet |
| pin_price | 60-176-8 | 25.4 | 30.7 | -5.3 | +3.22 | 1.3 |  | no edge shown yet |
| follow_move | 1776-1896-30 | 48.4 | 49.5 | -1.1 | -213.91 | -5.8 |  | DROP: below break-even |
| fd_juice | 282-282 | 50.0 | 50.1 | -0.1 | -47.74 | -8.5 |  | DROP: below break-even |
| follow_move+pin_price | 21-53-3 | 28.4 | 30.3 | -1.9 | +34.98 | 45.4 |  | no edge shown yet |
| follow_move+pin_value | 55-50 | 52.4 | 50.0 | 2.3 | -1.78 | -1.7 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.5 | 6.0 | +0.15 | 1.7 |  | keep collecting (9/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 545-472 | 53.6 | 3.8 | -0.1 |
| pin_value | close | 1h\|spread | 247-228 | 52.0 | 2.2 | -3.4 |
| pin_value | close | 1h\|total | 298-244 | 55.0 | 5.2 | 2.9 |
| pin_price | close | 1h | 60-176-8 | 25.4 | -5.3 | 1.3 |
| pin_price | close | 1h\|ml | 54-169-8 | 24.2 | -5.4 | 1.9 |
| pin_price | close | 1h\|spread | 6-5 | 54.5 | 4.1 | 7.7 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -50.8 | -100.0 |
| follow_move | close | 1h | 967-1017-30 | 48.7 | -0.3 | -4.1 |
| follow_move | close | 1h\|ml | 367-404-30 | 47.6 | 0.2 | -1.7 |
| follow_move | close | 1h\|spread | 255-239 | 51.6 | 1.5 | -0.6 |
| follow_move | close | 1h\|total | 345-374 | 48.0 | -2.1 | -9.1 |
| follow_move | close | 2h | 809-879 | 47.9 | -2.1 | -7.8 |
| follow_move | close | 2h OT game | 26-31 | 45.6 | -4.3 | -12.8 |
| follow_move | close | 2h no OT | 783-848 | 48.0 | -2.0 | -7.6 |
| follow_move | close | 2h\|spread | 263-275 | 48.9 | -1.2 | -6.1 |
| follow_move | close | 2h\|tt_away | 258-309 | 45.5 | -4.5 | -12.6 |
| follow_move | close | 2h\|tt_home | 288-295 | 49.4 | -0.6 | -4.8 |
| fd_juice | close | 1h | 29-23 | 55.8 | 5.5 | 2.3 |
| fd_juice | close | 1h\|spread | 25-18 | 58.1 | 7.8 | 6.7 |
| fd_juice | close | 1h\|total | 4-5 | 44.4 | -5.3 | -18.8 |
| fd_juice | close | 2h | 253-259 | 49.4 | -0.6 | -9.6 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.4 | 6.5 |
| fd_juice | close | 2h no OT | 238-248 | 49.0 | -1.1 | -10.4 |
| fd_juice | close | 2h\|spread | 35-29 | 54.7 | 4.5 | 0.5 |
| fd_juice | close | 2h\|tt_away | 110-116 | 48.7 | -1.5 | -11.0 |
| fd_juice | close | 2h\|tt_home | 108-114 | 48.6 | -1.3 | -11.0 |
| follow_move+pin_price | close | 1h | 21-53-3 | 28.4 | -1.9 | 45.4 |
| follow_move+pin_value | close | 1h | 55-50 | 52.4 | 2.3 | -1.7 |
| fd_juice+pin_value | close | 1h | 5-4 | 55.6 | 6.0 | 1.7 |
| follow_move+pin_price | close | 1h\|ml | 19-52-3 | 26.8 | -2.6 | 46.0 |
| follow_move+pin_value | close | 1h\|spread | 18-11 | 62.1 | 11.7 | 16.3 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.2 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-1 | 66.7 | 14.9 | 32.0 |
| follow_move+pin_value | close | 1h\|total | 37-39 | 48.7 | -1.2 | -8.6 |
| fd_juice+pin_value | close | 1h\|total | 1-2 | 33.3 | -16.4 | -38.9 |
| pin_value | early | 1h | 216-196 | 52.4 | 2.6 | -2.2 |
| pin_value | early | 1h\|spread | 105-81 | 56.5 | 6.5 | 5.1 |
| pin_value | early | 1h\|total | 111-115 | 49.1 | -0.6 | -8.1 |
| pin_price | early | 1h | 26-84-4 | 23.6 | -7.1 | -17.6 |
| pin_price | early | 1h\|ml | 22-82-4 | 21.2 | -8.5 | -20.3 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.6 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.5 | -35.2 |
| follow_move | early | 1h | 224-207-10 | 52.0 | 1.5 | -0.7 |
| follow_move | early | 1h\|ml | 96-89-10 | 51.9 | 0.9 | -1.2 |
| follow_move | early | 1h\|spread | 63-48 | 56.8 | 6.8 | 9.6 |
| follow_move | early | 1h\|total | 65-70 | 48.1 | -2.0 | -8.5 |
| follow_move | early | 2h | 144-128 | 52.9 | 3.0 | 2.6 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.8 | 22.7 |
| follow_move | early | 2h no OT | 137-124 | 52.5 | 2.6 | 1.7 |
| follow_move | early | 2h\|spread | 41-34 | 54.7 | 4.8 | 5.2 |
| follow_move | early | 2h\|tt_away | 51-46 | 52.6 | 2.7 | 2.3 |
| follow_move | early | 2h\|tt_home | 52-48 | 52.0 | 2.0 | 0.9 |
| fd_juice | early | 1h | 6-4 | 60.0 | 10.7 | 10.3 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 3-1 | 75.0 | 25.8 | 37.5 |
| fd_juice | early | 2h | 53-72 | 42.4 | -7.6 | -22.1 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 47.9 | 85.1 |
| fd_juice | early | 2h no OT | 50-72 | 41.0 | -8.9 | -24.7 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.4 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 26-32 | 44.8 | -5.0 | -16.9 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.1 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.5 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.7 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.5 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.7 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.6 | -73.1 |
