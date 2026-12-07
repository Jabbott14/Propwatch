# CBB period scorecard — halves and half team totals

Generated 2026-12-07 00:29 UTC. 2989 graded period markets (290 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1870 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.2% (n=876)
- **total**: default side won 50.3% (n=593)
- **ml**: default side won 68.8% (n=523)
- **tt_home**: default side won 49.7% (n=497)
- **tt_away**: default side won 51.7% (n=480)
- **2h_tt_ot**: default side won 86.4% (n=44)
- **2h_tt_no_ot**: default side won 49.0% (n=933)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-81 | 50.0 | 50.0 | -0.0 | -10.99 | -6.8 | 0.18 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 34.6 | -10.9 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 156-131-4 | 54.4 | 49.2 | 5.2 | +25.02 | 8.6 | -0.01 | no edge shown yet |
| fd_juice | 25-36 | 41.0 | 50.4 | -9.5 | -15.15 | -24.8 | 0.43 | DROP: below break-even |
| follow_move+pin_value | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 32.9 | -32.9 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 218-185 | 54.1 | 50.0 | 4.1 | +3.26 | 0.8 |  | no edge shown yet |
| pin_price | 23-63-2 | 26.7 | 34.7 | -8.0 | -2.33 | -2.7 |  | DROP: below break-even |
| follow_move | 695-713-12 | 49.4 | 49.5 | -0.1 | -55.32 | -3.9 |  | DROP: below break-even |
| fd_juice | 116-97 | 54.5 | 50.2 | 4.3 | -0.78 | -0.4 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 8-22 | 26.7 | 33.6 | -6.9 | +11.84 | 39.5 |  | keep collecting (30/50) |
| follow_move+pin_value | 24-20 | 54.5 | 50.3 | 4.2 | +0.94 | 2.1 |  | keep collecting (44/50) |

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
| pin_value | 150-142 | 51.4 | 50.0 | 1.4 | -12.13 | -4.2 | 0.2 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 32.4 | -8.1 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 291-247-7 | 54.1 | 50.1 | 4.0 | +22.96 | 4.2 | -0.03 | no edge shown yet |
| fd_juice | 42-65 | 39.3 | 50.0 | -10.7 | -30.22 | -28.2 | 0.31 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 31.2 | 18.8 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 361-294 | 55.1 | 49.9 | 5.2 | +18.44 | 2.8 |  | no edge shown yet |
| pin_price | 36-109-3 | 24.8 | 32.6 | -7.8 | +10.51 | 7.1 |  | DROP: below break-even |
| follow_move | 1076-1147-18 | 48.4 | 49.4 | -1.0 | -103.34 | -4.6 |  | DROP: below break-even |
| fd_juice | 175-172 | 50.4 | 50.1 | 0.3 | -26.93 | -7.8 |  | no edge shown yet |
| follow_move+pin_price | 14-33-1 | 29.8 | 31.6 | -1.8 | +34.64 | 72.2 |  | keep collecting (47/50) |
| follow_move+pin_value | 37-33 | 52.9 | 50.1 | 2.7 | -0.55 | -0.8 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 7.9 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 361-294 | 55.1 | 5.2 | 2.8 |
| pin_value | close | 1h\|spread | 164-144 | 53.2 | 3.4 | -1.0 |
| pin_value | close | 1h\|total | 197-150 | 56.8 | 6.7 | 6.2 |
| pin_price | close | 1h | 36-109-3 | 24.8 | -7.8 | 7.1 |
| pin_price | close | 1h\|ml | 33-105-3 | 23.9 | -7.8 | 8.2 |
| pin_price | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -1.0 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.7 | -100.0 |
| follow_move | close | 1h | 598-598-18 | 50.0 | 1.1 | 0.4 |
| follow_move | close | 1h\|ml | 230-242-18 | 48.7 | 1.8 | 5.7 |
| follow_move | close | 1h\|spread | 164-137 | 54.5 | 4.2 | 4.7 |
| follow_move | close | 1h\|total | 204-219 | 48.2 | -1.7 | -8.6 |
| follow_move | close | 2h | 478-549 | 46.5 | -3.5 | -10.6 |
| follow_move | close | 2h OT game | 17-20 | 45.9 | -4.1 | -12.1 |
| follow_move | close | 2h no OT | 461-529 | 46.6 | -3.4 | -10.5 |
| follow_move | close | 2h\|spread | 157-167 | 48.5 | -1.6 | -6.9 |
| follow_move | close | 2h\|tt_away | 152-201 | 43.1 | -6.8 | -17.4 |
| follow_move | close | 2h\|tt_home | 169-181 | 48.3 | -1.8 | -7.1 |
| fd_juice | close | 1h | 21-15 | 58.3 | 8.1 | 7.1 |
| fd_juice | close | 1h\|spread | 18-13 | 58.1 | 7.8 | 6.7 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 154-157 | 49.5 | -0.6 | -9.5 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.9 | -21.3 |
| fd_juice | close | 2h no OT | 148-149 | 49.8 | -0.3 | -8.9 |
| fd_juice | close | 2h\|spread | 20-17 | 54.1 | 3.7 | -0.6 |
| fd_juice | close | 2h\|tt_away | 67-60 | 52.8 | 2.7 | -3.7 |
| fd_juice | close | 2h\|tt_home | 67-80 | 45.6 | -4.5 | -16.7 |
| follow_move+pin_price | close | 1h | 14-33-1 | 29.8 | -1.8 | 72.2 |
| follow_move+pin_value | close | 1h | 37-33 | 52.9 | 2.7 | -0.8 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 7.9 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-33-1 | 28.3 | -2.9 | 71.6 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.9 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.1 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.2 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-23 | 50.0 | 0.1 | -5.9 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 150-142 | 51.4 | 1.4 | -4.2 |
| pin_value | early | 1h\|spread | 72-60 | 54.5 | 4.7 | 1.6 |
| pin_value | early | 1h\|total | 78-82 | 48.8 | -1.3 | -8.9 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -8.1 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -9.2 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 51.8 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.7 | -100.0 |
| follow_move | early | 1h | 178-148-7 | 54.6 | 4.4 | 4.9 |
| follow_move | early | 1h\|ml | 77-64-7 | 54.6 | 3.9 | 5.5 |
| follow_move | early | 1h\|spread | 52-32 | 61.9 | 12.0 | 19.4 |
| follow_move | early | 1h\|total | 49-52 | 48.5 | -1.4 | -7.9 |
| follow_move | early | 2h | 113-99 | 53.3 | 3.4 | 3.1 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.6 | 15.3 |
| follow_move | early | 2h no OT | 107-95 | 53.0 | 3.1 | 2.5 |
| follow_move | early | 2h\|spread | 32-26 | 55.2 | 5.4 | 6.2 |
| follow_move | early | 2h\|tt_away | 38-36 | 51.4 | 1.5 | -0.3 |
| follow_move | early | 2h\|tt_home | 43-37 | 53.8 | 3.7 | 3.9 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.4 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.3 | -8.4 |
| fd_juice | early | 2h | 38-61 | 38.4 | -11.6 | -29.9 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.3 | 88.5 |
| fd_juice | early | 2h no OT | 37-61 | 37.8 | -12.2 | -31.1 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 18-28 | 39.1 | -10.7 | -29.0 |
| fd_juice | early | 2h\|tt_home | 18-29 | 38.3 | -11.8 | -29.6 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 18.8 | 245.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 18.8 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
