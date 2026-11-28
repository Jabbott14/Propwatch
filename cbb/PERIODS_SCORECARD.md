# CBB period scorecard — halves and half team totals

Generated 2026-11-28 23:50 UTC. 2283 graded period markets (260 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1164 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.5% (n=657)
- **total**: default side won 50.1% (n=453)
- **ml**: default side won 65.9% (n=399)
- **tt_home**: default side won 50.1% (n=381)
- **tt_away**: default side won 51.3% (n=376)
- **2h_tt_ot**: default side won 83.3% (n=36)
- **2h_tt_no_ot**: default side won 49.1% (n=721)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 53-48 | 52.5 | 50.2 | 2.2 | -2.29 | -2.3 | 0.14 | no edge shown yet |
| pin_price | 5-18-2 | 21.7 | 40.1 | -18.4 | -12.52 | -50.1 | 0.82 | keep collecting (23/50) |
| follow_move | 127-85-3 | 59.9 | 49.7 | 10.2 | +46.32 | 21.5 | -0.06 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 18-30 | 37.5 | 50.3 | -12.8 | -15.01 | -31.3 | 0.52 | keep collecting (48/50) |
| follow_move+pin_value | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 1.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 127-110 | 53.6 | 49.8 | 3.7 | -0.31 | -0.1 |  | no edge shown yet |
| pin_price | 15-34-2 | 30.6 | 40.5 | -9.9 | +15.27 | 29.9 |  | keep collecting (49/50) |
| follow_move | 446-441-9 | 50.3 | 49.7 | 0.6 | +1.73 | 0.2 |  | no edge shown yet |
| fd_juice | 69-65 | 51.5 | 50.4 | 1.1 | -7.99 | -6.0 |  | no edge shown yet |
| fd_juice+pin_value | 0-2 | 0.0 | 48.5 | -48.5 | -2.0 | -100.0 |  | keep collecting (2/50) |
| follow_move+pin_price | 7-12 | 36.8 | 39.8 | -3.0 | +20.86 | 109.8 |  | keep collecting (19/50) |
| follow_move+pin_value | 19-13 | 59.4 | 50.5 | 8.9 | +3.47 | 10.8 |  | keep collecting (32/50) |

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
| pin_value | 122-109 | 52.8 | 50.0 | 2.8 | -3.43 | -1.5 | 0.18 | no edge shown yet |
| pin_price | 15-45-2 | 25.0 | 34.6 | -9.6 | +4.64 | 7.5 | 0.68 | DROP: below break-even |
| follow_move | 262-201-6 | 56.6 | 50.3 | 6.3 | +44.27 | 9.4 | -0.05 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 35-59 | 37.2 | 49.9 | -12.7 | -30.08 | -32.0 | 0.34 | DROP: below break-even |
| follow_move+pin_value | 3-4 | 42.9 | 50.4 | -7.5 | -1.29 | -18.4 | 0.29 | keep collecting (7/50) |
| follow_move+pin_price | 2-0 | 100.0 | 34.1 | 65.9 | +12.2 | 610.0 | 1.05 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 270-219 | 55.2 | 49.8 | 5.4 | +14.86 | 3.0 |  | no edge shown yet |
| pin_price | 29-80-3 | 26.6 | 34.9 | -8.3 | +33.01 | 29.5 |  | DROP: below break-even |
| follow_move | 827-875-15 | 48.6 | 49.4 | -0.9 | -46.29 | -2.7 |  | DROP: below break-even |
| fd_juice | 128-140 | 47.8 | 50.1 | -2.4 | -34.14 | -12.7 |  | DROP: below break-even |
| follow_move+pin_price | 14-23-1 | 37.8 | 34.1 | 3.8 | +48.56 | 127.8 |  | keep collecting (37/50) |
| follow_move+pin_value | 32-26 | 55.2 | 50.1 | 5.1 | +1.98 | 3.4 |  | no edge shown yet |
| fd_juice+pin_value | 0-2 | 0.0 | 48.7 | -48.7 | -2.0 | -100.0 |  | keep collecting (2/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 270-219 | 55.2 | 5.4 | 3.0 |
| pin_value | close | 1h\|spread | 121-107 | 53.1 | 3.5 | -1.2 |
| pin_value | close | 1h\|total | 149-112 | 57.1 | 7.1 | 6.8 |
| pin_price | close | 1h | 29-80-3 | 26.6 | -8.3 | 29.5 |
| pin_price | close | 1h\|ml | 28-77-3 | 26.7 | -7.7 | 32.4 |
| pin_price | close | 1h\|spread | 1-2 | 33.3 | -14.2 | -34.0 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.9 | -100.0 |
| follow_move | close | 1h | 482-440-15 | 52.3 | 3.3 | 7.7 |
| follow_move | close | 1h\|ml | 183-174-15 | 51.3 | 4.0 | 18.0 |
| follow_move | close | 1h\|spread | 135-104 | 56.5 | 6.2 | 8.4 |
| follow_move | close | 1h\|total | 164-162 | 50.3 | 0.3 | -4.7 |
| follow_move | close | 2h | 345-435 | 44.2 | -5.7 | -15.1 |
| follow_move | close | 2h OT game | 14-16 | 46.7 | -3.4 | -10.3 |
| follow_move | close | 2h no OT | 331-419 | 44.1 | -5.8 | -15.3 |
| follow_move | close | 2h\|spread | 109-129 | 45.8 | -4.2 | -12.0 |
| follow_move | close | 2h\|tt_away | 117-158 | 42.5 | -7.3 | -18.7 |
| follow_move | close | 2h\|tt_home | 119-148 | 44.6 | -5.4 | -14.4 |
| fd_juice | close | 1h | 13-13 | 50.0 | -0.7 | -8.0 |
| fd_juice | close | 1h\|spread | 12-11 | 52.2 | 1.4 | -4.0 |
| fd_juice | close | 1h\|total | 1-2 | 33.3 | -16.6 | -38.9 |
| fd_juice | close | 2h | 115-127 | 47.5 | -2.5 | -13.2 |
| fd_juice | close | 2h OT game | 5-6 | 45.5 | -4.4 | -16.2 |
| fd_juice | close | 2h no OT | 110-121 | 47.6 | -2.5 | -13.1 |
| fd_juice | close | 2h\|spread | 14-13 | 51.9 | 1.6 | -4.4 |
| fd_juice | close | 2h\|tt_away | 54-47 | 53.5 | 3.3 | -2.7 |
| fd_juice | close | 2h\|tt_home | 47-67 | 41.2 | -8.7 | -24.7 |
| follow_move+pin_price | close | 1h | 14-23-1 | 37.8 | 3.8 | 127.8 |
| follow_move+pin_value | close | 1h | 32-26 | 55.2 | 5.1 | 3.4 |
| fd_juice+pin_value | close | 1h | 0-2 | 0.0 | -48.7 | -100.0 |
| follow_move+pin_price | close | 1h\|ml | 14-23-1 | 37.8 | 3.8 | 127.8 |
| follow_move+pin_value | close | 1h\|spread | 13-8 | 61.9 | 11.5 | 15.7 |
| fd_juice+pin_value | close | 1h\|spread | 0-1 | 0.0 | -47.5 | -100.0 |
| follow_move+pin_value | close | 1h\|total | 19-18 | 51.4 | 1.4 | -3.5 |
| fd_juice+pin_value | close | 1h\|total | 0-1 | 0.0 | -49.9 | -100.0 |
| pin_value | early | 1h | 122-109 | 52.8 | 2.8 | -1.5 |
| pin_value | early | 1h\|spread | 56-49 | 53.3 | 3.5 | -0.6 |
| pin_value | early | 1h\|total | 66-60 | 52.4 | 2.3 | -2.2 |
| pin_price | early | 1h | 15-45-2 | 25.0 | -9.6 | 7.5 |
| pin_price | early | 1h\|ml | 14-44-2 | 24.1 | -9.9 | 7.8 |
| pin_price | early | 1h\|spread | 1-0 | 100.0 | 52.5 | 98.0 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.9 | -100.0 |
| follow_move | early | 1h | 164-119-6 | 58.0 | 7.4 | 12.0 |
| follow_move | early | 1h\|ml | 73-50-6 | 59.3 | 7.9 | 16.1 |
| follow_move | early | 1h\|spread | 48-24 | 66.7 | 16.9 | 28.4 |
| follow_move | early | 1h\|total | 43-45 | 48.9 | -1.1 | -7.3 |
| follow_move | early | 2h | 98-82 | 54.4 | 4.6 | 5.3 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.6 | 15.3 |
| follow_move | early | 2h no OT | 92-78 | 54.1 | 4.3 | 4.7 |
| follow_move | early | 2h\|spread | 29-21 | 58.0 | 8.4 | 11.6 |
| follow_move | early | 2h\|tt_away | 33-28 | 54.1 | 4.3 | 4.8 |
| follow_move | early | 2h\|tt_home | 36-33 | 52.2 | 2.2 | 1.1 |
| fd_juice | early | 1h | 3-3 | 50.0 | 0.8 | -7.9 |
| fd_juice | early | 1h\|spread | 2-2 | 50.0 | 1.3 | -7.7 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.1 | -8.4 |
| fd_juice | early | 2h | 32-56 | 36.4 | -13.6 | -33.6 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.7 | 88.5 |
| fd_juice | early | 2h no OT | 31-56 | 35.6 | -14.3 | -35.0 |
| fd_juice | early | 2h\|spread | 1-4 | 20.0 | -31.5 | -63.1 |
| fd_juice | early | 2h\|tt_away | 16-26 | 38.1 | -11.7 | -30.9 |
| fd_juice | early | 2h\|tt_home | 15-26 | 36.6 | -13.4 | -32.9 |
| follow_move+pin_value | early | 1h | 3-4 | 42.9 | -7.5 | -18.4 |
| follow_move+pin_price | early | 1h | 2-0 | 100.0 | 65.9 | 610.0 |
| follow_move+pin_price | early | 1h\|ml | 2-0 | 100.0 | 65.9 | 610.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.8 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-3 | 25.0 | -25.0 | -52.9 |
