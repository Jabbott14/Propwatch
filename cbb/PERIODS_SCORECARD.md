# CBB period scorecard — halves and half team totals

Generated 2026-12-20 12:44 UTC. 4103 graded period markets (350 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2984 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.8% (n=1197)
- **total**: default side won 49.0% (n=818)
- **ml**: default side won 70.8% (n=715)
- **tt_home**: default side won 50.8% (n=677)
- **tt_away**: default side won 52.5% (n=665)
- **2h_tt_ot**: default side won 87.5% (n=64)
- **2h_tt_no_ot**: default side won 49.8% (n=1278)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 116-111 | 51.1 | 49.7 | 1.4 | -10.81 | -4.8 | 0.27 | no edge shown yet |
| pin_price | 14-46-3 | 23.3 | 32.7 | -9.3 | -29.15 | -46.3 | 0.57 | DROP: below break-even |
| follow_move | 198-175-7 | 53.1 | 49.4 | 3.6 | +16.8 | 4.4 | -0.06 | no edge shown yet |
| fd_juice | 37-42 | 46.8 | 50.2 | -3.3 | -10.75 | -13.6 | 0.33 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.2 | -49.2 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.5 | 52.5 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 328-289 | 53.2 | 49.7 | 3.4 | -6.02 | -1.0 |  | no edge shown yet |
| pin_price | 35-105-6 | 25.0 | 31.5 | -6.5 | -17.39 | -11.9 |  | DROP: below break-even |
| follow_move | 1109-1150-22 | 49.1 | 49.8 | -0.7 | -115.69 | -5.1 |  | DROP: below break-even |
| fd_juice | 179-163 | 52.3 | 50.2 | 2.2 | -13.92 | -4.1 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.4 | 13.1 | +1.15 | 14.4 |  | keep collecting (8/50) |
| follow_move+pin_price | 10-33-2 | 23.3 | 30.7 | -7.4 | +10.62 | 23.6 |  | keep collecting (43/50) |
| follow_move+pin_value | 32-30 | 51.6 | 50.3 | 1.4 | -2.02 | -3.3 |  | no edge shown yet |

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
| pin_value | 185-172 | 51.8 | 49.7 | 2.1 | -11.96 | -3.3 | 0.25 | no edge shown yet |
| pin_price | 23-73-3 | 24.0 | 31.4 | -7.4 | -18.29 | -18.5 | 0.55 | DROP: below break-even |
| follow_move | 333-291-10 | 53.4 | 50.2 | 3.2 | +14.75 | 2.3 | -0.05 | no edge shown yet |
| fd_juice | 54-71 | 43.2 | 49.9 | -6.7 | -25.82 | -20.7 | 0.26 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.1 | -20.1 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.2 | 4.1 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.8 | 52.2 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 471-398 | 54.2 | 49.8 | 4.4 | +9.15 | 1.1 |  | no edge shown yet |
| pin_price | 48-151-7 | 24.1 | 30.8 | -6.7 | -4.55 | -2.2 |  | DROP: below break-even |
| follow_move | 1490-1584-28 | 48.5 | 49.6 | -1.1 | -163.72 | -5.3 |  | DROP: below break-even |
| fd_juice | 238-238 | 50.0 | 50.1 | -0.1 | -40.06 | -8.4 |  | no edge shown yet |
| follow_move+pin_price | 16-44-3 | 26.7 | 30.0 | -3.3 | +33.42 | 53.0 |  | DROP: below break-even |
| follow_move+pin_value | 45-43 | 51.1 | 50.2 | 1.0 | -3.5 | -4.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.4 | 13.1 | +1.15 | 14.4 |  | keep collecting (8/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 471-398 | 54.2 | 4.4 | 1.1 |
| pin_value | close | 1h\|spread | 214-193 | 52.6 | 2.8 | -2.3 |
| pin_value | close | 1h\|total | 257-205 | 55.6 | 5.9 | 4.0 |
| pin_price | close | 1h | 48-151-7 | 24.1 | -6.7 | -2.2 |
| pin_price | close | 1h\|ml | 43-145-7 | 22.9 | -6.8 | -1.8 |
| pin_price | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 9.8 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.0 | -100.0 |
| follow_move | close | 1h | 818-837-28 | 49.4 | 0.1 | -2.2 |
| follow_move | close | 1h\|ml | 321-329-28 | 49.4 | 1.4 | 2.8 |
| follow_move | close | 1h\|spread | 216-197 | 52.3 | 2.1 | 0.7 |
| follow_move | close | 1h\|total | 281-311 | 47.5 | -2.7 | -10.0 |
| follow_move | close | 2h | 672-747 | 47.4 | -2.6 | -8.9 |
| follow_move | close | 2h OT game | 23-29 | 44.2 | -5.7 | -15.4 |
| follow_move | close | 2h no OT | 649-718 | 47.5 | -2.5 | -8.7 |
| follow_move | close | 2h\|spread | 220-232 | 48.7 | -1.4 | -6.4 |
| follow_move | close | 2h\|tt_away | 217-261 | 45.4 | -4.6 | -12.8 |
| follow_move | close | 2h\|tt_home | 235-254 | 48.1 | -1.9 | -7.4 |
| fd_juice | close | 1h | 27-21 | 56.2 | 5.9 | 3.2 |
| fd_juice | close | 1h\|spread | 24-17 | 58.5 | 8.2 | 7.4 |
| fd_juice | close | 1h\|total | 3-4 | 42.9 | -7.0 | -21.6 |
| fd_juice | close | 2h | 211-217 | 49.3 | -0.8 | -9.7 |
| fd_juice | close | 2h OT game | 14-11 | 56.0 | 5.8 | 3.5 |
| fd_juice | close | 2h no OT | 197-206 | 48.9 | -1.2 | -10.5 |
| fd_juice | close | 2h\|spread | 29-24 | 54.7 | 4.8 | 0.6 |
| fd_juice | close | 2h\|tt_away | 92-95 | 49.2 | -1.1 | -10.0 |
| fd_juice | close | 2h\|tt_home | 90-98 | 47.9 | -2.0 | -12.3 |
| follow_move+pin_price | close | 1h | 16-44-3 | 26.7 | -3.3 | 53.0 |
| follow_move+pin_value | close | 1h | 45-43 | 51.1 | 1.0 | -4.0 |
| fd_juice+pin_value | close | 1h | 5-3 | 62.5 | 13.1 | 14.4 |
| follow_move+pin_price | close | 1h\|ml | 14-44-3 | 24.1 | -5.1 | 51.6 |
| follow_move+pin_value | close | 1h\|spread | 16-10 | 61.5 | 11.0 | 15.1 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.4 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 47.8 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 29-33 | 46.8 | -3.2 | -12.0 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 185-172 | 51.8 | 2.1 | -3.3 |
| pin_value | early | 1h\|spread | 92-69 | 57.1 | 7.3 | 6.4 |
| pin_value | early | 1h\|total | 93-103 | 47.4 | -2.2 | -11.3 |
| pin_price | early | 1h | 23-73-3 | 24.0 | -7.4 | -18.5 |
| pin_price | early | 1h\|ml | 19-71-3 | 21.1 | -9.0 | -21.7 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.7 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.6 | -35.2 |
| follow_move | early | 1h | 204-180-10 | 53.1 | 2.7 | 1.3 |
| follow_move | early | 1h\|ml | 87-78-10 | 52.7 | 1.8 | 0.1 |
| follow_move | early | 1h\|spread | 58-40 | 59.2 | 9.4 | 14.2 |
| follow_move | early | 1h\|total | 59-62 | 48.8 | -1.4 | -7.4 |
| follow_move | early | 2h | 129-111 | 53.8 | 3.9 | 4.0 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.0 | 15.3 |
| follow_move | early | 2h no OT | 123-107 | 53.5 | 3.7 | 3.5 |
| follow_move | early | 2h\|spread | 38-29 | 56.7 | 6.9 | 9.1 |
| follow_move | early | 2h\|tt_away | 43-40 | 51.8 | 2.1 | 0.7 |
| follow_move | early | 2h\|tt_home | 48-42 | 53.3 | 3.4 | 3.4 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.4 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 17.6 | 22.2 |
| fd_juice | early | 2h | 49-67 | 42.2 | -7.7 | -22.4 |
| fd_juice | early | 2h OT game | 2-0 | 100.0 | 47.5 | 85.2 |
| fd_juice | early | 2h no OT | 47-67 | 41.2 | -8.7 | -24.3 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 23-33 | 41.1 | -8.9 | -25.3 |
| fd_juice | early | 2h\|tt_home | 24-30 | 44.4 | -5.3 | -17.7 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.1 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.1 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.2 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.1 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.9 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.2 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.6 | -73.1 |
