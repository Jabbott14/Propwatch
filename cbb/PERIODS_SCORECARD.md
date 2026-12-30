# CBB period scorecard — halves and half team totals

Generated 2026-12-30 17:13 UTC. 4743 graded period markets (410 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3624 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.2% (n=1386)
- **total**: default side won 48.6% (n=947)
- **ml**: default side won 71.1% (n=821)
- **tt_home**: default side won 50.9% (n=786)
- **tt_away**: default side won 52.3% (n=770)
- **2h_tt_ot**: default side won 88.1% (n=67)
- **2h_tt_no_ot**: default side won 50.0% (n=1489)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 144-134 | 51.8 | 49.6 | 2.2 | -9.37 | -3.4 | 0.25 | no edge shown yet |
| pin_price | 17-55-3 | 23.6 | 31.7 | -8.1 | -28.87 | -38.5 | 0.56 | no edge shown yet |
| follow_move | 231-213-7 | 52.0 | 49.6 | 2.4 | +10.72 | 2.4 | -0.07 | no edge shown yet |
| fd_juice | 42-47 | 47.2 | 50.1 | -2.9 | -11.51 | -12.9 | 0.3 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.0 | -49.0 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.1 | -29.1 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 389-348 | 52.8 | 49.7 | 3.1 | -12.16 | -1.7 |  | no edge shown yet |
| pin_price | 45-125-6 | 26.5 | 31.1 | -4.6 | -7.84 | -4.5 |  | no edge shown yet |
| follow_move | 1344-1406-24 | 48.9 | 49.7 | -0.8 | -157.85 | -5.7 |  | DROP: below break-even |
| fd_juice | 215-197 | 52.2 | 50.1 | 2.1 | -18.17 | -4.4 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.4 | 6.2 | +0.15 | 1.7 |  | keep collecting (9/50) |
| follow_move+pin_price | 14-39-2 | 26.4 | 30.7 | -4.3 | +12.53 | 22.8 |  | no edge shown yet |
| follow_move+pin_value | 40-35 | 53.3 | 50.1 | 3.3 | -0.0 | -0.0 |  | no edge shown yet |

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
| pin_value | 213-195 | 52.2 | 49.7 | 2.5 | -10.51 | -2.6 | 0.24 | no edge shown yet |
| pin_price | 26-82-3 | 24.1 | 30.8 | -6.8 | -18.01 | -16.2 | 0.55 | no edge shown yet |
| follow_move | 366-329-10 | 52.7 | 50.2 | 2.4 | +8.67 | 1.2 | -0.06 | no edge shown yet |
| fd_juice | 59-76 | 43.7 | 49.9 | -6.2 | -26.58 | -19.7 | 0.25 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.0 | -20.0 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 28.9 | 4.5 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 532-457 | 53.8 | 49.7 | 4.1 | +3.01 | 0.3 |  | no edge shown yet |
| pin_price | 58-171-7 | 25.3 | 30.6 | -5.2 | +5.0 | 2.1 |  | no edge shown yet |
| follow_move | 1725-1840-30 | 48.4 | 49.6 | -1.2 | -205.87 | -5.7 |  | DROP: below break-even |
| fd_juice | 274-272 | 50.2 | 50.1 | 0.1 | -44.32 | -8.1 |  | DROP: below break-even |
| follow_move+pin_price | 20-50-3 | 28.6 | 30.1 | -1.6 | +35.33 | 48.4 |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_value | 53-48 | 52.5 | 50.1 | 2.4 | -1.49 | -1.5 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.4 | 6.1 | +0.15 | 1.7 |  | keep collecting (9/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 532-457 | 53.8 | 4.1 | 0.3 |
| pin_value | close | 1h\|spread | 242-222 | 52.2 | 2.3 | -3.1 |
| pin_value | close | 1h\|total | 290-235 | 55.2 | 5.6 | 3.3 |
| pin_price | close | 1h | 58-171-7 | 25.3 | -5.2 | 2.1 |
| pin_price | close | 1h\|ml | 52-165-7 | 24.0 | -5.5 | 2.3 |
| pin_price | close | 1h\|spread | 6-4 | 60.0 | 9.6 | 18.4 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.4 | -100.0 |
| follow_move | close | 1h | 937-981-30 | 48.9 | -0.3 | -3.8 |
| follow_move | close | 1h\|ml | 358-387-30 | 48.1 | 0.4 | -0.8 |
| follow_move | close | 1h\|spread | 249-230 | 52.0 | 1.9 | 0.1 |
| follow_move | close | 1h\|total | 330-364 | 47.6 | -2.6 | -9.9 |
| follow_move | close | 2h | 788-859 | 47.8 | -2.2 | -8.0 |
| follow_move | close | 2h OT game | 26-31 | 45.6 | -4.3 | -12.8 |
| follow_move | close | 2h no OT | 762-828 | 47.9 | -2.1 | -7.8 |
| follow_move | close | 2h\|spread | 256-268 | 48.9 | -1.2 | -6.1 |
| follow_move | close | 2h\|tt_away | 251-301 | 45.5 | -4.6 | -12.7 |
| follow_move | close | 2h\|tt_home | 281-290 | 49.2 | -0.7 | -5.2 |
| fd_juice | close | 1h | 27-23 | 54.0 | 3.8 | -1.0 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.8 | 4.8 |
| fd_juice | close | 1h\|total | 3-5 | 37.5 | -12.1 | -31.4 |
| fd_juice | close | 2h | 247-249 | 49.8 | -0.2 | -8.8 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.4 | 6.5 |
| fd_juice | close | 2h no OT | 232-238 | 49.4 | -0.7 | -9.7 |
| fd_juice | close | 2h\|spread | 35-28 | 55.6 | 5.4 | 2.1 |
| fd_juice | close | 2h\|tt_away | 107-111 | 49.1 | -1.1 | -10.3 |
| fd_juice | close | 2h\|tt_home | 105-110 | 48.8 | -1.0 | -10.6 |
| follow_move+pin_price | close | 1h | 20-50-3 | 28.6 | -1.6 | 48.4 |
| follow_move+pin_value | close | 1h | 53-48 | 52.5 | 2.4 | -1.5 |
| fd_juice+pin_value | close | 1h | 5-4 | 55.6 | 6.1 | 1.7 |
| follow_move+pin_price | close | 1h\|ml | 18-50-3 | 26.5 | -3.0 | 47.0 |
| follow_move+pin_value | close | 1h\|spread | 18-11 | 62.1 | 11.6 | 16.3 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.3 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.2 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 35-37 | 48.6 | -1.3 | -8.6 |
| fd_juice+pin_value | close | 1h\|total | 1-2 | 33.3 | -16.2 | -38.9 |
| pin_value | early | 1h | 213-195 | 52.2 | 2.5 | -2.6 |
| pin_value | early | 1h\|spread | 105-80 | 56.8 | 6.9 | 5.7 |
| pin_value | early | 1h\|total | 108-115 | 48.4 | -1.1 | -9.4 |
| pin_price | early | 1h | 26-82-3 | 24.1 | -6.8 | -16.2 |
| pin_price | early | 1h\|ml | 22-80-3 | 21.6 | -8.1 | -18.9 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.6 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -18.1 | -35.2 |
| follow_move | early | 1h | 222-204-10 | 52.1 | 1.6 | -0.3 |
| follow_move | early | 1h\|ml | 94-88-10 | 51.6 | 0.7 | -1.2 |
| follow_move | early | 1h\|spread | 63-47 | 57.3 | 7.4 | 10.6 |
| follow_move | early | 1h\|total | 65-69 | 48.5 | -1.8 | -7.9 |
| follow_move | early | 2h | 144-125 | 53.5 | 3.6 | 3.7 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.7 | 22.7 |
| follow_move | early | 2h no OT | 137-121 | 53.1 | 3.2 | 2.9 |
| follow_move | early | 2h\|spread | 41-34 | 54.7 | 4.8 | 5.2 |
| follow_move | early | 2h\|tt_away | 51-45 | 53.1 | 3.3 | 3.3 |
| follow_move | early | 2h\|tt_home | 52-46 | 53.1 | 3.1 | 2.9 |
| fd_juice | early | 1h | 6-4 | 60.0 | 10.9 | 10.3 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 3-1 | 75.0 | 26.4 | 37.5 |
| fd_juice | early | 2h | 53-72 | 42.4 | -7.5 | -22.1 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 47.8 | 85.1 |
| fd_juice | early | 2h no OT | 50-72 | 41.0 | -8.9 | -24.7 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.4 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 26-32 | 44.8 | -5.0 | -16.9 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.0 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.5 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.5 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.5 | -73.1 |
