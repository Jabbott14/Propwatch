# CBB period scorecard — halves and half team totals

Generated 2026-12-15 23:35 UTC. 3672 graded period markets (344 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2553 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.1% (n=1075)
- **total**: default side won 50.3% (n=727)
- **ml**: default side won 70.5% (n=647)
- **tt_home**: default side won 50.2% (n=606)
- **tt_away**: default side won 52.5% (n=591)
- **2h_tt_ot**: default side won 89.1% (n=55)
- **2h_tt_no_ot**: default side won 49.5% (n=1142)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 98-97 | 50.3 | 50.1 | 0.2 | -12.35 | -6.3 | 0.23 | no edge shown yet |
| pin_price | 13-39-3 | 25.0 | 32.7 | -7.7 | -22.81 | -41.5 | 0.53 | DROP: below break-even |
| follow_move | 184-161-6 | 53.3 | 49.3 | 4.0 | +20.2 | 5.8 | -0.05 | no edge shown yet |
| fd_juice | 33-38 | 46.5 | 50.4 | -4.0 | -10.36 | -14.6 | 0.38 | no edge shown yet |
| follow_move+pin_value | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-2 | 0.0 | 30.1 | -30.1 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 286-250 | 53.4 | 50.0 | 3.4 | -3.41 | -0.6 |  | no edge shown yet |
| pin_price | 31-90-4 | 25.6 | 31.9 | -6.3 | -17.49 | -14.0 |  | DROP: below break-even |
| follow_move | 955-970-17 | 49.6 | 49.6 | 0.0 | -89.24 | -4.6 |  | DROP: below break-even |
| fd_juice | 154-138 | 52.7 | 50.2 | 2.6 | -10.02 | -3.4 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.1 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 9-28-1 | 24.3 | 31.3 | -6.9 | +6.82 | 17.9 |  | keep collecting (37/50) |
| follow_move+pin_value | 29-26 | 52.7 | 50.2 | 2.5 | -0.69 | -1.3 |  | no edge shown yet |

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
| pin_price | 22-66-3 | 25.0 | 31.3 | -6.3 | -11.95 | -13.1 | 0.52 | DROP: below break-even |
| follow_move | 319-277-9 | 53.5 | 50.1 | 3.4 | +18.14 | 3.0 | -0.05 | no edge shown yet |
| fd_juice | 50-67 | 42.7 | 50.0 | -7.2 | -25.43 | -21.7 | 0.29 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.5 | 3.8 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 429-359 | 54.4 | 50.0 | 4.5 | +11.76 | 1.5 |  | no edge shown yet |
| pin_price | 44-136-5 | 24.4 | 31.0 | -6.6 | -4.65 | -2.5 |  | DROP: below break-even |
| follow_move | 1336-1404-23 | 48.8 | 49.5 | -0.7 | -137.26 | -5.0 |  | DROP: below break-even |
| fd_juice | 213-213 | 50.0 | 50.1 | -0.1 | -36.17 | -8.5 |  | no edge shown yet |
| follow_move+pin_price | 15-39-2 | 27.8 | 30.3 | -2.6 | +29.62 | 52.9 |  | DROP: below break-even |
| follow_move+pin_value | 42-39 | 51.9 | 50.1 | 1.7 | -2.17 | -2.7 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 429-359 | 54.4 | 4.5 | 1.5 |
| pin_value | close | 1h\|spread | 196-173 | 53.1 | 3.3 | -1.4 |
| pin_value | close | 1h\|total | 233-186 | 55.6 | 5.5 | 4.0 |
| pin_price | close | 1h | 44-136-5 | 24.4 | -6.6 | -2.5 |
| pin_price | close | 1h\|ml | 39-132-5 | 22.8 | -7.2 | -3.1 |
| pin_price | close | 1h\|spread | 5-3 | 62.5 | 12.0 | 23.5 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.7 | -100.0 |
| follow_move | close | 1h | 737-743-23 | 49.8 | 0.8 | -1.9 |
| follow_move | close | 1h\|ml | 287-299-23 | 49.0 | 1.5 | 1.1 |
| follow_move | close | 1h\|spread | 200-172 | 53.8 | 3.6 | 3.5 |
| follow_move | close | 1h\|total | 250-272 | 47.9 | -2.0 | -9.2 |
| follow_move | close | 2h | 599-661 | 47.5 | -2.5 | -8.6 |
| follow_move | close | 2h OT game | 20-28 | 41.7 | -8.3 | -20.2 |
| follow_move | close | 2h no OT | 579-633 | 47.8 | -2.2 | -8.2 |
| follow_move | close | 2h\|spread | 197-204 | 49.1 | -1.0 | -5.5 |
| follow_move | close | 2h\|tt_away | 190-238 | 44.4 | -5.6 | -14.8 |
| follow_move | close | 2h\|tt_home | 212-219 | 49.2 | -0.8 | -5.4 |
| fd_juice | close | 1h | 23-18 | 56.1 | 5.9 | 2.9 |
| fd_juice | close | 1h\|spread | 20-15 | 57.1 | 6.9 | 4.9 |
| fd_juice | close | 1h\|total | 3-3 | 50.0 | 0.0 | -8.6 |
| fd_juice | close | 2h | 190-195 | 49.4 | -0.7 | -9.7 |
| fd_juice | close | 2h OT game | 9-9 | 50.0 | 0.1 | -7.9 |
| fd_juice | close | 2h no OT | 181-186 | 49.3 | -0.8 | -9.8 |
| fd_juice | close | 2h\|spread | 26-21 | 55.3 | 5.3 | 1.7 |
| fd_juice | close | 2h\|tt_away | 82-81 | 50.3 | 0.1 | -8.1 |
| fd_juice | close | 2h\|tt_home | 82-93 | 46.9 | -3.1 | -14.3 |
| follow_move+pin_price | close | 1h | 15-39-2 | 27.8 | -2.6 | 52.9 |
| follow_move+pin_value | close | 1h | 42-39 | 51.9 | 1.7 | -2.7 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 8.0 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-39-2 | 25.0 | -4.5 | 51.2 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.9 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.1 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.1 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 28-29 | 49.1 | -0.8 | -7.6 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 167-158 | 51.4 | 1.4 | -4.2 |
| pin_value | early | 1h\|spread | 82-66 | 55.4 | 5.6 | 3.2 |
| pin_value | early | 1h\|total | 85-92 | 48.0 | -2.1 | -10.3 |
| pin_price | early | 1h | 22-66-3 | 25.0 | -6.3 | -13.1 |
| pin_price | early | 1h\|ml | 18-64-3 | 22.0 | -8.1 | -16.3 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.6 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -16.3 | -35.2 |
| follow_move | early | 1h | 195-172-9 | 53.1 | 2.9 | 1.9 |
| follow_move | early | 1h\|ml | 83-75-9 | 52.5 | 1.8 | 1.1 |
| follow_move | early | 1h\|spread | 56-38 | 59.6 | 9.7 | 14.9 |
| follow_move | early | 1h\|total | 56-59 | 48.7 | -1.2 | -7.6 |
| follow_move | early | 2h | 124-105 | 54.1 | 4.3 | 4.8 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.2 | 15.3 |
| follow_move | early | 2h no OT | 118-101 | 53.9 | 4.0 | 4.3 |
| follow_move | early | 2h\|spread | 35-28 | 55.6 | 5.6 | 6.9 |
| follow_move | early | 2h\|tt_away | 42-38 | 52.5 | 2.7 | 2.1 |
| follow_move | early | 2h\|tt_home | 47-39 | 54.7 | 4.7 | 5.9 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.4 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.3 | -8.4 |
| fd_juice | early | 2h | 46-63 | 42.2 | -7.8 | -22.7 |
| fd_juice | early | 2h OT game | 2-0 | 100.0 | 47.5 | 85.2 |
| fd_juice | early | 2h no OT | 44-63 | 41.1 | -8.8 | -24.8 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 22-30 | 42.3 | -7.7 | -23.3 |
| fd_juice | early | 2h\|tt_home | 22-29 | 43.1 | -6.8 | -20.3 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 3.8 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.9 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 3.8 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.9 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
