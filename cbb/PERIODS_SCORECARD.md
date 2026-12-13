# CBB period scorecard — halves and half team totals

Generated 2026-12-13 13:42 UTC. 3573 graded period markets (314 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2454 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.0% (n=1049)
- **total**: default side won 50.5% (n=707)
- **ml**: default side won 70.1% (n=629)
- **tt_home**: default side won 49.7% (n=590)
- **tt_away**: default side won 52.0% (n=573)
- **2h_tt_ot**: default side won 89.1% (n=55)
- **2h_tt_no_ot**: default side won 48.9% (n=1108)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 98-97 | 50.3 | 50.1 | 0.1 | -12.35 | -6.3 | 0.23 | no edge shown yet |
| pin_price | 13-39-3 | 25.0 | 33.2 | -8.2 | -22.81 | -41.5 | 0.53 | DROP: below break-even |
| follow_move | 184-161-6 | 53.3 | 49.3 | 4.0 | +20.2 | 5.8 | -0.05 | no edge shown yet |
| fd_juice | 33-38 | 46.5 | 50.6 | -4.1 | -10.36 | -14.6 | 0.38 | no edge shown yet |
| follow_move+pin_value | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-2 | 0.0 | 30.6 | -30.6 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 274-249 | 52.4 | 50.0 | 2.4 | -12.58 | -2.4 |  | no edge shown yet |
| pin_price | 31-87-4 | 26.3 | 32.5 | -6.2 | -14.49 | -11.9 |  | DROP: below break-even |
| follow_move | 911-933-16 | 49.4 | 49.6 | -0.2 | -89.83 | -4.8 |  | DROP: below break-even |
| fd_juice | 150-134 | 52.8 | 50.2 | 2.6 | -9.34 | -3.3 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.1 | 8.1 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 9-26-1 | 25.7 | 31.9 | -6.1 | +8.82 | 24.5 |  | keep collecting (35/50) |
| follow_move+pin_value | 28-26 | 51.9 | 50.2 | 1.6 | -1.52 | -2.8 |  | no edge shown yet |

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
| pin_value | 167-158 | 51.4 | 50.0 | 1.4 | -13.49 | -4.2 | 0.22 | no edge shown yet |
| pin_price | 22-66-3 | 25.0 | 31.7 | -6.7 | -11.95 | -13.1 | 0.52 | DROP: below break-even |
| follow_move | 319-277-9 | 53.5 | 50.1 | 3.4 | +18.14 | 3.0 | -0.05 | no edge shown yet |
| fd_juice | 50-67 | 42.7 | 50.1 | -7.3 | -25.43 | -21.7 | 0.29 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.9 | 3.4 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 417-358 | 53.8 | 50.0 | 3.8 | +2.59 | 0.3 |  | no edge shown yet |
| pin_price | 44-133-5 | 24.9 | 31.4 | -6.5 | -1.65 | -0.9 |  | DROP: below break-even |
| follow_move | 1292-1367-22 | 48.6 | 49.5 | -0.9 | -137.85 | -5.1 |  | DROP: below break-even |
| fd_juice | 209-209 | 50.0 | 50.1 | -0.1 | -35.49 | -8.5 |  | no edge shown yet |
| follow_move+pin_price | 15-37-2 | 28.8 | 30.7 | -1.9 | +31.62 | 58.6 |  | DROP: below break-even |
| follow_move+pin_value | 41-39 | 51.2 | 50.1 | 1.1 | -3.01 | -3.8 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 417-358 | 53.8 | 3.8 | 0.3 |
| pin_value | close | 1h\|spread | 191-172 | 52.6 | 2.8 | -2.2 |
| pin_value | close | 1h\|total | 226-186 | 54.9 | 4.7 | 2.6 |
| pin_price | close | 1h | 44-133-5 | 24.9 | -6.5 | -0.9 |
| pin_price | close | 1h\|ml | 39-129-5 | 23.2 | -7.2 | -1.5 |
| pin_price | close | 1h\|spread | 5-3 | 62.5 | 12.0 | 23.5 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move | close | 1h | 719-721-22 | 49.9 | 0.9 | -1.4 |
| follow_move | close | 1h\|ml | 279-290-22 | 49.0 | 1.6 | 1.8 |
| follow_move | close | 1h\|spread | 197-167 | 54.1 | 3.9 | 4.2 |
| follow_move | close | 1h\|total | 243-264 | 47.9 | -2.0 | -9.2 |
| follow_move | close | 2h | 573-646 | 47.0 | -3.0 | -9.6 |
| follow_move | close | 2h OT game | 20-28 | 41.7 | -8.2 | -20.2 |
| follow_move | close | 2h no OT | 553-618 | 47.2 | -2.8 | -9.2 |
| follow_move | close | 2h\|spread | 190-200 | 48.7 | -1.4 | -6.3 |
| follow_move | close | 2h\|tt_away | 180-232 | 43.7 | -6.3 | -16.2 |
| follow_move | close | 2h\|tt_home | 203-214 | 48.7 | -1.3 | -6.3 |
| fd_juice | close | 1h | 21-16 | 56.8 | 6.5 | 4.2 |
| fd_juice | close | 1h\|spread | 18-14 | 56.2 | 5.9 | 3.3 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 188-193 | 49.3 | -0.8 | -9.7 |
| fd_juice | close | 2h OT game | 9-9 | 50.0 | 0.1 | -7.9 |
| fd_juice | close | 2h no OT | 179-184 | 49.3 | -0.8 | -9.8 |
| fd_juice | close | 2h\|spread | 26-21 | 55.3 | 5.3 | 1.7 |
| fd_juice | close | 2h\|tt_away | 81-80 | 50.3 | 0.1 | -8.1 |
| fd_juice | close | 2h\|tt_home | 81-92 | 46.8 | -3.3 | -14.3 |
| follow_move+pin_price | close | 1h | 15-37-2 | 28.8 | -1.9 | 58.6 |
| follow_move+pin_value | close | 1h | 41-39 | 51.2 | 1.1 | -3.8 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 8.0 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-37-2 | 26.0 | -3.9 | 57.0 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.2 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.0 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 27-29 | 48.2 | -1.7 | -9.2 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 167-158 | 51.4 | 1.4 | -4.2 |
| pin_value | early | 1h\|spread | 82-66 | 55.4 | 5.6 | 3.2 |
| pin_value | early | 1h\|total | 85-92 | 48.0 | -2.2 | -10.3 |
| pin_price | early | 1h | 22-66-3 | 25.0 | -6.7 | -13.1 |
| pin_price | early | 1h\|ml | 18-64-3 | 22.0 | -8.4 | -16.3 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.7 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -16.2 | -35.2 |
| follow_move | early | 1h | 195-172-9 | 53.1 | 2.9 | 1.9 |
| follow_move | early | 1h\|ml | 83-75-9 | 52.5 | 1.8 | 1.1 |
| follow_move | early | 1h\|spread | 56-38 | 59.6 | 9.7 | 14.9 |
| follow_move | early | 1h\|total | 56-59 | 48.7 | -1.2 | -7.6 |
| follow_move | early | 2h | 124-105 | 54.1 | 4.2 | 4.8 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.5 | 15.3 |
| follow_move | early | 2h no OT | 118-101 | 53.9 | 4.0 | 4.3 |
| follow_move | early | 2h\|spread | 35-28 | 55.6 | 5.6 | 6.9 |
| follow_move | early | 2h\|tt_away | 42-38 | 52.5 | 2.7 | 2.1 |
| follow_move | early | 2h\|tt_home | 47-39 | 54.7 | 4.6 | 5.9 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.4 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.5 | -8.4 |
| fd_juice | early | 2h | 46-63 | 42.2 | -7.9 | -22.7 |
| fd_juice | early | 2h OT game | 2-0 | 100.0 | 48.0 | 85.2 |
| fd_juice | early | 2h no OT | 44-63 | 41.1 | -8.9 | -24.8 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 22-30 | 42.3 | -7.7 | -23.3 |
| fd_juice | early | 2h\|tt_home | 22-29 | 43.1 | -7.0 | -20.3 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 3.4 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 3.4 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
