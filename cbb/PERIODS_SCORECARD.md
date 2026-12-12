# CBB period scorecard — halves and half team totals

Generated 2026-12-12 06:00 UTC. 3404 graded period markets (302 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2285 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.0% (n=995)
- **total**: default side won 50.1% (n=676)
- **ml**: default side won 69.9% (n=594)
- **tt_home**: default side won 48.8% (n=561)
- **tt_away**: default side won 52.0% (n=554)
- **2h_tt_ot**: default side won 88.5% (n=52)
- **2h_tt_no_ot**: default side won 48.5% (n=1063)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-85 | 48.8 | 50.0 | -1.2 | -14.99 | -9.0 | 0.19 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 32.9 | -9.3 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 172-151-6 | 53.3 | 49.0 | 4.2 | +21.26 | 6.5 | -0.04 | no edge shown yet |
| fd_juice | 32-38 | 45.7 | 50.8 | -5.1 | -11.18 | -16.0 | 0.39 | no edge shown yet |
| follow_move+pin_value | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 31.1 | -31.1 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 253-223 | 53.2 | 49.9 | 3.2 | -4.57 | -1.0 |  | no edge shown yet |
| pin_price | 28-75-3 | 27.2 | 33.1 | -6.0 | -7.9 | -7.5 |  | DROP: below break-even |
| follow_move | 850-876-15 | 49.2 | 49.6 | -0.3 | -83.25 | -4.8 |  | DROP: below break-even |
| fd_juice | 138-124 | 52.7 | 50.2 | 2.4 | -9.47 | -3.6 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.1 | 8.1 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 9-24 | 27.3 | 32.3 | -5.1 | +10.82 | 32.8 |  | keep collecting (33/50) |
| follow_move+pin_value | 26-24 | 52.0 | 50.3 | 1.7 | -1.31 | -2.6 |  | no edge shown yet |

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
| pin_value | 150-146 | 50.7 | 50.0 | 0.7 | -16.13 | -5.4 | 0.2 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 31.4 | -7.1 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 307-267-9 | 53.5 | 50.0 | 3.5 | +19.21 | 3.3 | -0.04 | no edge shown yet |
| fd_juice | 49-67 | 42.2 | 50.1 | -7.9 | -26.25 | -22.6 | 0.29 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 30.1 | 19.9 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 396-332 | 54.4 | 49.9 | 4.5 | +10.61 | 1.5 |  | no edge shown yet |
| pin_price | 41-121-4 | 25.3 | 31.8 | -6.4 | +4.94 | 3.0 |  | DROP: below break-even |
| follow_move | 1231-1310-21 | 48.4 | 49.5 | -1.0 | -131.27 | -5.1 |  | DROP: below break-even |
| fd_juice | 197-199 | 49.7 | 50.2 | -0.5 | -35.61 | -9.0 |  | no edge shown yet |
| follow_move+pin_price | 15-35-1 | 30.0 | 31.0 | -1.0 | +33.62 | 65.9 |  | DROP: below break-even |
| follow_move+pin_value | 39-37 | 51.3 | 50.1 | 1.2 | -2.79 | -3.7 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 396-332 | 54.4 | 4.5 | 1.5 |
| pin_value | close | 1h\|spread | 179-160 | 52.8 | 3.0 | -1.9 |
| pin_value | close | 1h\|total | 217-172 | 55.8 | 5.7 | 4.4 |
| pin_price | close | 1h | 41-121-4 | 25.3 | -6.4 | 3.0 |
| pin_price | close | 1h\|ml | 36-117-4 | 23.5 | -7.1 | 2.6 |
| pin_price | close | 1h\|spread | 5-3 | 62.5 | 12.0 | 23.5 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.9 | -100.0 |
| follow_move | close | 1h | 682-688-21 | 49.8 | 0.9 | -1.1 |
| follow_move | close | 1h\|ml | 265-273-21 | 49.3 | 2.1 | 3.8 |
| follow_move | close | 1h\|spread | 187-159 | 54.0 | 3.8 | 4.0 |
| follow_move | close | 1h\|total | 230-256 | 47.3 | -2.6 | -10.3 |
| follow_move | close | 2h | 549-622 | 46.9 | -3.2 | -9.9 |
| follow_move | close | 2h OT game | 18-27 | 40.0 | -10.0 | -23.4 |
| follow_move | close | 2h no OT | 531-595 | 47.2 | -2.9 | -9.4 |
| follow_move | close | 2h\|spread | 183-189 | 49.2 | -0.9 | -5.4 |
| follow_move | close | 2h\|tt_away | 174-228 | 43.3 | -6.7 | -17.0 |
| follow_move | close | 2h\|tt_home | 192-205 | 48.4 | -1.8 | -6.9 |
| fd_juice | close | 1h | 21-15 | 58.3 | 8.1 | 7.1 |
| fd_juice | close | 1h\|spread | 18-13 | 58.1 | 7.7 | 6.7 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.0 | 9.7 |
| fd_juice | close | 2h | 176-184 | 48.9 | -1.3 | -10.6 |
| fd_juice | close | 2h OT game | 7-9 | 43.8 | -6.0 | -19.4 |
| fd_juice | close | 2h no OT | 169-175 | 49.1 | -1.1 | -10.2 |
| fd_juice | close | 2h\|spread | 24-20 | 54.5 | 4.4 | 0.3 |
| fd_juice | close | 2h\|tt_away | 79-73 | 52.0 | 1.8 | -5.1 |
| fd_juice | close | 2h\|tt_home | 73-91 | 44.5 | -5.8 | -18.7 |
| follow_move+pin_price | close | 1h | 15-35-1 | 30.0 | -1.0 | 65.9 |
| follow_move+pin_value | close | 1h | 39-37 | 51.3 | 1.2 | -3.7 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 8.0 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-35-1 | 27.1 | -3.1 | 64.6 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.2 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.0 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 25-27 | 48.1 | -1.9 | -9.5 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 150-146 | 50.7 | 0.7 | -5.4 |
| pin_value | early | 1h\|spread | 72-62 | 53.7 | 3.9 | 0.1 |
| pin_value | early | 1h\|total | 78-84 | 48.1 | -1.9 | -10.1 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -7.1 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -8.2 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 52.0 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.9 | -100.0 |
| follow_move | early | 1h | 185-164-9 | 53.0 | 2.9 | 2.2 |
| follow_move | early | 1h\|ml | 79-71-9 | 52.7 | 2.4 | 2.6 |
| follow_move | early | 1h\|spread | 53-36 | 59.6 | 9.7 | 14.9 |
| follow_move | early | 1h\|total | 53-57 | 48.2 | -1.8 | -8.5 |
| follow_move | early | 2h | 122-103 | 54.2 | 4.3 | 5.0 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.8 | 15.3 |
| follow_move | early | 2h no OT | 116-99 | 54.0 | 4.1 | 4.5 |
| follow_move | early | 2h\|spread | 34-28 | 54.8 | 5.0 | 5.6 |
| follow_move | early | 2h\|tt_away | 41-37 | 52.6 | 2.8 | 2.1 |
| follow_move | early | 2h\|tt_home | 47-38 | 55.3 | 5.3 | 7.1 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.5 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.1 | -8.4 |
| fd_juice | early | 2h | 45-63 | 41.7 | -8.5 | -23.7 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.0 | 88.5 |
| fd_juice | early | 2h no OT | 44-63 | 41.1 | -9.0 | -24.8 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 21-30 | 41.2 | -8.8 | -25.4 |
| fd_juice | early | 2h\|tt_home | 22-29 | 43.1 | -7.2 | -20.3 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 19.9 | 245.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 19.9 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
