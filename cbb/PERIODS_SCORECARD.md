# CBB period scorecard — halves and half team totals

Generated 2026-12-11 10:59 UTC. 3340 graded period markets (302 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2221 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.0% (n=975)
- **total**: default side won 49.7% (n=664)
- **ml**: default side won 69.9% (n=584)
- **tt_home**: default side won 48.5% (n=551)
- **tt_away**: default side won 51.7% (n=543)
- **2h_tt_ot**: default side won 87.2% (n=47)
- **2h_tt_no_ot**: default side won 48.4% (n=1047)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-85 | 48.8 | 49.8 | -1.0 | -14.99 | -9.0 | 0.19 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 33.0 | -9.3 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 169-149-6 | 53.1 | 49.0 | 4.2 | +21.23 | 6.6 | -0.05 | no edge shown yet |
| fd_juice | 30-38 | 44.1 | 51.0 | -6.8 | -12.83 | -18.9 | 0.37 | no edge shown yet |
| follow_move+pin_value | 0-3 | 0.0 | 49.7 | -49.7 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 31.1 | -31.1 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.8 | 52.2 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 250-220 | 53.2 | 49.8 | 3.4 | -4.18 | -0.9 |  | no edge shown yet |
| pin_price | 26-73-2 | 26.3 | 33.0 | -6.8 | -8.02 | -7.9 |  | DROP: below break-even |
| follow_move | 823-849-15 | 49.2 | 49.6 | -0.4 | -79.43 | -4.7 |  | DROP: below break-even |
| fd_juice | 137-121 | 53.1 | 50.3 | 2.8 | -7.35 | -2.8 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.1 | 8.1 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 8-24 | 25.0 | 31.7 | -6.7 | +9.84 | 30.8 |  | keep collecting (32/50) |
| follow_move+pin_value | 26-24 | 52.0 | 50.5 | 1.5 | -1.31 | -2.6 |  | no edge shown yet |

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
| pin_value | 150-146 | 50.7 | 49.9 | 0.8 | -16.13 | -5.4 | 0.2 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 31.4 | -7.1 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 304-265-9 | 53.4 | 50.0 | 3.4 | +19.18 | 3.3 | -0.05 | no edge shown yet |
| fd_juice | 47-67 | 41.2 | 50.2 | -9.0 | -27.9 | -24.5 | 0.28 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 30.1 | 19.9 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 393-329 | 54.4 | 49.9 | 4.6 | +11.0 | 1.5 |  | no edge shown yet |
| pin_price | 39-119-3 | 24.7 | 31.7 | -7.0 | +4.82 | 3.0 |  | DROP: below break-even |
| follow_move | 1204-1283-21 | 48.4 | 49.5 | -1.0 | -127.45 | -5.1 |  | DROP: below break-even |
| fd_juice | 196-196 | 50.0 | 50.3 | -0.3 | -33.5 | -8.5 |  | no edge shown yet |
| follow_move+pin_price | 14-35-1 | 28.6 | 30.6 | -2.0 | +32.64 | 65.3 |  | keep collecting (49/50) |
| follow_move+pin_value | 39-37 | 51.3 | 50.2 | 1.1 | -2.79 | -3.7 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.1 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 393-329 | 54.4 | 4.6 | 1.5 |
| pin_value | close | 1h\|spread | 177-158 | 52.8 | 3.1 | -1.8 |
| pin_value | close | 1h\|total | 216-171 | 55.8 | 5.9 | 4.4 |
| pin_price | close | 1h | 39-119-3 | 24.7 | -7.0 | 3.0 |
| pin_price | close | 1h\|ml | 35-115-3 | 23.3 | -7.3 | 3.2 |
| pin_price | close | 1h\|spread | 4-3 | 57.1 | 6.9 | 12.9 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -50.3 | -100.0 |
| follow_move | close | 1h | 665-678-21 | 49.5 | 0.6 | -1.4 |
| follow_move | close | 1h\|ml | 259-270-21 | 49.0 | 1.9 | 3.7 |
| follow_move | close | 1h\|spread | 180-159 | 53.1 | 2.8 | 2.1 |
| follow_move | close | 1h\|total | 226-249 | 47.6 | -2.5 | -9.8 |
| follow_move | close | 2h | 539-605 | 47.1 | -3.0 | -9.5 |
| follow_move | close | 2h OT game | 18-22 | 45.0 | -4.9 | -13.8 |
| follow_move | close | 2h no OT | 521-583 | 47.2 | -2.9 | -9.3 |
| follow_move | close | 2h\|spread | 178-185 | 49.0 | -1.1 | -5.7 |
| follow_move | close | 2h\|tt_away | 172-221 | 43.8 | -6.2 | -16.1 |
| follow_move | close | 2h\|tt_home | 189-199 | 48.7 | -1.5 | -6.3 |
| fd_juice | close | 1h | 21-15 | 58.3 | 8.0 | 7.1 |
| fd_juice | close | 1h\|spread | 18-13 | 58.1 | 7.7 | 6.7 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 9.9 | 9.7 |
| fd_juice | close | 2h | 175-181 | 49.2 | -1.1 | -10.1 |
| fd_juice | close | 2h OT game | 7-8 | 46.7 | -3.2 | -14.1 |
| fd_juice | close | 2h no OT | 168-173 | 49.3 | -1.0 | -10.0 |
| fd_juice | close | 2h\|spread | 24-19 | 55.8 | 5.6 | 2.6 |
| fd_juice | close | 2h\|tt_away | 78-72 | 52.0 | 1.9 | -5.1 |
| fd_juice | close | 2h\|tt_home | 73-90 | 44.8 | -5.6 | -18.2 |
| follow_move+pin_price | close | 1h | 14-35-1 | 28.6 | -2.0 | 65.3 |
| follow_move+pin_value | close | 1h | 39-37 | 51.3 | 1.1 | -3.7 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 8.0 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-35-1 | 27.1 | -3.1 | 64.6 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.2 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.0 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 25-27 | 48.1 | -2.0 | -9.5 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 150-146 | 50.7 | 0.8 | -5.4 |
| pin_value | early | 1h\|spread | 72-62 | 53.7 | 3.9 | 0.1 |
| pin_value | early | 1h\|total | 78-84 | 48.1 | -1.7 | -10.1 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -7.1 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -8.2 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 52.0 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -50.3 | -100.0 |
| follow_move | early | 1h | 182-163-9 | 52.8 | 2.7 | 2.0 |
| follow_move | early | 1h\|ml | 78-71-9 | 52.3 | 2.2 | 2.5 |
| follow_move | early | 1h\|spread | 52-36 | 59.1 | 9.2 | 13.9 |
| follow_move | early | 1h\|total | 52-56 | 48.1 | -1.9 | -8.6 |
| follow_move | early | 2h | 122-102 | 54.5 | 4.6 | 5.4 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.9 | 15.3 |
| follow_move | early | 2h no OT | 116-98 | 54.2 | 4.3 | 5.0 |
| follow_move | early | 2h\|spread | 34-27 | 55.7 | 5.9 | 7.3 |
| follow_move | early | 2h\|tt_away | 41-37 | 52.6 | 2.7 | 2.1 |
| follow_move | early | 2h\|tt_home | 47-38 | 55.3 | 5.2 | 7.1 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.6 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | 0.3 | -8.4 |
| fd_juice | early | 2h | 43-63 | 40.6 | -9.7 | -25.7 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.3 | 88.5 |
| fd_juice | early | 2h no OT | 42-63 | 40.0 | -10.2 | -26.8 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 20-30 | 40.0 | -9.9 | -27.5 |
| fd_juice | early | 2h\|tt_home | 21-29 | 42.0 | -8.5 | -22.3 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 19.9 | 245.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 19.9 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
