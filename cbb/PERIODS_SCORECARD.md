# CBB period scorecard — halves and half team totals

Generated 2026-11-30 00:35 UTC. 2393 graded period markets (248 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1274 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.8% (n=691)
- **total**: default side won 50.8% (n=474)
- **ml**: default side won 66.6% (n=419)
- **tt_home**: default side won 50.1% (n=395)
- **tt_away**: default side won 52.1% (n=397)
- **2h_tt_ot**: default side won 84.6% (n=39)
- **2h_tt_no_ot**: default side won 49.4% (n=753)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 62-56 | 52.5 | 50.5 | 2.1 | -2.41 | -2.0 | 0.13 | no edge shown yet |
| pin_price | 5-23-2 | 17.9 | 38.3 | -20.5 | -17.52 | -58.4 | 0.71 | keep collecting (28/50) |
| follow_move | 128-88-3 | 59.3 | 49.5 | 9.8 | +44.29 | 20.2 | -0.06 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 18-30 | 37.5 | 50.3 | -12.8 | -15.01 | -31.3 | 0.52 | keep collecting (48/50) |
| follow_move+pin_value | 0-1 | 0.0 | 51.0 | -51.0 | -1.0 | -100.0 | 1.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 142-119 | 54.4 | 50.1 | 4.3 | +3.6 | 1.4 |  | no edge shown yet |
| pin_price | 15-41-2 | 26.8 | 38.8 | -12.0 | +8.27 | 14.3 |  | DROP: below break-even |
| follow_move | 486-488-9 | 49.9 | 49.5 | 0.4 | -11.13 | -1.1 |  | DROP: below break-even |
| fd_juice | 74-69 | 51.7 | 50.3 | 1.4 | -7.82 | -5.5 |  | no edge shown yet |
| fd_juice+pin_value | 1-2 | 33.3 | 47.8 | -14.4 | -1.15 | -38.4 |  | keep collecting (3/50) |
| follow_move+pin_price | 7-16 | 30.4 | 38.0 | -7.6 | +16.86 | 73.3 |  | keep collecting (23/50) |
| follow_move+pin_value | 19-14 | 57.6 | 50.2 | 7.3 | +2.47 | 7.5 |  | keep collecting (33/50) |

# FIT (in-sample — this is the hypothesis)

## EARLY  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 69-61 | 53.1 | 49.9 | 3.1 | -1.14 | -0.9 | 0.22 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 10-27 | 27.0 | 28.9 | -1.8 | +17.16 | 46.4 | 0.59 | keep collecting (37/50) |
| follow_move | 135-116-3 | 53.8 | 51.5 | 2.3 | -2.06 | -0.8 | -0.04 | HYPOTHESIS (in-sample) -- no edge shown yet |
| fd_juice | 17-29 | 37.0 | 50.1 | -13.1 | -15.07 | -32.8 | 0.15 | keep collecting (46/50) |
| follow_move+pin_value | 3-3 | 50.0 | 50.1 | -0.1 | -0.29 | -4.9 | 0.17 | keep collecting (6/50) |
| follow_move+pin_price | 2-0 | 100.0 | 28.3 | 71.7 | +12.2 | 610.0 | 1.05 | keep collecting (2/50) |

## CLOSE  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 143-109 | 56.7 | 49.9 | 6.9 | +15.18 | 6.0 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 14-46-1 | 23.3 | 29.0 | -5.6 | +17.74 | 29.1 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | 381-434-6 | 46.7 | 49.3 | -2.5 | -48.02 | -5.8 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| fd_juice | 59-75 | 44.0 | 49.8 | -5.8 | -26.14 | -19.5 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_price | 7-11-1 | 38.9 | 28.3 | 10.6 | +27.7 | 145.8 |  | keep collecting (18/50) |
| follow_move+pin_value | 13-13 | 50.0 | 49.9 | 0.1 | -1.48 | -5.7 |  | keep collecting (26/50) |

# Pooled (contaminated — mixes fit and forward)

## EARLY  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 131-117 | 52.8 | 50.1 | 2.7 | -3.55 | -1.4 | 0.17 | no edge shown yet |
| pin_price | 15-50-2 | 23.1 | 33.9 | -10.8 | -0.36 | -0.5 | 0.64 | DROP: below break-even |
| follow_move | 263-204-6 | 56.3 | 50.2 | 6.1 | +42.23 | 8.9 | -0.05 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 35-59 | 37.2 | 49.8 | -12.6 | -30.08 | -32.0 | 0.34 | DROP: below break-even |
| follow_move+pin_value | 3-4 | 42.9 | 50.3 | -7.5 | -1.29 | -18.4 | 0.29 | keep collecting (7/50) |
| follow_move+pin_price | 2-0 | 100.0 | 33.4 | 66.6 | +12.2 | 610.0 | 1.05 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 285-228 | 55.6 | 50.0 | 5.6 | +18.77 | 3.7 |  | no edge shown yet |
| pin_price | 29-87-3 | 25.0 | 34.2 | -9.2 | +26.01 | 21.9 |  | DROP: below break-even |
| follow_move | 867-922-15 | 48.5 | 49.4 | -0.9 | -59.15 | -3.3 |  | DROP: below break-even |
| fd_juice | 133-144 | 48.0 | 50.1 | -2.1 | -33.97 | -12.3 |  | no edge shown yet |
| follow_move+pin_price | 14-27-1 | 34.1 | 33.4 | 0.7 | +44.56 | 106.1 |  | keep collecting (41/50) |
| follow_move+pin_value | 32-27 | 54.2 | 50.1 | 4.2 | +0.98 | 1.7 |  | no edge shown yet |
| fd_juice+pin_value | 1-2 | 33.3 | 48.2 | -14.9 | -1.15 | -38.4 |  | keep collecting (3/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 285-228 | 55.6 | 5.6 | 3.7 |
| pin_value | close | 1h\|spread | 126-113 | 52.7 | 3.0 | -1.9 |
| pin_value | close | 1h\|total | 159-115 | 58.0 | 7.8 | 8.5 |
| pin_price | close | 1h | 29-87-3 | 25.0 | -9.2 | 21.9 |
| pin_price | close | 1h\|ml | 28-84-3 | 25.0 | -8.7 | 24.4 |
| pin_price | close | 1h\|spread | 1-2 | 33.3 | -14.4 | -34.0 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.2 | -100.0 |
| follow_move | close | 1h | 492-472-15 | 51.0 | 2.2 | 4.7 |
| follow_move | close | 1h\|ml | 189-188-15 | 50.1 | 3.0 | 14.2 |
| follow_move | close | 1h\|spread | 138-110 | 55.6 | 5.4 | 6.8 |
| follow_move | close | 1h\|total | 165-174 | 48.7 | -1.1 | -7.8 |
| follow_move | close | 2h | 375-450 | 45.5 | -4.5 | -12.8 |
| follow_move | close | 2h OT game | 14-20 | 41.2 | -8.8 | -20.9 |
| follow_move | close | 2h no OT | 361-430 | 45.6 | -4.3 | -12.4 |
| follow_move | close | 2h\|spread | 120-136 | 46.9 | -3.2 | -9.9 |
| follow_move | close | 2h\|tt_away | 127-164 | 43.6 | -6.1 | -16.5 |
| follow_move | close | 2h\|tt_home | 128-150 | 46.0 | -3.9 | -11.5 |
| fd_juice | close | 1h | 14-13 | 51.9 | 1.4 | -4.6 |
| fd_juice | close | 1h\|spread | 13-11 | 54.2 | 3.6 | -0.3 |
| fd_juice | close | 1h\|total | 1-2 | 33.3 | -15.8 | -38.9 |
| fd_juice | close | 2h | 119-131 | 47.6 | -2.5 | -13.1 |
| fd_juice | close | 2h OT game | 5-7 | 41.7 | -8.0 | -23.2 |
| fd_juice | close | 2h no OT | 114-124 | 47.9 | -2.2 | -12.6 |
| fd_juice | close | 2h\|spread | 14-13 | 51.9 | 1.6 | -4.4 |
| fd_juice | close | 2h\|tt_away | 56-50 | 52.8 | 2.6 | -3.8 |
| fd_juice | close | 2h\|tt_home | 49-68 | 41.9 | -8.1 | -23.5 |
| follow_move+pin_price | close | 1h | 14-27-1 | 34.1 | 0.7 | 106.1 |
| follow_move+pin_value | close | 1h | 32-27 | 54.2 | 4.2 | 1.7 |
| fd_juice+pin_value | close | 1h | 1-2 | 33.3 | -14.9 | -38.4 |
| follow_move+pin_price | close | 1h\|ml | 14-27-1 | 34.1 | 0.7 | 106.1 |
| follow_move+pin_value | close | 1h\|spread | 13-9 | 59.1 | 8.7 | 10.4 |
| fd_juice+pin_value | close | 1h\|spread | 1-1 | 50.0 | 2.2 | -7.7 |
| follow_move+pin_value | close | 1h\|total | 19-18 | 51.4 | 1.5 | -3.5 |
| fd_juice+pin_value | close | 1h\|total | 0-1 | 0.0 | -49.2 | -100.0 |
| pin_value | early | 1h | 131-117 | 52.8 | 2.7 | -1.4 |
| pin_value | early | 1h\|spread | 59-54 | 52.2 | 2.4 | -2.7 |
| pin_value | early | 1h\|total | 72-63 | 53.3 | 3.0 | -0.4 |
| pin_price | early | 1h | 15-50-2 | 23.1 | -10.8 | -0.5 |
| pin_price | early | 1h\|ml | 14-49-2 | 22.2 | -11.2 | -0.5 |
| pin_price | early | 1h\|spread | 1-0 | 100.0 | 52.2 | 98.0 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.2 | -100.0 |
| follow_move | early | 1h | 164-121-6 | 57.5 | 7.0 | 11.3 |
| follow_move | early | 1h\|ml | 73-50-6 | 59.3 | 7.9 | 16.1 |
| follow_move | early | 1h\|spread | 48-25 | 65.8 | 16.0 | 26.6 |
| follow_move | early | 1h\|total | 43-46 | 48.3 | -1.5 | -8.3 |
| follow_move | early | 2h | 99-83 | 54.4 | 4.6 | 5.2 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.3 | 15.3 |
| follow_move | early | 2h no OT | 93-79 | 54.1 | 4.3 | 4.6 |
| follow_move | early | 2h\|spread | 29-22 | 56.9 | 7.3 | 9.5 |
| follow_move | early | 2h\|tt_away | 34-28 | 54.8 | 5.1 | 6.3 |
| follow_move | early | 2h\|tt_home | 36-33 | 52.2 | 2.2 | 1.1 |
| fd_juice | early | 1h | 3-3 | 50.0 | 0.5 | -7.9 |
| fd_juice | early | 1h\|spread | 2-2 | 50.0 | 1.1 | -7.7 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.8 | -8.4 |
| fd_juice | early | 2h | 32-56 | 36.4 | -13.5 | -33.6 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 47.9 | 88.5 |
| fd_juice | early | 2h no OT | 31-56 | 35.6 | -14.2 | -35.0 |
| fd_juice | early | 2h\|spread | 1-4 | 20.0 | -31.3 | -63.1 |
| fd_juice | early | 2h\|tt_away | 16-26 | 38.1 | -11.5 | -30.9 |
| fd_juice | early | 2h\|tt_home | 15-26 | 36.6 | -13.4 | -32.9 |
| follow_move+pin_value | early | 1h | 3-4 | 42.9 | -7.5 | -18.4 |
| follow_move+pin_price | early | 1h | 2-0 | 100.0 | 66.6 | 610.0 |
| follow_move+pin_price | early | 1h\|ml | 2-0 | 100.0 | 66.6 | 610.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.9 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-3 | 25.0 | -25.0 | -52.9 |
