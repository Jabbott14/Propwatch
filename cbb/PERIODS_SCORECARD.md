# CBB period scorecard — halves and half team totals

Generated 2026-12-14 05:49 UTC. 3629 graded period markets (320 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2510 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.2% (n=1065)
- **total**: default side won 50.2% (n=719)
- **ml**: default side won 70.6% (n=639)
- **tt_home**: default side won 50.2% (n=598)
- **tt_away**: default side won 52.0% (n=583)
- **2h_tt_ot**: default side won 89.1% (n=55)
- **2h_tt_no_ot**: default side won 49.2% (n=1126)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 98-97 | 50.3 | 50.0 | 0.2 | -12.35 | -6.3 | 0.23 | no edge shown yet |
| pin_price | 13-39-3 | 25.0 | 32.6 | -7.6 | -22.81 | -41.5 | 0.53 | DROP: below break-even |
| follow_move | 184-161-6 | 53.3 | 49.3 | 4.0 | +20.2 | 5.8 | -0.05 | no edge shown yet |
| fd_juice | 33-38 | 46.5 | 50.4 | -3.9 | -10.36 | -14.6 | 0.38 | no edge shown yet |
| follow_move+pin_value | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.9 | -29.9 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 282-250 | 53.0 | 50.0 | 3.0 | -6.73 | -1.3 |  | no edge shown yet |
| pin_price | 31-89-4 | 25.8 | 31.8 | -6.0 | -16.49 | -13.3 |  | DROP: below break-even |
| follow_move | 939-949-16 | 49.7 | 49.6 | 0.1 | -83.07 | -4.4 |  | DROP: below break-even |
| fd_juice | 153-135 | 53.1 | 50.2 | 3.0 | -7.87 | -2.7 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 9-27-1 | 25.0 | 31.2 | -6.2 | +7.82 | 21.1 |  | keep collecting (36/50) |
| follow_move+pin_value | 28-26 | 51.9 | 50.3 | 1.6 | -1.52 | -2.8 |  | no edge shown yet |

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
| follow_move+pin_price | 1-2 | 33.3 | 29.4 | 3.9 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 425-359 | 54.2 | 49.9 | 4.3 | +8.44 | 1.1 |  | no edge shown yet |
| pin_price | 44-135-5 | 24.6 | 30.9 | -6.4 | -3.65 | -2.0 |  | DROP: below break-even |
| follow_move | 1320-1383-22 | 48.8 | 49.5 | -0.6 | -131.09 | -4.8 |  | DROP: below break-even |
| fd_juice | 212-210 | 50.2 | 50.1 | 0.1 | -34.01 | -8.1 |  | no edge shown yet |
| follow_move+pin_price | 15-38-2 | 28.3 | 30.3 | -2.0 | +30.62 | 55.7 |  | DROP: below break-even |
| follow_move+pin_value | 41-39 | 51.2 | 50.1 | 1.1 | -3.01 | -3.8 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 7.9 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 425-359 | 54.2 | 4.3 | 1.1 |
| pin_value | close | 1h\|spread | 194-173 | 52.9 | 3.0 | -1.8 |
| pin_value | close | 1h\|total | 231-186 | 55.4 | 5.3 | 3.6 |
| pin_price | close | 1h | 44-135-5 | 24.6 | -6.4 | -2.0 |
| pin_price | close | 1h\|ml | 39-131-5 | 22.9 | -7.0 | -2.6 |
| pin_price | close | 1h\|spread | 5-3 | 62.5 | 12.0 | 23.5 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.8 | -100.0 |
| follow_move | close | 1h | 731-730-22 | 50.0 | 1.0 | -1.4 |
| follow_move | close | 1h\|ml | 284-294-22 | 49.1 | 1.7 | 1.4 |
| follow_move | close | 1h\|spread | 199-169 | 54.1 | 3.9 | 4.1 |
| follow_move | close | 1h\|total | 248-267 | 48.2 | -1.8 | -8.7 |
| follow_move | close | 2h | 589-653 | 47.4 | -2.6 | -8.9 |
| follow_move | close | 2h OT game | 20-28 | 41.7 | -8.3 | -20.2 |
| follow_move | close | 2h no OT | 569-625 | 47.7 | -2.4 | -8.4 |
| follow_move | close | 2h\|spread | 196-201 | 49.4 | -0.7 | -5.1 |
| follow_move | close | 2h\|tt_away | 186-235 | 44.2 | -5.8 | -15.2 |
| follow_move | close | 2h\|tt_home | 207-217 | 48.8 | -1.2 | -6.1 |
| fd_juice | close | 1h | 23-16 | 59.0 | 8.7 | 8.2 |
| fd_juice | close | 1h\|spread | 20-14 | 58.8 | 8.5 | 8.0 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.0 | 9.7 |
| fd_juice | close | 2h | 189-194 | 49.3 | -0.7 | -9.7 |
| fd_juice | close | 2h OT game | 9-9 | 50.0 | 0.1 | -7.9 |
| fd_juice | close | 2h no OT | 180-185 | 49.3 | -0.8 | -9.8 |
| fd_juice | close | 2h\|spread | 26-21 | 55.3 | 5.3 | 1.7 |
| fd_juice | close | 2h\|tt_away | 82-80 | 50.6 | 0.4 | -7.5 |
| fd_juice | close | 2h\|tt_home | 81-93 | 46.6 | -3.4 | -14.8 |
| follow_move+pin_price | close | 1h | 15-38-2 | 28.3 | -2.0 | 55.7 |
| follow_move+pin_value | close | 1h | 41-39 | 51.2 | 1.1 | -3.8 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 7.9 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-38-2 | 25.5 | -3.9 | 54.1 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.9 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.1 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.2 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 27-29 | 48.2 | -1.8 | -9.2 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 167-158 | 51.4 | 1.4 | -4.2 |
| pin_value | early | 1h\|spread | 82-66 | 55.4 | 5.6 | 3.2 |
| pin_value | early | 1h\|total | 85-92 | 48.0 | -2.1 | -10.3 |
| pin_price | early | 1h | 22-66-3 | 25.0 | -6.3 | -13.1 |
| pin_price | early | 1h\|ml | 18-64-3 | 22.0 | -8.0 | -16.3 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.6 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -16.5 | -35.2 |
| follow_move | early | 1h | 195-172-9 | 53.1 | 2.8 | 1.9 |
| follow_move | early | 1h\|ml | 83-75-9 | 52.5 | 1.8 | 1.1 |
| follow_move | early | 1h\|spread | 56-38 | 59.6 | 9.7 | 14.9 |
| follow_move | early | 1h\|total | 56-59 | 48.7 | -1.3 | -7.6 |
| follow_move | early | 2h | 124-105 | 54.1 | 4.2 | 4.8 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.4 | 15.3 |
| follow_move | early | 2h no OT | 118-101 | 53.9 | 4.0 | 4.3 |
| follow_move | early | 2h\|spread | 35-28 | 55.6 | 5.6 | 6.9 |
| follow_move | early | 2h\|tt_away | 42-38 | 52.5 | 2.7 | 2.1 |
| follow_move | early | 2h\|tt_home | 47-39 | 54.7 | 4.7 | 5.9 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.4 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.2 | -8.4 |
| fd_juice | early | 2h | 46-63 | 42.2 | -7.8 | -22.7 |
| fd_juice | early | 2h OT game | 2-0 | 100.0 | 48.0 | 85.2 |
| fd_juice | early | 2h no OT | 44-63 | 41.1 | -8.9 | -24.8 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 22-30 | 42.3 | -7.7 | -23.3 |
| fd_juice | early | 2h\|tt_home | 22-29 | 43.1 | -6.8 | -20.3 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 3.9 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 3.9 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
