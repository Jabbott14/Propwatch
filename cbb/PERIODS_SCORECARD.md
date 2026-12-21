# CBB period scorecard — halves and half team totals

Generated 2026-12-21 10:59 UTC. 4222 graded period markets (356 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3103 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.9% (n=1233)
- **total**: default side won 49.1% (n=839)
- **ml**: default side won 70.8% (n=739)
- **tt_home**: default side won 50.7% (n=698)
- **tt_away**: default side won 52.3% (n=682)
- **2h_tt_ot**: default side won 87.9% (n=66)
- **2h_tt_no_ot**: default side won 49.7% (n=1314)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 118-116 | 50.4 | 49.7 | 0.7 | -14.11 | -6.0 | 0.27 | no edge shown yet |
| pin_price | 14-47-3 | 23.0 | 32.6 | -9.6 | -30.15 | -47.1 | 0.55 | DROP: below break-even |
| follow_move | 209-190-7 | 52.4 | 49.3 | 3.0 | +11.44 | 2.8 | -0.06 | no edge shown yet |
| fd_juice | 39-44 | 47.0 | 50.2 | -3.2 | -11.11 | -13.4 | 0.31 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.3 | -49.3 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.8 | 52.2 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 332-303 | 52.3 | 49.7 | 2.6 | -16.58 | -2.6 |  | no edge shown yet |
| pin_price | 36-109-6 | 24.8 | 31.4 | -6.6 | -16.49 | -10.9 |  | DROP: below break-even |
| follow_move | 1152-1190-22 | 49.2 | 49.8 | -0.6 | -116.34 | -4.9 |  | DROP: below break-even |
| fd_juice | 187-174 | 51.8 | 50.2 | 1.6 | -18.21 | -5.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.4 | 13.1 | +1.15 | 14.4 |  | keep collecting (8/50) |
| follow_move+pin_price | 10-33-2 | 23.3 | 30.6 | -7.4 | +10.62 | 23.6 |  | keep collecting (43/50) |
| follow_move+pin_value | 33-31 | 51.6 | 50.2 | 1.4 | -2.13 | -3.3 |  | no edge shown yet |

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
| pin_value | 187-177 | 51.4 | 49.7 | 1.6 | -15.25 | -4.2 | 0.25 | no edge shown yet |
| pin_price | 23-74-3 | 23.7 | 31.4 | -7.7 | -19.29 | -19.3 | 0.54 | DROP: below break-even |
| follow_move | 344-306-10 | 52.9 | 50.1 | 2.8 | +9.39 | 1.4 | -0.05 | no edge shown yet |
| fd_juice | 56-73 | 43.4 | 49.9 | -6.5 | -26.18 | -20.3 | 0.26 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.1 | -20.1 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.2 | 4.1 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 475-412 | 53.6 | 49.8 | 3.8 | -1.4 | -0.2 |  | no edge shown yet |
| pin_price | 49-155-7 | 24.0 | 30.8 | -6.8 | -3.65 | -1.7 |  | DROP: below break-even |
| follow_move | 1533-1624-28 | 48.6 | 49.6 | -1.1 | -164.36 | -5.2 |  | DROP: below break-even |
| fd_juice | 246-249 | 49.7 | 50.1 | -0.4 | -44.36 | -9.0 |  | no edge shown yet |
| follow_move+pin_price | 16-44-3 | 26.7 | 30.0 | -3.3 | +33.42 | 53.0 |  | DROP: below break-even |
| follow_move+pin_value | 46-44 | 51.1 | 50.1 | 1.0 | -3.62 | -4.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 475-412 | 53.6 | 3.8 | -0.2 |
| pin_value | close | 1h\|spread | 215-199 | 51.9 | 2.1 | -3.5 |
| pin_value | close | 1h\|total | 260-213 | 55.0 | 5.2 | 2.8 |
| pin_price | close | 1h | 49-155-7 | 24.0 | -6.8 | -1.7 |
| pin_price | close | 1h\|ml | 44-149-7 | 22.8 | -6.9 | -1.3 |
| pin_price | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 9.8 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -50.9 | -100.0 |
| follow_move | close | 1h | 840-864-28 | 49.3 | 0.0 | -2.5 |
| follow_move | close | 1h\|ml | 330-342-28 | 49.1 | 1.1 | 2.1 |
| follow_move | close | 1h\|spread | 222-205 | 52.0 | 1.9 | 0.1 |
| follow_move | close | 1h\|total | 288-317 | 47.6 | -2.5 | -9.8 |
| follow_move | close | 2h | 693-760 | 47.7 | -2.3 | -8.3 |
| follow_move | close | 2h OT game | 25-30 | 45.5 | -4.4 | -13.2 |
| follow_move | close | 2h no OT | 668-730 | 47.8 | -2.2 | -8.1 |
| follow_move | close | 2h\|spread | 229-235 | 49.4 | -0.7 | -5.1 |
| follow_move | close | 2h\|tt_away | 218-270 | 44.7 | -5.3 | -14.2 |
| follow_move | close | 2h\|tt_home | 246-255 | 49.1 | -0.8 | -5.4 |
| fd_juice | close | 1h | 27-22 | 55.1 | 4.8 | 1.1 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.7 | 4.8 |
| fd_juice | close | 1h\|total | 3-4 | 42.9 | -7.0 | -21.6 |
| fd_juice | close | 2h | 219-227 | 49.1 | -1.0 | -10.1 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.4 | 6.5 |
| fd_juice | close | 2h no OT | 204-216 | 48.6 | -1.5 | -11.1 |
| fd_juice | close | 2h\|spread | 30-25 | 54.5 | 4.5 | 0.3 |
| fd_juice | close | 2h\|tt_away | 94-100 | 48.5 | -1.8 | -11.4 |
| fd_juice | close | 2h\|tt_home | 95-102 | 48.2 | -1.6 | -11.7 |
| follow_move+pin_price | close | 1h | 16-44-3 | 26.7 | -3.3 | 53.0 |
| follow_move+pin_value | close | 1h | 46-44 | 51.1 | 1.0 | -4.0 |
| fd_juice+pin_value | close | 1h | 5-3 | 62.5 | 13.0 | 14.4 |
| follow_move+pin_price | close | 1h\|ml | 14-44-3 | 24.1 | -5.1 | 51.6 |
| follow_move+pin_value | close | 1h\|spread | 16-10 | 61.5 | 11.1 | 15.1 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.4 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 47.9 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 30-34 | 46.9 | -3.1 | -11.8 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 187-177 | 51.4 | 1.6 | -4.2 |
| pin_value | early | 1h\|spread | 93-72 | 56.4 | 6.5 | 4.9 |
| pin_value | early | 1h\|total | 94-105 | 47.2 | -2.4 | -11.7 |
| pin_price | early | 1h | 23-74-3 | 23.7 | -7.7 | -19.3 |
| pin_price | early | 1h\|ml | 19-72-3 | 20.9 | -9.3 | -22.5 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.7 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.6 | -35.2 |
| follow_move | early | 1h | 210-191-10 | 52.4 | 2.1 | -0.2 |
| follow_move | early | 1h\|ml | 89-83-10 | 51.7 | 1.3 | -2.0 |
| follow_move | early | 1h\|spread | 60-44 | 57.7 | 7.8 | 11.3 |
| follow_move | early | 1h\|total | 61-64 | 48.8 | -1.4 | -7.3 |
| follow_move | early | 2h | 134-115 | 53.8 | 4.0 | 4.2 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.7 | 22.7 |
| follow_move | early | 2h no OT | 127-111 | 53.4 | 3.5 | 3.3 |
| follow_move | early | 2h\|spread | 39-30 | 56.5 | 6.7 | 8.6 |
| follow_move | early | 2h\|tt_away | 44-43 | 50.6 | 0.8 | -1.6 |
| follow_move | early | 2h\|tt_home | 51-42 | 54.8 | 4.8 | 6.3 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.3 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 17.6 | 22.2 |
| fd_juice | early | 2h | 51-69 | 42.5 | -7.4 | -22.0 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 47.7 | 85.1 |
| fd_juice | early | 2h no OT | 48-69 | 41.0 | -8.9 | -24.7 |
| fd_juice | early | 2h\|spread | 3-4 | 42.9 | -8.0 | -21.0 |
| fd_juice | early | 2h\|tt_away | 23-34 | 40.4 | -9.6 | -26.6 |
| fd_juice | early | 2h\|tt_home | 25-31 | 44.6 | -5.2 | -17.4 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.1 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.1 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.1 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.1 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.1 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.6 | -73.1 |
