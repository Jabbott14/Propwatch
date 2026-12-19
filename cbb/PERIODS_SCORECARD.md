# CBB period scorecard — halves and half team totals

Generated 2026-12-19 23:57 UTC. 4041 graded period markets (414 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2922 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.8% (n=1181)
- **total**: default side won 49.4% (n=803)
- **ml**: default side won 70.9% (n=707)
- **tt_home**: default side won 50.9% (n=666)
- **tt_away**: default side won 53.0% (n=655)
- **2h_tt_ot**: default side won 87.5% (n=64)
- **2h_tt_no_ot**: default side won 50.1% (n=1257)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 109-105 | 50.9 | 49.8 | 1.1 | -10.82 | -5.1 | 0.27 | no edge shown yet |
| pin_price | 13-45-3 | 22.4 | 31.9 | -9.5 | -28.81 | -47.2 | 0.52 | DROP: below break-even |
| follow_move | 198-175-7 | 53.1 | 49.4 | 3.7 | +16.8 | 4.4 | -0.06 | no edge shown yet |
| fd_juice | 37-42 | 46.8 | 50.2 | -3.4 | -10.75 | -13.6 | 0.33 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.5 | -49.5 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.5 | -29.5 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.5 | 52.5 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 323-278 | 53.7 | 49.8 | 3.9 | +0.52 | 0.1 |  | no edge shown yet |
| pin_price | 33-104-6 | 24.1 | 31.5 | -7.4 | -21.59 | -15.1 |  | DROP: below break-even |
| follow_move | 1090-1126-20 | 49.2 | 49.7 | -0.6 | -109.65 | -4.9 |  | DROP: below break-even |
| fd_juice | 177-159 | 52.7 | 50.2 | 2.5 | -11.68 | -3.5 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.4 | 13.1 | +1.15 | 14.4 |  | keep collecting (8/50) |
| follow_move+pin_price | 10-32-2 | 23.8 | 30.6 | -6.8 | +11.62 | 26.4 |  | keep collecting (42/50) |
| follow_move+pin_value | 32-29 | 52.5 | 50.3 | 2.2 | -1.02 | -1.7 |  | no edge shown yet |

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
| pin_value | 178-166 | 51.7 | 49.8 | 1.9 | -11.96 | -3.5 | 0.25 | no edge shown yet |
| pin_price | 22-72-3 | 23.4 | 30.9 | -7.5 | -17.95 | -18.5 | 0.52 | DROP: below break-even |
| follow_move | 333-291-10 | 53.4 | 50.2 | 3.2 | +14.75 | 2.3 | -0.05 | no edge shown yet |
| fd_juice | 54-71 | 43.2 | 49.9 | -6.7 | -25.82 | -20.7 | 0.26 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.2 | -20.2 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.1 | 4.2 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.8 | 52.2 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 466-387 | 54.6 | 49.8 | 4.8 | +15.7 | 1.8 |  | no edge shown yet |
| pin_price | 46-150-7 | 23.5 | 30.8 | -7.3 | -8.75 | -4.3 |  | DROP: below break-even |
| follow_move | 1471-1560-26 | 48.5 | 49.6 | -1.1 | -157.67 | -5.2 |  | DROP: below break-even |
| fd_juice | 236-234 | 50.2 | 50.1 | 0.1 | -37.83 | -8.0 |  | no edge shown yet |
| follow_move+pin_price | 16-43-3 | 27.1 | 29.9 | -2.8 | +34.42 | 55.5 |  | DROP: below break-even |
| follow_move+pin_value | 45-42 | 51.7 | 50.2 | 1.6 | -2.5 | -2.9 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.4 | 13.1 | +1.15 | 14.4 |  | keep collecting (8/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 466-387 | 54.6 | 4.8 | 1.8 |
| pin_value | close | 1h\|spread | 213-188 | 53.1 | 3.3 | -1.3 |
| pin_value | close | 1h\|total | 253-199 | 56.0 | 6.1 | 4.7 |
| pin_price | close | 1h | 46-150-7 | 23.5 | -7.3 | -4.3 |
| pin_price | close | 1h\|ml | 41-144-7 | 22.2 | -7.4 | -4.0 |
| pin_price | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 9.8 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -50.6 | -100.0 |
| follow_move | close | 1h | 810-826-26 | 49.5 | 0.3 | -2.0 |
| follow_move | close | 1h\|ml | 318-324-26 | 49.5 | 1.6 | 3.2 |
| follow_move | close | 1h\|spread | 214-194 | 52.5 | 2.3 | 1.0 |
| follow_move | close | 1h\|total | 278-308 | 47.4 | -2.6 | -10.1 |
| follow_move | close | 2h | 661-734 | 47.4 | -2.6 | -8.9 |
| follow_move | close | 2h OT game | 23-29 | 44.2 | -5.7 | -15.4 |
| follow_move | close | 2h no OT | 638-705 | 47.5 | -2.5 | -8.7 |
| follow_move | close | 2h\|spread | 219-225 | 49.3 | -0.8 | -5.2 |
| follow_move | close | 2h\|tt_away | 213-259 | 45.1 | -4.8 | -13.4 |
| follow_move | close | 2h\|tt_home | 229-250 | 47.8 | -2.1 | -8.0 |
| fd_juice | close | 1h | 27-20 | 57.4 | 7.1 | 5.4 |
| fd_juice | close | 1h\|spread | 24-17 | 58.5 | 8.2 | 7.4 |
| fd_juice | close | 1h\|total | 3-3 | 50.0 | 0.0 | -8.6 |
| fd_juice | close | 2h | 209-214 | 49.4 | -0.7 | -9.5 |
| fd_juice | close | 2h OT game | 14-11 | 56.0 | 5.8 | 3.5 |
| fd_juice | close | 2h no OT | 195-203 | 49.0 | -1.1 | -10.4 |
| fd_juice | close | 2h\|spread | 29-24 | 54.7 | 4.8 | 0.6 |
| fd_juice | close | 2h\|tt_away | 91-92 | 49.7 | -0.6 | -9.0 |
| fd_juice | close | 2h\|tt_home | 89-98 | 47.6 | -2.2 | -12.9 |
| follow_move+pin_price | close | 1h | 16-43-3 | 27.1 | -2.8 | 55.5 |
| follow_move+pin_value | close | 1h | 45-42 | 51.7 | 1.6 | -2.9 |
| fd_juice+pin_value | close | 1h | 5-3 | 62.5 | 13.1 | 14.4 |
| follow_move+pin_price | close | 1h\|ml | 14-43-3 | 24.6 | -4.6 | 54.1 |
| follow_move+pin_value | close | 1h\|spread | 16-10 | 61.5 | 11.0 | 15.1 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.4 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 47.8 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 29-32 | 47.5 | -2.5 | -10.6 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 178-166 | 51.7 | 1.9 | -3.5 |
| pin_value | early | 1h\|spread | 89-68 | 56.7 | 6.9 | 5.6 |
| pin_value | early | 1h\|total | 89-98 | 47.6 | -2.2 | -11.1 |
| pin_price | early | 1h | 22-72-3 | 23.4 | -7.5 | -18.5 |
| pin_price | early | 1h\|ml | 18-70-3 | 20.5 | -9.2 | -21.8 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.7 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.2 | -35.2 |
| follow_move | early | 1h | 204-180-10 | 53.1 | 2.8 | 1.3 |
| follow_move | early | 1h\|ml | 87-78-10 | 52.7 | 1.8 | 0.1 |
| follow_move | early | 1h\|spread | 58-40 | 59.2 | 9.4 | 14.2 |
| follow_move | early | 1h\|total | 59-62 | 48.8 | -1.3 | -7.4 |
| follow_move | early | 2h | 129-111 | 53.8 | 3.9 | 4.0 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 8.8 | 15.3 |
| follow_move | early | 2h no OT | 123-107 | 53.5 | 3.7 | 3.5 |
| follow_move | early | 2h\|spread | 38-29 | 56.7 | 7.0 | 9.1 |
| follow_move | early | 2h\|tt_away | 43-40 | 51.8 | 2.1 | 0.7 |
| follow_move | early | 2h\|tt_home | 48-42 | 53.3 | 3.4 | 3.4 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.2 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 17.2 | 22.2 |
| fd_juice | early | 2h | 49-67 | 42.2 | -7.7 | -22.4 |
| fd_juice | early | 2h OT game | 2-0 | 100.0 | 47.0 | 85.2 |
| fd_juice | early | 2h no OT | 47-67 | 41.2 | -8.6 | -24.3 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 23-33 | 41.1 | -8.9 | -25.3 |
| fd_juice | early | 2h\|tt_home | 24-30 | 44.4 | -5.3 | -17.7 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.2 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.2 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.2 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.2 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.9 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.2 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.6 | -73.1 |
