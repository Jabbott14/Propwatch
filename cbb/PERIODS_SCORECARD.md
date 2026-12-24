# CBB period scorecard — halves and half team totals

Generated 2026-12-24 01:39 UTC. 4605 graded period markets (422 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3486 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.1% (n=1344)
- **total**: default side won 48.3% (n=921)
- **ml**: default side won 70.9% (n=800)
- **tt_home**: default side won 51.1% (n=760)
- **tt_away**: default side won 51.9% (n=747)
- **2h_tt_ot**: default side won 88.1% (n=67)
- **2h_tt_no_ot**: default side won 49.8% (n=1440)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 142-133 | 51.6 | 49.5 | 2.2 | -10.15 | -3.7 | 0.24 | no edge shown yet |
| pin_price | 17-54-3 | 23.9 | 32.1 | -8.1 | -27.87 | -37.7 | 0.57 | no edge shown yet |
| follow_move | 223-207-7 | 51.9 | 49.6 | 2.3 | +9.4 | 2.2 | -0.07 | no edge shown yet |
| fd_juice | 41-47 | 46.6 | 50.0 | -3.4 | -12.34 | -14.0 | 0.31 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 48.8 | -48.8 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 383-334 | 53.4 | 49.6 | 3.8 | -3.33 | -0.5 |  | no edge shown yet |
| pin_price | 43-121-6 | 26.2 | 31.5 | -5.2 | -14.38 | -8.5 |  | no edge shown yet |
| follow_move | 1287-1348-24 | 48.8 | 49.7 | -0.9 | -148.44 | -5.6 |  | DROP: below break-even |
| fd_juice | 203-195 | 51.0 | 50.1 | 0.9 | -25.97 | -6.5 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.3 | 6.3 | +0.15 | 1.7 |  | keep collecting (9/50) |
| follow_move+pin_price | 13-37-2 | 26.0 | 31.1 | -5.1 | +13.19 | 25.4 |  | no edge shown yet |
| follow_move+pin_value | 39-32 | 54.9 | 49.9 | 5.0 | +2.13 | 3.0 |  | no edge shown yet |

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
| pin_value | 211-194 | 52.1 | 49.6 | 2.5 | -11.29 | -2.8 | 0.23 | no edge shown yet |
| pin_price | 26-81-3 | 24.3 | 31.1 | -6.8 | -17.01 | -15.5 | 0.55 | no edge shown yet |
| follow_move | 358-323-10 | 52.6 | 50.2 | 2.4 | +7.35 | 1.1 | -0.06 | no edge shown yet |
| fd_juice | 58-76 | 43.3 | 49.9 | -6.6 | -27.41 | -20.5 | 0.25 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.0 | -20.0 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.1 | 4.2 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 526-443 | 54.3 | 49.7 | 4.6 | +11.84 | 1.2 |  | no edge shown yet |
| pin_price | 56-167-7 | 25.1 | 30.8 | -5.7 | -1.54 | -0.7 |  | no edge shown yet |
| follow_move | 1668-1782-30 | 48.3 | 49.6 | -1.2 | -196.47 | -5.6 |  | DROP: below break-even |
| fd_juice | 262-270 | 49.2 | 50.0 | -0.8 | -52.12 | -9.8 |  | DROP: below break-even |
| follow_move+pin_price | 19-48-3 | 28.4 | 30.4 | -2.1 | +35.99 | 51.4 |  | no edge shown yet |
| follow_move+pin_value | 52-45 | 53.6 | 50.0 | 3.6 | +0.64 | 0.7 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.4 | 6.2 | +0.15 | 1.7 |  | keep collecting (9/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 526-443 | 54.3 | 4.6 | 1.2 |
| pin_value | close | 1h\|spread | 240-213 | 53.0 | 3.2 | -1.6 |
| pin_value | close | 1h\|total | 286-230 | 55.4 | 5.9 | 3.7 |
| pin_price | close | 1h | 56-167-7 | 25.1 | -5.7 | -0.7 |
| pin_price | close | 1h\|ml | 50-161-7 | 23.7 | -6.0 | -0.6 |
| pin_price | close | 1h\|spread | 6-4 | 60.0 | 9.6 | 18.4 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.7 | -100.0 |
| follow_move | close | 1h | 910-949-30 | 49.0 | -0.3 | -3.3 |
| follow_move | close | 1h\|ml | 349-376-30 | 48.1 | 0.4 | 0.1 |
| follow_move | close | 1h\|spread | 241-222 | 52.1 | 1.9 | 0.2 |
| follow_move | close | 1h\|total | 320-351 | 47.7 | -2.5 | -9.6 |
| follow_move | close | 2h | 758-833 | 47.6 | -2.4 | -8.4 |
| follow_move | close | 2h OT game | 26-31 | 45.6 | -4.3 | -12.8 |
| follow_move | close | 2h no OT | 732-802 | 47.7 | -2.3 | -8.2 |
| follow_move | close | 2h\|spread | 249-258 | 49.1 | -1.0 | -5.7 |
| follow_move | close | 2h\|tt_away | 241-292 | 45.2 | -4.8 | -13.1 |
| follow_move | close | 2h\|tt_home | 268-283 | 48.6 | -1.3 | -6.3 |
| fd_juice | close | 1h | 27-23 | 54.0 | 3.8 | -1.0 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.8 | 4.8 |
| fd_juice | close | 1h\|total | 3-5 | 37.5 | -12.1 | -31.4 |
| fd_juice | close | 2h | 235-247 | 48.8 | -1.3 | -10.7 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.4 | 6.5 |
| fd_juice | close | 2h no OT | 220-236 | 48.2 | -1.7 | -11.7 |
| fd_juice | close | 2h\|spread | 31-28 | 52.5 | 2.4 | -3.4 |
| fd_juice | close | 2h\|tt_away | 105-109 | 49.1 | -1.1 | -10.3 |
| fd_juice | close | 2h\|tt_home | 99-110 | 47.4 | -2.4 | -13.2 |
| follow_move+pin_price | close | 1h | 19-48-3 | 28.4 | -2.1 | 51.4 |
| follow_move+pin_value | close | 1h | 52-45 | 53.6 | 3.6 | 0.7 |
| fd_juice+pin_value | close | 1h | 5-4 | 55.6 | 6.2 | 1.7 |
| follow_move+pin_price | close | 1h\|ml | 17-48-3 | 26.2 | -3.6 | 50.0 |
| follow_move+pin_value | close | 1h\|spread | 18-10 | 64.3 | 13.9 | 20.4 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.3 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.1 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 34-35 | 49.3 | -0.6 | -7.4 |
| fd_juice+pin_value | close | 1h\|total | 1-2 | 33.3 | -16.1 | -38.9 |
| pin_value | early | 1h | 211-194 | 52.1 | 2.5 | -2.8 |
| pin_value | early | 1h\|spread | 104-80 | 56.5 | 6.6 | 5.2 |
| pin_value | early | 1h\|total | 107-114 | 48.4 | -1.0 | -9.5 |
| pin_price | early | 1h | 26-81-3 | 24.3 | -6.8 | -15.5 |
| pin_price | early | 1h\|ml | 22-79-3 | 21.8 | -8.2 | -18.2 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.6 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -18.3 | -35.2 |
| follow_move | early | 1h | 219-200-10 | 52.3 | 1.8 | 0.1 |
| follow_move | early | 1h\|ml | 93-86-10 | 52.0 | 1.1 | -0.5 |
| follow_move | early | 1h\|spread | 62-46 | 57.4 | 7.5 | 10.8 |
| follow_move | early | 1h\|total | 64-68 | 48.5 | -1.8 | -7.9 |
| follow_move | early | 2h | 139-123 | 53.1 | 3.2 | 2.7 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.7 | 22.7 |
| follow_move | early | 2h no OT | 132-119 | 52.6 | 2.8 | 1.8 |
| follow_move | early | 2h\|spread | 40-33 | 54.8 | 5.0 | 5.3 |
| follow_move | early | 2h\|tt_away | 47-45 | 51.1 | 1.3 | -0.8 |
| follow_move | early | 2h\|tt_home | 52-45 | 53.6 | 3.6 | 4.0 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.5 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 18.3 | 22.2 |
| fd_juice | early | 2h | 53-72 | 42.4 | -7.5 | -22.1 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 48.1 | 85.1 |
| fd_juice | early | 2h no OT | 50-72 | 41.0 | -8.9 | -24.7 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.4 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 26-32 | 44.8 | -4.9 | -16.9 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.0 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.2 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.9 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.2 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.9 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.5 | -73.1 |
