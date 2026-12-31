# CBB period scorecard — halves and half team totals

Generated 2026-12-31 17:26 UTC. 4823 graded period markets (410 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3704 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.5% (n=1406)
- **total**: default side won 48.8% (n=966)
- **ml**: default side won 71.1% (n=838)
- **tt_home**: default side won 50.8% (n=796)
- **tt_away**: default side won 52.2% (n=784)
- **2h_tt_ot**: default side won 88.1% (n=67)
- **2h_tt_no_ot**: default side won 49.8% (n=1513)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 145-135 | 51.8 | 49.6 | 2.1 | -9.52 | -3.4 | 0.24 | no edge shown yet |
| pin_price | 17-56-3 | 23.3 | 31.7 | -8.4 | -29.87 | -39.3 | 0.55 | no edge shown yet |
| follow_move | 231-215-7 | 51.8 | 49.6 | 2.2 | +8.72 | 1.9 | -0.07 | no edge shown yet |
| fd_juice | 42-47 | 47.2 | 50.1 | -2.9 | -11.51 | -12.9 | 0.3 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.1 | -49.1 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.1 | -29.1 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.5 | 51.5 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 397-358 | 52.6 | 49.7 | 2.9 | -15.33 | -2.0 |  | no edge shown yet |
| pin_price | 47-128-6 | 26.9 | 31.4 | -4.5 | -7.62 | -4.2 |  | no edge shown yet |
| follow_move | 1373-1439-24 | 48.8 | 49.6 | -0.8 | -162.81 | -5.7 |  | DROP: below break-even |
| fd_juice | 221-204 | 52.0 | 50.1 | 1.9 | -20.26 | -4.8 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.5 | 6.1 | +0.15 | 1.7 |  | keep collecting (9/50) |
| follow_move+pin_price | 15-41-2 | 26.8 | 31.0 | -4.2 | +13.18 | 22.7 |  | no edge shown yet |
| follow_move+pin_value | 42-37 | 53.2 | 49.9 | 3.3 | -0.3 | -0.4 |  | no edge shown yet |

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
| pin_price | 13-46-1 | 22.0 | 29.0 | -6.9 | +12.84 | 21.4 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | 381-434-6 | 46.7 | 49.3 | -2.5 | -48.02 | -5.8 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| fd_juice | 59-75 | 44.0 | 49.8 | -5.8 | -26.14 | -19.5 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_price | 6-11-1 | 35.3 | 28.3 | 7.0 | +22.8 | 126.7 |  | keep collecting (17/50) |
| follow_move+pin_value | 13-13 | 50.0 | 49.9 | 0.1 | -1.48 | -5.7 |  | keep collecting (26/50) |

# Pooled (contaminated — mixes fit and forward)

## EARLY  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 214-196 | 52.2 | 49.7 | 2.5 | -10.67 | -2.6 | 0.23 | no edge shown yet |
| pin_price | 26-83-3 | 23.9 | 30.8 | -7.0 | -19.01 | -17.0 | 0.54 | no edge shown yet |
| follow_move | 366-331-10 | 52.5 | 50.2 | 2.3 | +6.67 | 0.9 | -0.06 | no edge shown yet |
| fd_juice | 59-76 | 43.7 | 49.9 | -6.2 | -26.58 | -19.7 | 0.25 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.0 | -20.0 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 28.9 | 4.5 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.5 | 51.5 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 540-467 | 53.6 | 49.8 | 3.9 | -0.15 | -0.0 |  | no edge shown yet |
| pin_price | 60-174-7 | 25.6 | 30.8 | -5.2 | +5.22 | 2.2 |  | no edge shown yet |
| follow_move | 1754-1873-30 | 48.4 | 49.5 | -1.1 | -210.83 | -5.8 |  | DROP: below break-even |
| fd_juice | 280-279 | 50.1 | 50.0 | 0.0 | -46.41 | -8.3 |  | DROP: below break-even |
| follow_move+pin_price | 21-52-3 | 28.8 | 30.4 | -1.6 | +35.98 | 47.3 |  | no edge shown yet |
| follow_move+pin_value | 55-50 | 52.4 | 50.0 | 2.4 | -1.78 | -1.7 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.5 | 6.0 | +0.15 | 1.7 |  | keep collecting (9/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 540-467 | 53.6 | 3.9 | -0.0 |
| pin_value | close | 1h\|spread | 245-226 | 52.0 | 2.2 | -3.4 |
| pin_value | close | 1h\|total | 295-241 | 55.0 | 5.4 | 3.0 |
| pin_price | close | 1h | 60-174-7 | 25.6 | -5.2 | 2.2 |
| pin_price | close | 1h\|ml | 54-167-7 | 24.4 | -5.2 | 2.8 |
| pin_price | close | 1h\|spread | 6-5 | 54.5 | 4.1 | 7.7 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.2 | -100.0 |
| follow_move | close | 1h | 956-1004-30 | 48.8 | -0.3 | -4.0 |
| follow_move | close | 1h\|ml | 364-398-30 | 47.8 | 0.3 | -1.3 |
| follow_move | close | 1h\|spread | 253-235 | 51.8 | 1.8 | -0.1 |
| follow_move | close | 1h\|total | 339-371 | 47.7 | -2.4 | -9.6 |
| follow_move | close | 2h | 798-869 | 47.9 | -2.1 | -7.9 |
| follow_move | close | 2h OT game | 26-31 | 45.6 | -4.3 | -12.8 |
| follow_move | close | 2h no OT | 772-838 | 48.0 | -2.1 | -7.8 |
| follow_move | close | 2h\|spread | 259-272 | 48.8 | -1.3 | -6.3 |
| follow_move | close | 2h\|tt_away | 254-306 | 45.4 | -4.6 | -12.9 |
| follow_move | close | 2h\|tt_home | 285-291 | 49.5 | -0.5 | -4.6 |
| fd_juice | close | 1h | 29-23 | 55.8 | 5.6 | 2.3 |
| fd_juice | close | 1h\|spread | 25-18 | 58.1 | 7.8 | 6.7 |
| fd_juice | close | 1h\|total | 4-5 | 44.4 | -5.1 | -18.8 |
| fd_juice | close | 2h | 251-256 | 49.5 | -0.5 | -9.4 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.5 | 6.5 |
| fd_juice | close | 2h no OT | 236-245 | 49.1 | -1.0 | -10.2 |
| fd_juice | close | 2h\|spread | 35-28 | 55.6 | 5.4 | 2.1 |
| fd_juice | close | 2h\|tt_away | 108-116 | 48.2 | -2.0 | -11.9 |
| fd_juice | close | 2h\|tt_home | 108-112 | 49.1 | -0.8 | -10.2 |
| follow_move+pin_price | close | 1h | 21-52-3 | 28.8 | -1.6 | 47.3 |
| follow_move+pin_value | close | 1h | 55-50 | 52.4 | 2.4 | -1.7 |
| fd_juice+pin_value | close | 1h | 5-4 | 55.6 | 6.0 | 1.7 |
| follow_move+pin_price | close | 1h\|ml | 19-51-3 | 27.1 | -2.3 | 48.0 |
| follow_move+pin_value | close | 1h\|spread | 18-11 | 62.1 | 11.7 | 16.3 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.2 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-1 | 66.7 | 15.2 | 32.0 |
| follow_move+pin_value | close | 1h\|total | 37-39 | 48.7 | -1.2 | -8.6 |
| fd_juice+pin_value | close | 1h\|total | 1-2 | 33.3 | -16.3 | -38.9 |
| pin_value | early | 1h | 214-196 | 52.2 | 2.5 | -2.6 |
| pin_value | early | 1h\|spread | 105-81 | 56.5 | 6.5 | 5.1 |
| pin_value | early | 1h\|total | 109-115 | 48.7 | -0.9 | -9.0 |
| pin_price | early | 1h | 26-83-3 | 23.9 | -7.0 | -17.0 |
| pin_price | early | 1h\|ml | 22-81-3 | 21.4 | -8.3 | -19.7 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.5 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.9 | -35.2 |
| follow_move | early | 1h | 222-206-10 | 51.9 | 1.5 | -0.7 |
| follow_move | early | 1h\|ml | 94-89-10 | 51.4 | 0.6 | -1.8 |
| follow_move | early | 1h\|spread | 63-48 | 56.8 | 6.8 | 9.6 |
| follow_move | early | 1h\|total | 65-69 | 48.5 | -1.8 | -7.9 |
| follow_move | early | 2h | 144-125 | 53.5 | 3.6 | 3.7 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.8 | 22.7 |
| follow_move | early | 2h no OT | 137-121 | 53.1 | 3.2 | 2.9 |
| follow_move | early | 2h\|spread | 41-34 | 54.7 | 4.8 | 5.2 |
| follow_move | early | 2h\|tt_away | 51-45 | 53.1 | 3.3 | 3.3 |
| follow_move | early | 2h\|tt_home | 52-46 | 53.1 | 3.1 | 2.9 |
| fd_juice | early | 1h | 6-4 | 60.0 | 10.8 | 10.3 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.5 | -7.9 |
| fd_juice | early | 1h\|total | 3-1 | 75.0 | 26.2 | 37.5 |
| fd_juice | early | 2h | 53-72 | 42.4 | -7.5 | -22.1 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 48.1 | 85.1 |
| fd_juice | early | 2h no OT | 50-72 | 41.0 | -8.9 | -24.7 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.2 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 26-32 | 44.8 | -5.0 | -16.9 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.0 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.5 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.5 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.5 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.2 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.5 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.5 | -73.1 |
