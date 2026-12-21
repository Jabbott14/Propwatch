# CBB period scorecard — halves and half team totals

Generated 2026-12-21 00:34 UTC. 4179 graded period markets (392 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3060 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.9% (n=1220)
- **total**: default side won 49.0% (n=831)
- **ml**: default side won 70.5% (n=730)
- **tt_home**: default side won 50.5% (n=691)
- **tt_away**: default side won 52.5% (n=676)
- **2h_tt_ot**: default side won 87.7% (n=65)
- **2h_tt_no_ot**: default side won 49.7% (n=1302)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 118-116 | 50.4 | 49.6 | 0.8 | -14.11 | -6.0 | 0.27 | no edge shown yet |
| pin_price | 14-47-3 | 23.0 | 32.9 | -9.9 | -30.15 | -47.1 | 0.55 | DROP: below break-even |
| follow_move | 202-183-7 | 52.5 | 49.4 | 3.1 | +12.59 | 3.2 | -0.06 | no edge shown yet |
| fd_juice | 37-44 | 45.7 | 50.2 | -4.5 | -12.75 | -15.7 | 0.32 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.2 | -49.2 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.9 | -29.9 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 330-297 | 52.6 | 49.7 | 2.9 | -12.32 | -2.0 |  | no edge shown yet |
| pin_price | 36-106-6 | 25.4 | 31.8 | -6.4 | -13.49 | -9.1 |  | DROP: below break-even |
| follow_move | 1135-1179-22 | 49.0 | 49.8 | -0.7 | -122.73 | -5.3 |  | DROP: below break-even |
| fd_juice | 181-174 | 51.0 | 50.2 | 0.8 | -23.23 | -6.5 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.4 | 13.1 | +1.15 | 14.4 |  | keep collecting (8/50) |
| follow_move+pin_price | 10-33-2 | 23.3 | 30.9 | -7.7 | +10.62 | 23.6 |  | keep collecting (43/50) |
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
| pin_value | 187-177 | 51.4 | 49.7 | 1.7 | -15.25 | -4.2 | 0.25 | no edge shown yet |
| pin_price | 23-74-3 | 23.7 | 31.6 | -7.9 | -19.29 | -19.3 | 0.54 | DROP: below break-even |
| follow_move | 337-299-10 | 53.0 | 50.1 | 2.8 | +10.53 | 1.6 | -0.05 | no edge shown yet |
| fd_juice | 54-73 | 42.5 | 49.9 | -7.4 | -27.82 | -21.9 | 0.26 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.1 | -20.1 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.5 | 3.9 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 473-406 | 53.8 | 49.8 | 4.0 | +2.86 | 0.3 |  | no edge shown yet |
| pin_price | 49-152-7 | 24.4 | 31.0 | -6.6 | -0.65 | -0.3 |  | DROP: below break-even |
| follow_move | 1516-1613-28 | 48.4 | 49.6 | -1.2 | -170.76 | -5.4 |  | DROP: below break-even |
| fd_juice | 240-249 | 49.1 | 50.1 | -1.0 | -49.37 | -10.1 |  | no edge shown yet |
| follow_move+pin_price | 16-44-3 | 26.7 | 30.2 | -3.5 | +33.42 | 53.0 |  | DROP: below break-even |
| follow_move+pin_value | 46-44 | 51.1 | 50.1 | 1.0 | -3.62 | -4.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 473-406 | 53.8 | 4.0 | 0.3 |
| pin_value | close | 1h\|spread | 215-197 | 52.2 | 2.4 | -3.1 |
| pin_value | close | 1h\|total | 258-209 | 55.2 | 5.5 | 3.3 |
| pin_price | close | 1h | 49-152-7 | 24.4 | -6.6 | -0.3 |
| pin_price | close | 1h\|ml | 44-146-7 | 23.2 | -6.7 | 0.2 |
| pin_price | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 9.8 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.0 | -100.0 |
| follow_move | close | 1h | 831-858-28 | 49.2 | -0.1 | -2.8 |
| follow_move | close | 1h\|ml | 327-338-28 | 49.2 | 1.1 | 2.0 |
| follow_move | close | 1h\|spread | 219-203 | 51.9 | 1.8 | -0.0 |
| follow_move | close | 1h\|total | 285-317 | 47.3 | -2.8 | -10.3 |
| follow_move | close | 2h | 685-755 | 47.6 | -2.4 | -8.5 |
| follow_move | close | 2h OT game | 24-30 | 44.4 | -5.4 | -15.2 |
| follow_move | close | 2h no OT | 661-725 | 47.7 | -2.3 | -8.3 |
| follow_move | close | 2h\|spread | 225-234 | 49.0 | -1.1 | -5.8 |
| follow_move | close | 2h\|tt_away | 218-266 | 45.0 | -4.9 | -13.5 |
| follow_move | close | 2h\|tt_home | 242-255 | 48.7 | -1.3 | -6.2 |
| fd_juice | close | 1h | 27-22 | 55.1 | 4.8 | 1.1 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.7 | 4.8 |
| fd_juice | close | 1h\|total | 3-4 | 42.9 | -7.0 | -21.6 |
| fd_juice | close | 2h | 213-227 | 48.4 | -1.7 | -11.3 |
| fd_juice | close | 2h OT game | 14-11 | 56.0 | 5.8 | 3.5 |
| fd_juice | close | 2h no OT | 199-216 | 48.0 | -2.1 | -12.2 |
| fd_juice | close | 2h\|spread | 29-25 | 53.7 | 3.7 | -1.3 |
| fd_juice | close | 2h\|tt_away | 92-100 | 47.9 | -2.4 | -12.4 |
| fd_juice | close | 2h\|tt_home | 92-102 | 47.4 | -2.5 | -13.1 |
| follow_move+pin_price | close | 1h | 16-44-3 | 26.7 | -3.5 | 53.0 |
| follow_move+pin_value | close | 1h | 46-44 | 51.1 | 1.0 | -4.0 |
| fd_juice+pin_value | close | 1h | 5-3 | 62.5 | 13.0 | 14.4 |
| follow_move+pin_price | close | 1h\|ml | 14-44-3 | 24.1 | -5.3 | 51.6 |
| follow_move+pin_value | close | 1h\|spread | 16-10 | 61.5 | 11.0 | 15.1 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.4 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 47.9 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 30-34 | 46.9 | -3.1 | -11.8 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 187-177 | 51.4 | 1.7 | -4.2 |
| pin_value | early | 1h\|spread | 93-72 | 56.4 | 6.5 | 4.9 |
| pin_value | early | 1h\|total | 94-105 | 47.2 | -2.4 | -11.7 |
| pin_price | early | 1h | 23-74-3 | 23.7 | -7.9 | -19.3 |
| pin_price | early | 1h\|ml | 19-72-3 | 20.9 | -9.5 | -22.5 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.7 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.7 | -35.2 |
| follow_move | early | 1h | 205-187-10 | 52.3 | 2.0 | -0.2 |
| follow_move | early | 1h\|ml | 87-81-10 | 51.8 | 1.1 | -1.6 |
| follow_move | early | 1h\|spread | 59-42 | 58.4 | 8.6 | 12.8 |
| follow_move | early | 1h\|total | 59-64 | 48.0 | -2.2 | -8.9 |
| follow_move | early | 2h | 132-112 | 54.1 | 4.3 | 4.7 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.1 | 15.3 |
| follow_move | early | 2h no OT | 126-108 | 53.8 | 4.1 | 4.2 |
| follow_move | early | 2h\|spread | 39-29 | 57.4 | 7.6 | 10.2 |
| follow_move | early | 2h\|tt_away | 44-41 | 51.8 | 2.0 | 0.7 |
| follow_move | early | 2h\|tt_home | 49-42 | 53.8 | 3.9 | 4.4 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.4 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 17.7 | 22.2 |
| fd_juice | early | 2h | 49-69 | 41.5 | -8.4 | -23.7 |
| fd_juice | early | 2h OT game | 2-0 | 100.0 | 47.5 | 85.2 |
| fd_juice | early | 2h no OT | 47-69 | 40.5 | -9.4 | -25.6 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 23-34 | 40.4 | -9.6 | -26.6 |
| fd_juice | early | 2h\|tt_home | 24-31 | 43.6 | -6.2 | -19.2 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.1 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 3.9 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.1 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 3.9 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.1 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.6 | -73.1 |
