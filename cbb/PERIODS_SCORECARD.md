# CBB period scorecard — halves and half team totals

Generated 2026-11-29 07:47 UTC. 2328 graded period markets (218 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1209 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.1% (n=671)
- **total**: default side won 50.5% (n=461)
- **ml**: default side won 65.8% (n=406)
- **tt_home**: default side won 49.6% (n=387)
- **tt_away**: default side won 51.6% (n=386)
- **2h_tt_ot**: default side won 83.8% (n=37)
- **2h_tt_no_ot**: default side won 48.9% (n=736)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 54-49 | 52.4 | 50.5 | 2.0 | -2.46 | -2.4 | 0.15 | no edge shown yet |
| pin_price | 5-18-2 | 21.7 | 40.2 | -18.4 | -12.52 | -50.1 | 0.82 | keep collecting (23/50) |
| follow_move | 128-88-3 | 59.3 | 49.6 | 9.7 | +44.29 | 20.2 | -0.06 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 18-30 | 37.5 | 50.6 | -13.1 | -15.01 | -31.3 | 0.52 | keep collecting (48/50) |
| follow_move+pin_value | 0-1 | 0.0 | 50.4 | -50.4 | -1.0 | -100.0 | 1.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 130-113 | 53.5 | 50.0 | 3.5 | -0.73 | -0.3 |  | no edge shown yet |
| pin_price | 15-35-2 | 30.0 | 40.5 | -10.5 | +14.27 | 27.4 |  | DROP: below break-even |
| follow_move | 462-462-9 | 50.0 | 49.7 | 0.3 | -4.87 | -0.5 |  | no edge shown yet |
| fd_juice | 71-66 | 51.8 | 50.5 | 1.3 | -7.23 | -5.3 |  | no edge shown yet |
| fd_juice+pin_value | 0-2 | 0.0 | 47.7 | -47.7 | -2.0 | -100.0 |  | keep collecting (2/50) |
| follow_move+pin_price | 7-13 | 35.0 | 39.9 | -4.9 | +19.86 | 99.3 |  | keep collecting (20/50) |
| follow_move+pin_value | 19-13 | 59.4 | 50.4 | 8.9 | +3.47 | 10.8 |  | keep collecting (32/50) |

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
| pin_value | 123-110 | 52.8 | 50.0 | 2.8 | -3.6 | -1.5 | 0.18 | no edge shown yet |
| pin_price | 15-45-2 | 25.0 | 34.7 | -9.7 | +4.64 | 7.5 | 0.68 | DROP: below break-even |
| follow_move | 263-204-6 | 56.3 | 50.2 | 6.1 | +42.23 | 8.9 | -0.05 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 35-59 | 37.2 | 50.0 | -12.7 | -30.08 | -32.0 | 0.34 | DROP: below break-even |
| follow_move+pin_value | 3-4 | 42.9 | 50.4 | -7.6 | -1.29 | -18.4 | 0.29 | keep collecting (7/50) |
| follow_move+pin_price | 2-0 | 100.0 | 34.2 | 65.8 | +12.2 | 610.0 | 1.05 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 273-222 | 55.2 | 49.9 | 5.3 | +14.45 | 2.9 |  | no edge shown yet |
| pin_price | 29-81-3 | 26.4 | 35.0 | -8.6 | +32.01 | 28.3 |  | DROP: below break-even |
| follow_move | 843-896-15 | 48.5 | 49.4 | -1.0 | -52.89 | -3.0 |  | DROP: below break-even |
| fd_juice | 130-141 | 48.0 | 50.2 | -2.3 | -33.37 | -12.3 |  | no edge shown yet |
| follow_move+pin_price | 14-24-1 | 36.8 | 34.2 | 2.6 | +47.56 | 121.9 |  | keep collecting (38/50) |
| follow_move+pin_value | 32-26 | 55.2 | 50.1 | 5.1 | +1.98 | 3.4 |  | no edge shown yet |
| fd_juice+pin_value | 0-2 | 0.0 | 48.3 | -48.3 | -2.0 | -100.0 |  | keep collecting (2/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 273-222 | 55.2 | 5.3 | 2.9 |
| pin_value | close | 1h\|spread | 121-109 | 52.6 | 3.1 | -2.1 |
| pin_value | close | 1h\|total | 152-113 | 57.4 | 7.2 | 7.3 |
| pin_price | close | 1h | 29-81-3 | 26.4 | -8.6 | 28.3 |
| pin_price | close | 1h\|ml | 28-78-3 | 26.4 | -8.1 | 31.2 |
| pin_price | close | 1h\|spread | 1-2 | 33.3 | -13.8 | -34.0 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move | close | 1h | 485-453-15 | 51.7 | 2.7 | 6.4 |
| follow_move | close | 1h\|ml | 185-179-15 | 50.8 | 3.5 | 16.7 |
| follow_move | close | 1h\|spread | 136-107 | 56.0 | 5.6 | 7.4 |
| follow_move | close | 1h\|total | 164-167 | 49.5 | -0.3 | -6.1 |
| follow_move | close | 2h | 358-443 | 44.7 | -5.3 | -14.2 |
| follow_move | close | 2h OT game | 14-18 | 43.8 | -6.1 | -15.9 |
| follow_move | close | 2h no OT | 344-425 | 44.7 | -5.2 | -14.2 |
| follow_move | close | 2h\|spread | 113-133 | 45.9 | -4.1 | -11.7 |
| follow_move | close | 2h\|tt_away | 122-161 | 43.1 | -6.7 | -17.5 |
| follow_move | close | 2h\|tt_home | 123-149 | 45.2 | -4.9 | -13.1 |
| fd_juice | close | 1h | 13-13 | 50.0 | -0.7 | -8.0 |
| fd_juice | close | 1h\|spread | 12-11 | 52.2 | 1.3 | -4.0 |
| fd_juice | close | 1h\|total | 1-2 | 33.3 | -16.1 | -38.9 |
| fd_juice | close | 2h | 117-128 | 47.8 | -2.4 | -12.8 |
| fd_juice | close | 2h OT game | 5-6 | 45.5 | -4.4 | -16.2 |
| fd_juice | close | 2h no OT | 112-122 | 47.9 | -2.3 | -12.6 |
| fd_juice | close | 2h\|spread | 14-13 | 51.9 | 1.5 | -4.4 |
| fd_juice | close | 2h\|tt_away | 55-48 | 53.4 | 3.2 | -2.7 |
| fd_juice | close | 2h\|tt_home | 48-67 | 41.7 | -8.4 | -23.8 |
| follow_move+pin_price | close | 1h | 14-24-1 | 36.8 | 2.6 | 121.9 |
| follow_move+pin_value | close | 1h | 32-26 | 55.2 | 5.1 | 3.4 |
| fd_juice+pin_value | close | 1h | 0-2 | 0.0 | -48.3 | -100.0 |
| follow_move+pin_price | close | 1h\|ml | 14-24-1 | 36.8 | 2.6 | 121.9 |
| follow_move+pin_value | close | 1h\|spread | 13-8 | 61.9 | 11.5 | 15.7 |
| fd_juice+pin_value | close | 1h\|spread | 0-1 | 0.0 | -47.1 | -100.0 |
| follow_move+pin_value | close | 1h\|total | 19-18 | 51.4 | 1.5 | -3.5 |
| fd_juice+pin_value | close | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| pin_value | early | 1h | 123-110 | 52.8 | 2.8 | -1.5 |
| pin_value | early | 1h\|spread | 56-50 | 52.8 | 3.0 | -1.6 |
| pin_value | early | 1h\|total | 67-60 | 52.8 | 2.6 | -1.5 |
| pin_price | early | 1h | 15-45-2 | 25.0 | -9.7 | 7.5 |
| pin_price | early | 1h\|ml | 14-44-2 | 24.1 | -10.1 | 7.8 |
| pin_price | early | 1h\|spread | 1-0 | 100.0 | 52.9 | 98.0 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move | early | 1h | 164-121-6 | 57.5 | 7.1 | 11.3 |
| follow_move | early | 1h\|ml | 73-50-6 | 59.3 | 7.9 | 16.1 |
| follow_move | early | 1h\|spread | 48-25 | 65.8 | 16.0 | 26.6 |
| follow_move | early | 1h\|total | 43-46 | 48.3 | -1.5 | -8.3 |
| follow_move | early | 2h | 99-83 | 54.4 | 4.6 | 5.2 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.6 | 15.3 |
| follow_move | early | 2h no OT | 93-79 | 54.1 | 4.3 | 4.6 |
| follow_move | early | 2h\|spread | 29-22 | 56.9 | 7.4 | 9.5 |
| follow_move | early | 2h\|tt_away | 34-28 | 54.8 | 5.0 | 6.3 |
| follow_move | early | 2h\|tt_home | 36-33 | 52.2 | 2.1 | 1.1 |
| fd_juice | early | 1h | 3-3 | 50.0 | 0.8 | -7.9 |
| fd_juice | early | 1h\|spread | 2-2 | 50.0 | 1.5 | -7.7 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.5 | -8.4 |
| fd_juice | early | 2h | 32-56 | 36.4 | -13.7 | -33.6 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.4 | 88.5 |
| fd_juice | early | 2h no OT | 31-56 | 35.6 | -14.4 | -35.0 |
| fd_juice | early | 2h\|spread | 1-4 | 20.0 | -31.7 | -63.1 |
| fd_juice | early | 2h\|tt_away | 16-26 | 38.1 | -11.6 | -30.9 |
| fd_juice | early | 2h\|tt_home | 15-26 | 36.6 | -13.5 | -32.9 |
| follow_move+pin_value | early | 1h | 3-4 | 42.9 | -7.6 | -18.4 |
| follow_move+pin_price | early | 1h | 2-0 | 100.0 | 65.8 | 610.0 |
| follow_move+pin_price | early | 1h\|ml | 2-0 | 100.0 | 65.8 | 610.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.7 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-3 | 25.0 | -25.0 | -52.9 |
