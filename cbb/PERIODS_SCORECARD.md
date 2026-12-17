# CBB period scorecard — halves and half team totals

Generated 2026-12-17 01:52 UTC. 3760 graded period markets (476 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2641 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.0% (n=1099)
- **total**: default side won 50.1% (n=745)
- **ml**: default side won 70.7% (n=658)
- **tt_home**: default side won 50.5% (n=622)
- **tt_away**: default side won 52.7% (n=609)
- **2h_tt_ot**: default side won 89.1% (n=55)
- **2h_tt_no_ot**: default side won 49.8% (n=1176)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 104-102 | 50.5 | 50.0 | 0.5 | -12.08 | -5.9 | 0.25 | no edge shown yet |
| pin_price | 13-41-3 | 24.1 | 32.4 | -8.3 | -24.81 | -43.5 | 0.52 | DROP: below break-even |
| follow_move | 192-174-7 | 52.5 | 49.2 | 3.2 | +13.78 | 3.7 | -0.05 | no edge shown yet |
| fd_juice | 35-41 | 46.1 | 50.3 | -4.2 | -11.56 | -15.2 | 0.36 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.9 | -49.9 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 294-257 | 53.4 | 50.0 | 3.4 | -3.54 | -0.6 |  | no edge shown yet |
| pin_price | 31-94-5 | 24.8 | 31.8 | -7.0 | -21.49 | -16.5 |  | DROP: below break-even |
| follow_move | 988-1006-18 | 49.5 | 49.6 | -0.1 | -97.36 | -4.8 |  | DROP: below break-even |
| fd_juice | 160-144 | 52.6 | 50.2 | 2.5 | -11.05 | -3.6 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |
| follow_move+pin_price | 9-29-1 | 23.7 | 31.0 | -7.3 | +5.82 | 14.9 |  | keep collecting (38/50) |
| follow_move+pin_value | 29-28 | 50.9 | 50.3 | 0.6 | -2.69 | -4.7 |  | no edge shown yet |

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
| pin_price | 13-46-1 | 22.0 | 29.0 | -6.9 | +12.84 | 21.4 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | 381-434-6 | 46.7 | 49.3 | -2.5 | -48.02 | -5.8 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| fd_juice | 59-75 | 44.0 | 49.8 | -5.8 | -26.14 | -19.5 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_price | 6-11-1 | 35.3 | 28.3 | 7.0 | +22.8 | 126.7 |  | keep collecting (17/50) |
| follow_move+pin_value | 13-13 | 50.0 | 49.9 | 0.1 | -1.48 | -5.7 |  | keep collecting (26/50) |

# Pooled (contaminated — mixes fit and forward)

## EARLY  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 173-163 | 51.5 | 49.9 | 1.5 | -13.22 | -3.9 | 0.24 | no edge shown yet |
| pin_price | 22-68-3 | 24.4 | 31.1 | -6.7 | -13.95 | -15.0 | 0.52 | DROP: below break-even |
| follow_move | 327-290-10 | 53.0 | 50.1 | 2.9 | +11.73 | 1.9 | -0.04 | no edge shown yet |
| fd_juice | 52-70 | 42.6 | 49.9 | -7.3 | -26.63 | -21.8 | 0.28 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.2 | -20.2 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.3 | 4.0 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 437-366 | 54.4 | 49.9 | 4.5 | +11.63 | 1.4 |  | no edge shown yet |
| pin_price | 44-140-6 | 23.9 | 30.9 | -7.0 | -8.65 | -4.6 |  | DROP: below break-even |
| follow_move | 1369-1440-24 | 48.7 | 49.5 | -0.8 | -145.38 | -5.1 |  | DROP: below break-even |
| fd_juice | 219-219 | 50.0 | 50.1 | -0.1 | -37.2 | -8.5 |  | no edge shown yet |
| follow_move+pin_price | 15-40-2 | 27.3 | 30.2 | -2.9 | +28.62 | 50.2 |  | DROP: below break-even |
| follow_move+pin_value | 42-41 | 50.6 | 50.1 | 0.5 | -4.17 | -5.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 437-366 | 54.4 | 4.5 | 1.4 |
| pin_value | close | 1h\|spread | 200-175 | 53.3 | 3.5 | -1.0 |
| pin_value | close | 1h\|total | 237-191 | 55.4 | 5.4 | 3.6 |
| pin_price | close | 1h | 44-140-6 | 23.9 | -7.0 | -4.6 |
| pin_price | close | 1h\|ml | 39-135-6 | 22.4 | -7.4 | -4.7 |
| pin_price | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 9.8 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.9 | -100.0 |
| follow_move | close | 1h | 750-763-24 | 49.6 | 0.5 | -2.6 |
| follow_move | close | 1h\|ml | 292-305-24 | 48.9 | 1.4 | 0.4 |
| follow_move | close | 1h\|spread | 202-178 | 53.2 | 3.0 | 2.4 |
| follow_move | close | 1h\|total | 256-280 | 47.8 | -2.2 | -9.5 |
| follow_move | close | 2h | 619-677 | 47.8 | -2.3 | -8.2 |
| follow_move | close | 2h OT game | 20-28 | 41.7 | -8.3 | -20.2 |
| follow_move | close | 2h no OT | 599-649 | 48.0 | -2.0 | -7.7 |
| follow_move | close | 2h\|spread | 204-205 | 49.9 | -0.2 | -4.1 |
| follow_move | close | 2h\|tt_away | 197-245 | 44.6 | -5.4 | -14.5 |
| follow_move | close | 2h\|tt_home | 218-227 | 49.0 | -1.0 | -5.7 |
| fd_juice | close | 1h | 25-20 | 55.6 | 5.3 | 1.9 |
| fd_juice | close | 1h\|spread | 22-17 | 56.4 | 6.2 | 3.5 |
| fd_juice | close | 1h\|total | 3-3 | 50.0 | -0.0 | -8.6 |
| fd_juice | close | 2h | 194-199 | 49.4 | -0.7 | -9.7 |
| fd_juice | close | 2h OT game | 9-9 | 50.0 | 0.1 | -7.9 |
| fd_juice | close | 2h no OT | 185-190 | 49.3 | -0.8 | -9.8 |
| fd_juice | close | 2h\|spread | 27-22 | 55.1 | 5.1 | 1.3 |
| fd_juice | close | 2h\|tt_away | 84-83 | 50.3 | -0.0 | -8.1 |
| fd_juice | close | 2h\|tt_home | 83-94 | 46.9 | -3.0 | -14.2 |
| follow_move+pin_price | close | 1h | 15-40-2 | 27.3 | -2.9 | 50.2 |
| follow_move+pin_value | close | 1h | 42-41 | 50.6 | 0.5 | -5.0 |
| fd_juice+pin_value | close | 1h | 5-3 | 62.5 | 13.0 | 14.4 |
| follow_move+pin_price | close | 1h\|ml | 13-40-2 | 24.5 | -4.8 | 48.5 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.3 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.0 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 28-31 | 47.5 | -2.5 | -10.7 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 173-163 | 51.5 | 1.5 | -3.9 |
| pin_value | early | 1h\|spread | 86-67 | 56.2 | 6.3 | 4.7 |
| pin_value | early | 1h\|total | 87-96 | 47.5 | -2.5 | -11.2 |
| pin_price | early | 1h | 22-68-3 | 24.4 | -6.7 | -15.0 |
| pin_price | early | 1h\|ml | 18-66-3 | 21.4 | -8.4 | -18.2 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.7 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -16.6 | -35.2 |
| follow_move | early | 1h | 199-180-10 | 52.5 | 2.3 | 0.5 |
| follow_move | early | 1h\|ml | 84-78-10 | 51.9 | 1.3 | -0.6 |
| follow_move | early | 1h\|spread | 57-40 | 58.8 | 8.9 | 13.3 |
| follow_move | early | 1h\|total | 58-62 | 48.3 | -1.7 | -8.3 |
| follow_move | early | 2h | 128-110 | 53.8 | 3.9 | 4.1 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.0 | 15.3 |
| follow_move | early | 2h no OT | 122-106 | 53.5 | 3.7 | 3.6 |
| follow_move | early | 2h\|spread | 37-29 | 56.1 | 6.2 | 7.8 |
| follow_move | early | 2h\|tt_away | 43-39 | 52.4 | 2.7 | 1.9 |
| follow_move | early | 2h\|tt_home | 48-42 | 53.3 | 3.3 | 3.4 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.0 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 16.6 | 22.2 |
| fd_juice | early | 2h | 47-66 | 41.6 | -8.3 | -23.7 |
| fd_juice | early | 2h OT game | 2-0 | 100.0 | 47.3 | 85.2 |
| fd_juice | early | 2h no OT | 45-66 | 40.5 | -9.4 | -25.7 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 22-33 | 40.0 | -10.0 | -27.5 |
| fd_juice | early | 2h\|tt_home | 23-29 | 44.2 | -5.6 | -18.0 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.2 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.0 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.0 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.7 | -73.1 |
