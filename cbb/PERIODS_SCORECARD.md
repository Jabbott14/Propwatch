# CBB period scorecard — halves and half team totals

Generated 2026-12-04 04:39 UTC. 2741 graded period markets (278 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1622 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.8% (n=803)
- **total**: default side won 50.6% (n=540)
- **ml**: default side won 68.5% (n=485)
- **tt_home**: default side won 49.9% (n=455)
- **tt_away**: default side won 52.8% (n=439)
- **2h_tt_ot**: default side won 85.4% (n=41)
- **2h_tt_no_ot**: default side won 49.7% (n=853)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 72-67 | 51.8 | 50.3 | 1.5 | -4.73 | -3.4 | 0.16 | no edge shown yet |
| pin_price | 7-28-2 | 20.0 | 34.6 | -14.6 | -20.14 | -54.4 | 0.51 | keep collecting (35/50) |
| follow_move | 144-112-3 | 56.2 | 49.1 | 7.2 | +34.5 | 13.3 | -0.05 | no edge shown yet |
| fd_juice | 22-32 | 40.7 | 50.4 | -9.6 | -13.77 | -25.5 | 0.46 | DROP: below break-even |
| follow_move+pin_value | 0-2 | 0.0 | 50.5 | -50.5 | -2.0 | -100.0 | 1.0 | keep collecting (2/50) |
| follow_move+pin_price | 0-1 | 0.0 | 33.8 | -33.8 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 187-152 | 55.2 | 50.1 | 5.1 | +9.64 | 2.8 |  | no edge shown yet |
| pin_price | 20-52-2 | 27.8 | 35.1 | -7.4 | +4.16 | 5.6 |  | DROP: below break-even |
| follow_move | 605-625-11 | 49.2 | 49.3 | -0.1 | -44.59 | -3.6 |  | DROP: below break-even |
| fd_juice | 101-88 | 53.4 | 50.3 | 3.1 | -4.42 | -2.3 |  | no edge shown yet |
| fd_juice+pin_value | 2-3 | 40.0 | 48.4 | -8.4 | -1.32 | -26.4 |  | keep collecting (5/50) |
| follow_move+pin_price | 8-20 | 28.6 | 34.5 | -5.9 | +13.84 | 49.4 |  | keep collecting (28/50) |
| follow_move+pin_value | 24-17 | 58.5 | 50.3 | 8.2 | +3.94 | 9.6 |  | keep collecting (41/50) |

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
| pin_value | 141-128 | 52.4 | 50.1 | 2.4 | -5.88 | -2.2 | 0.19 | no edge shown yet |
| pin_price | 16-55-2 | 22.5 | 32.3 | -9.7 | -9.28 | -12.7 | 0.51 | DROP: below break-even |
| follow_move | 279-228-6 | 55.0 | 50.1 | 5.0 | +32.44 | 6.3 | -0.04 | no edge shown yet |
| fd_juice | 39-61 | 39.0 | 49.8 | -10.8 | -28.84 | -28.8 | 0.32 | DROP: below break-even |
| follow_move+pin_value | 3-5 | 37.5 | 50.3 | -12.8 | -2.29 | -28.6 | 0.38 | keep collecting (8/50) |
| follow_move+pin_price | 1-1 | 50.0 | 31.5 | 18.5 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 330-261 | 55.8 | 50.0 | 5.9 | +24.81 | 4.2 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 33-98-3 | 25.2 | 32.7 | -7.5 | +17.0 | 12.7 |  | DROP: below break-even |
| follow_move | 986-1059-17 | 48.2 | 49.2 | -1.0 | -92.61 | -4.5 |  | DROP: below break-even |
| fd_juice | 160-163 | 49.5 | 50.2 | -0.6 | -30.57 | -9.5 |  | no edge shown yet |
| follow_move+pin_price | 14-31-1 | 31.1 | 32.0 | -0.9 | +36.64 | 79.7 |  | keep collecting (45/50) |
| follow_move+pin_value | 37-30 | 55.2 | 50.1 | 5.1 | +2.45 | 3.7 |  | no edge shown yet |
| fd_juice+pin_value | 2-3 | 40.0 | 48.7 | -8.7 | -1.32 | -26.4 |  | keep collecting (5/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 330-261 | 55.8 | 5.9 | 4.2 |
| pin_value | close | 1h\|spread | 145-132 | 52.3 | 2.6 | -2.6 |
| pin_value | close | 1h\|total | 185-129 | 58.9 | 8.8 | 10.2 |
| pin_price | close | 1h | 33-98-3 | 25.2 | -7.5 | 12.7 |
| pin_price | close | 1h\|ml | 30-95-3 | 24.0 | -7.8 | 13.3 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.4 | 18.8 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | close | 1h | 555-557-17 | 49.9 | 1.2 | 1.1 |
| follow_move | close | 1h\|ml | 214-226-17 | 48.6 | 2.0 | 7.6 |
| follow_move | close | 1h\|spread | 154-130 | 54.2 | 3.9 | 4.2 |
| follow_move | close | 1h\|total | 187-201 | 48.2 | -1.7 | -8.7 |
| follow_move | close | 2h | 431-502 | 46.2 | -3.7 | -11.3 |
| follow_move | close | 2h OT game | 14-20 | 41.2 | -8.8 | -20.9 |
| follow_move | close | 2h no OT | 417-482 | 46.4 | -3.5 | -10.9 |
| follow_move | close | 2h\|spread | 141-155 | 47.6 | -2.4 | -8.4 |
| follow_move | close | 2h\|tt_away | 139-182 | 43.3 | -6.3 | -17.0 |
| follow_move | close | 2h\|tt_home | 151-165 | 47.8 | -2.2 | -8.2 |
| fd_juice | close | 1h | 18-14 | 56.2 | 5.9 | 3.4 |
| fd_juice | close | 1h\|spread | 15-12 | 55.6 | 5.2 | 2.2 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 142-149 | 48.8 | -1.4 | -10.9 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.7 | -21.3 |
| fd_juice | close | 2h no OT | 136-141 | 49.1 | -1.1 | -10.3 |
| fd_juice | close | 2h\|spread | 17-17 | 50.0 | -0.5 | -7.9 |
| fd_juice | close | 2h\|tt_away | 61-57 | 51.7 | 1.5 | -5.8 |
| fd_juice | close | 2h\|tt_home | 64-75 | 46.0 | -4.0 | -15.9 |
| follow_move+pin_price | close | 1h | 14-31-1 | 31.1 | -0.9 | 79.7 |
| follow_move+pin_value | close | 1h | 37-30 | 55.2 | 5.1 | 3.7 |
| fd_juice+pin_value | close | 1h | 2-3 | 40.0 | -8.7 | -26.4 |
| follow_move+pin_price | close | 1h\|ml | 13-31-1 | 29.5 | -2.0 | 79.2 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 1-2 | 33.3 | -14.5 | -38.4 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 47.8 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-20 | 53.5 | 3.6 | 0.7 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 141-128 | 52.4 | 2.4 | -2.2 |
| pin_value | early | 1h\|spread | 64-56 | 53.3 | 3.4 | -0.6 |
| pin_value | early | 1h\|total | 77-72 | 51.7 | 1.5 | -3.4 |
| pin_price | early | 1h | 16-55-2 | 22.5 | -9.7 | -12.7 |
| pin_price | early | 1h\|ml | 14-54-2 | 20.6 | -11.0 | -14.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 52.2 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | early | 1h | 171-138-6 | 55.3 | 5.1 | 6.8 |
| follow_move | early | 1h\|ml | 75-59-6 | 56.0 | 5.1 | 9.3 |
| follow_move | early | 1h\|spread | 50-29 | 63.3 | 13.4 | 21.9 |
| follow_move | early | 1h\|total | 46-50 | 47.9 | -1.9 | -9.1 |
| follow_move | early | 2h | 108-90 | 54.5 | 4.8 | 5.5 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.2 | 15.3 |
| follow_move | early | 2h no OT | 102-86 | 54.3 | 4.6 | 5.0 |
| follow_move | early | 2h\|spread | 31-24 | 56.4 | 6.7 | 8.6 |
| follow_move | early | 2h\|tt_away | 36-32 | 52.9 | 3.4 | 2.8 |
| follow_move | early | 2h\|tt_home | 41-34 | 54.7 | 4.7 | 5.7 |
| fd_juice | early | 1h | 3-4 | 42.9 | -7.0 | -21.0 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.6 | -26.1 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.6 | -8.4 |
| fd_juice | early | 2h | 36-57 | 38.7 | -11.1 | -29.4 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 47.2 | 88.5 |
| fd_juice | early | 2h no OT | 35-57 | 38.0 | -11.8 | -30.7 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 17-26 | 39.5 | -10.0 | -28.4 |
| fd_juice | early | 2h\|tt_home | 17-27 | 38.6 | -11.4 | -29.2 |
| follow_move+pin_value | early | 1h | 3-5 | 37.5 | -12.8 | -28.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 18.5 | 245.0 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 18.5 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.9 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-4 | 20.0 | -30.1 | -62.3 |
