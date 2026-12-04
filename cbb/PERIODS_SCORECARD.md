# CBB period scorecard — halves and half team totals

Generated 2026-12-04 22:39 UTC. 2763 graded period markets (254 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1644 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.7% (n=811)
- **total**: default side won 50.5% (n=543)
- **ml**: default side won 68.6% (n=488)
- **tt_home**: default side won 50.1% (n=459)
- **tt_away**: default side won 53.2% (n=442)
- **2h_tt_ot**: default side won 85.4% (n=41)
- **2h_tt_no_ot**: default side won 50.0% (n=860)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 72-67 | 51.8 | 50.2 | 1.6 | -4.73 | -3.4 | 0.16 | no edge shown yet |
| pin_price | 7-28-2 | 20.0 | 34.2 | -14.2 | -20.14 | -54.4 | 0.51 | keep collecting (35/50) |
| follow_move | 147-113-4 | 56.5 | 49.1 | 7.5 | +36.34 | 13.8 | -0.03 | no edge shown yet |
| fd_juice | 23-32 | 41.8 | 50.3 | -8.4 | -12.83 | -23.3 | 0.45 | DROP: below break-even |
| follow_move+pin_value | 0-2 | 0.0 | 50.3 | -50.3 | -2.0 | -100.0 | 1.0 | keep collecting (2/50) |
| follow_move+pin_price | 0-1 | 0.0 | 33.4 | -33.4 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 190-154 | 55.2 | 50.1 | 5.1 | +10.2 | 3.0 |  | no edge shown yet |
| pin_price | 20-53-2 | 27.4 | 34.8 | -7.4 | +3.16 | 4.2 |  | DROP: below break-even |
| follow_move | 617-629-12 | 49.5 | 49.3 | 0.2 | -37.88 | -3.0 |  | DROP: below break-even |
| fd_juice | 102-88 | 53.7 | 50.3 | 3.4 | -3.49 | -1.8 |  | no edge shown yet |
| fd_juice+pin_value | 2-3 | 40.0 | 48.4 | -8.4 | -1.32 | -26.4 |  | keep collecting (5/50) |
| follow_move+pin_price | 8-21 | 27.6 | 34.1 | -6.5 | +12.84 | 44.3 |  | keep collecting (29/50) |
| follow_move+pin_value | 24-17 | 58.5 | 50.4 | 8.1 | +3.94 | 9.6 |  | keep collecting (41/50) |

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
| pin_value | 141-128 | 52.4 | 50.0 | 2.4 | -5.88 | -2.2 | 0.19 | no edge shown yet |
| pin_price | 16-55-2 | 22.5 | 32.1 | -9.5 | -9.28 | -12.7 | 0.51 | DROP: below break-even |
| follow_move | 282-229-7 | 55.2 | 50.0 | 5.2 | +34.28 | 6.6 | -0.04 | no edge shown yet |
| fd_juice | 40-61 | 39.6 | 49.8 | -10.2 | -27.9 | -27.6 | 0.32 | DROP: below break-even |
| follow_move+pin_value | 3-5 | 37.5 | 50.3 | -12.8 | -2.29 | -28.6 | 0.38 | keep collecting (8/50) |
| follow_move+pin_price | 1-1 | 50.0 | 31.4 | 18.6 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 333-263 | 55.9 | 50.0 | 5.9 | +25.37 | 4.3 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 33-99-3 | 25.0 | 32.5 | -7.5 | +16.0 | 11.9 |  | DROP: below break-even |
| follow_move | 998-1063-18 | 48.4 | 49.2 | -0.8 | -85.91 | -4.1 |  | DROP: below break-even |
| fd_juice | 161-163 | 49.7 | 50.2 | -0.5 | -29.64 | -9.1 |  | no edge shown yet |
| follow_move+pin_price | 14-32-1 | 30.4 | 31.8 | -1.4 | +35.64 | 75.8 |  | keep collecting (46/50) |
| follow_move+pin_value | 37-30 | 55.2 | 50.1 | 5.1 | +2.45 | 3.7 |  | no edge shown yet |
| fd_juice+pin_value | 2-3 | 40.0 | 48.6 | -8.6 | -1.32 | -26.4 |  | keep collecting (5/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 333-263 | 55.9 | 5.9 | 4.3 |
| pin_value | close | 1h\|spread | 146-134 | 52.1 | 2.3 | -3.0 |
| pin_value | close | 1h\|total | 187-129 | 59.2 | 9.1 | 10.7 |
| pin_price | close | 1h | 33-99-3 | 25.0 | -7.5 | 11.9 |
| pin_price | close | 1h\|ml | 30-96-3 | 23.8 | -7.8 | 12.4 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.5 | 18.8 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move | close | 1h | 559-559-18 | 50.0 | 1.3 | 1.2 |
| follow_move | close | 1h\|ml | 215-228-18 | 48.5 | 1.9 | 7.2 |
| follow_move | close | 1h\|spread | 156-130 | 54.5 | 4.2 | 4.8 |
| follow_move | close | 1h\|total | 188-201 | 48.3 | -1.6 | -8.4 |
| follow_move | close | 2h | 439-504 | 46.6 | -3.3 | -10.6 |
| follow_move | close | 2h OT game | 14-20 | 41.2 | -8.9 | -20.9 |
| follow_move | close | 2h no OT | 425-484 | 46.8 | -3.1 | -10.2 |
| follow_move | close | 2h\|spread | 144-156 | 48.0 | -2.1 | -7.8 |
| follow_move | close | 2h\|tt_away | 142-182 | 43.8 | -5.8 | -16.0 |
| follow_move | close | 2h\|tt_home | 153-166 | 48.0 | -2.0 | -7.8 |
| fd_juice | close | 1h | 18-14 | 56.2 | 5.9 | 3.4 |
| fd_juice | close | 1h\|spread | 15-12 | 55.6 | 5.1 | 2.2 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 143-149 | 49.0 | -1.2 | -10.5 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.7 | -21.3 |
| fd_juice | close | 2h no OT | 137-141 | 49.3 | -0.9 | -10.0 |
| fd_juice | close | 2h\|spread | 17-17 | 50.0 | -0.5 | -7.9 |
| fd_juice | close | 2h\|tt_away | 61-57 | 51.7 | 1.5 | -5.8 |
| fd_juice | close | 2h\|tt_home | 65-75 | 46.4 | -3.5 | -15.1 |
| follow_move+pin_price | close | 1h | 14-32-1 | 30.4 | -1.4 | 75.8 |
| follow_move+pin_value | close | 1h | 37-30 | 55.2 | 5.1 | 3.7 |
| fd_juice+pin_value | close | 1h | 2-3 | 40.0 | -8.6 | -26.4 |
| follow_move+pin_price | close | 1h\|ml | 13-32-1 | 28.9 | -2.5 | 75.3 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 1-2 | 33.3 | -14.4 | -38.4 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 47.7 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-20 | 53.5 | 3.6 | 0.7 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 141-128 | 52.4 | 2.4 | -2.2 |
| pin_value | early | 1h\|spread | 64-56 | 53.3 | 3.4 | -0.6 |
| pin_value | early | 1h\|total | 77-72 | 51.7 | 1.5 | -3.4 |
| pin_price | early | 1h | 16-55-2 | 22.5 | -9.5 | -12.7 |
| pin_price | early | 1h\|ml | 14-54-2 | 20.6 | -10.8 | -14.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 52.3 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move | early | 1h | 171-139-7 | 55.2 | 4.9 | 6.5 |
| follow_move | early | 1h\|ml | 75-60-7 | 55.6 | 4.9 | 8.5 |
| follow_move | early | 1h\|spread | 50-29 | 63.3 | 13.4 | 21.9 |
| follow_move | early | 1h\|total | 46-50 | 47.9 | -2.0 | -9.1 |
| follow_move | early | 2h | 111-90 | 55.2 | 5.5 | 6.8 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.0 | 15.3 |
| follow_move | early | 2h no OT | 105-86 | 55.0 | 5.3 | 6.4 |
| follow_move | early | 2h\|spread | 32-24 | 57.1 | 7.5 | 10.0 |
| follow_move | early | 2h\|tt_away | 37-32 | 53.6 | 4.1 | 4.1 |
| follow_move | early | 2h\|tt_home | 42-34 | 55.3 | 5.3 | 6.9 |
| fd_juice | early | 1h | 3-4 | 42.9 | -6.9 | -21.0 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.5 | -26.1 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.5 | -8.4 |
| fd_juice | early | 2h | 37-57 | 39.4 | -10.4 | -28.1 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 46.8 | 88.5 |
| fd_juice | early | 2h no OT | 36-57 | 38.7 | -11.0 | -29.4 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 17-26 | 39.5 | -9.9 | -28.4 |
| fd_juice | early | 2h\|tt_home | 18-27 | 40.0 | -10.0 | -26.4 |
| follow_move+pin_value | early | 1h | 3-5 | 37.5 | -12.8 | -28.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 18.6 | 245.0 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 18.6 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.9 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-4 | 20.0 | -30.1 | -62.3 |
