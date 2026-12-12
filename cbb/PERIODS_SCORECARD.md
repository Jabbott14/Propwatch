# CBB period scorecard — halves and half team totals

Generated 2026-12-12 22:34 UTC. 3462 graded period markets (377 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2343 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.0% (n=1013)
- **total**: default side won 50.3% (n=688)
- **ml**: default side won 70.1% (n=605)
- **tt_home**: default side won 49.2% (n=571)
- **tt_away**: default side won 51.7% (n=561)
- **2h_tt_ot**: default side won 88.5% (n=52)
- **2h_tt_no_ot**: default side won 48.6% (n=1080)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 86-88 | 49.4 | 50.1 | -0.6 | -13.67 | -7.9 | 0.21 | no edge shown yet |
| pin_price | 9-32-2 | 22.0 | 32.5 | -10.5 | -22.13 | -51.5 | 0.63 | keep collecting (41/50) |
| follow_move | 173-157-6 | 52.4 | 49.1 | 3.3 | +15.87 | 4.7 | -0.05 | no edge shown yet |
| fd_juice | 32-38 | 45.7 | 50.6 | -4.9 | -11.18 | -16.0 | 0.39 | no edge shown yet |
| follow_move+pin_value | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-2 | 0.0 | 30.7 | -30.7 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.8 | 52.2 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 260-234 | 52.6 | 50.0 | 2.7 | -9.59 | -1.9 |  | no edge shown yet |
| pin_price | 29-79-3 | 26.9 | 32.7 | -5.9 | -10.8 | -9.7 |  | DROP: below break-even |
| follow_move | 866-899-15 | 49.1 | 49.5 | -0.5 | -92.89 | -5.2 |  | DROP: below break-even |
| fd_juice | 143-129 | 52.6 | 50.2 | 2.3 | -10.27 | -3.8 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.0 | 8.1 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 9-25 | 26.5 | 32.0 | -5.5 | +9.82 | 28.9 |  | keep collecting (34/50) |
| follow_move+pin_value | 26-25 | 51.0 | 50.3 | 0.7 | -2.31 | -4.5 |  | no edge shown yet |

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
| pin_value | 155-149 | 51.0 | 50.0 | 1.0 | -14.81 | -4.9 | 0.21 | no edge shown yet |
| pin_price | 18-59-2 | 23.4 | 31.2 | -7.8 | -11.27 | -14.3 | 0.58 | DROP: below break-even |
| follow_move | 308-273-9 | 53.0 | 50.1 | 2.9 | +13.82 | 2.3 | -0.05 | no edge shown yet |
| fd_juice | 49-67 | 42.2 | 50.1 | -7.9 | -26.25 | -22.6 | 0.29 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.9 | 3.4 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 403-343 | 54.0 | 49.9 | 4.1 | +5.59 | 0.7 |  | no edge shown yet |
| pin_price | 42-125-4 | 25.1 | 31.5 | -6.4 | +2.04 | 1.2 |  | DROP: below break-even |
| follow_move | 1247-1333-21 | 48.3 | 49.4 | -1.1 | -140.91 | -5.4 |  | DROP: below break-even |
| fd_juice | 202-204 | 49.8 | 50.2 | -0.4 | -36.42 | -9.0 |  | no edge shown yet |
| follow_move+pin_price | 15-36-1 | 29.4 | 30.8 | -1.4 | +32.62 | 62.7 |  | DROP: below break-even |
| follow_move+pin_value | 39-38 | 50.6 | 50.1 | 0.5 | -3.79 | -4.9 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.1 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 403-343 | 54.0 | 4.1 | 0.7 |
| pin_value | close | 1h\|spread | 182-166 | 52.3 | 2.5 | -2.8 |
| pin_value | close | 1h\|total | 221-177 | 55.5 | 5.5 | 3.9 |
| pin_price | close | 1h | 42-125-4 | 25.1 | -6.4 | 1.2 |
| pin_price | close | 1h\|ml | 37-121-4 | 23.4 | -7.0 | 0.7 |
| pin_price | close | 1h\|spread | 5-3 | 62.5 | 12.0 | 23.5 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.7 | -100.0 |
| follow_move | close | 1h | 692-702-21 | 49.6 | 0.7 | -1.5 |
| follow_move | close | 1h\|ml | 268-280-21 | 48.9 | 1.8 | 2.7 |
| follow_move | close | 1h\|spread | 190-161 | 54.1 | 3.9 | 4.2 |
| follow_move | close | 1h\|total | 234-261 | 47.3 | -2.7 | -10.4 |
| follow_move | close | 2h | 555-631 | 46.8 | -3.3 | -10.1 |
| follow_move | close | 2h OT game | 18-28 | 39.1 | -10.8 | -25.1 |
| follow_move | close | 2h no OT | 537-603 | 47.1 | -3.0 | -9.4 |
| follow_move | close | 2h\|spread | 184-195 | 48.5 | -1.6 | -6.6 |
| follow_move | close | 2h\|tt_away | 176-230 | 43.3 | -6.6 | -16.9 |
| follow_move | close | 2h\|tt_home | 195-206 | 48.6 | -1.5 | -6.4 |
| fd_juice | close | 1h | 21-16 | 56.8 | 6.4 | 4.2 |
| fd_juice | close | 1h\|spread | 18-14 | 56.2 | 5.9 | 3.3 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 181-188 | 49.1 | -1.1 | -10.3 |
| fd_juice | close | 2h OT game | 7-9 | 43.8 | -6.0 | -19.4 |
| fd_juice | close | 2h no OT | 174-179 | 49.3 | -0.9 | -9.9 |
| fd_juice | close | 2h\|spread | 24-20 | 54.5 | 4.4 | 0.3 |
| fd_juice | close | 2h\|tt_away | 79-76 | 51.0 | 0.8 | -6.9 |
| fd_juice | close | 2h\|tt_home | 78-92 | 45.9 | -4.3 | -16.1 |
| follow_move+pin_price | close | 1h | 15-36-1 | 29.4 | -1.4 | 62.7 |
| follow_move+pin_value | close | 1h | 39-38 | 50.6 | 0.5 | -4.9 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 8.0 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-36-1 | 26.5 | -3.4 | 61.3 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.2 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.0 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 25-28 | 47.2 | -2.8 | -11.2 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 155-149 | 51.0 | 1.0 | -4.9 |
| pin_value | early | 1h\|spread | 74-64 | 53.6 | 3.8 | -0.1 |
| pin_value | early | 1h\|total | 81-85 | 48.8 | -1.3 | -8.9 |
| pin_price | early | 1h | 18-59-2 | 23.4 | -7.8 | -14.3 |
| pin_price | early | 1h\|ml | 16-58-2 | 21.6 | -8.8 | -16.1 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 52.0 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.7 | -100.0 |
| follow_move | early | 1h | 186-170-9 | 52.2 | 2.1 | 0.7 |
| follow_move | early | 1h\|ml | 80-74-9 | 51.9 | 1.4 | 1.1 |
| follow_move | early | 1h\|spread | 53-37 | 58.9 | 9.0 | 13.6 |
| follow_move | early | 1h\|total | 53-59 | 47.3 | -2.6 | -10.2 |
| follow_move | early | 2h | 122-103 | 54.2 | 4.3 | 5.0 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.7 | 15.3 |
| follow_move | early | 2h no OT | 116-99 | 54.0 | 4.1 | 4.5 |
| follow_move | early | 2h\|spread | 34-28 | 54.8 | 5.0 | 5.6 |
| follow_move | early | 2h\|tt_away | 41-37 | 52.6 | 2.7 | 2.1 |
| follow_move | early | 2h\|tt_home | 47-38 | 55.3 | 5.3 | 7.1 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.4 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.3 | -8.4 |
| fd_juice | early | 2h | 45-63 | 41.7 | -8.5 | -23.7 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.3 | 88.5 |
| fd_juice | early | 2h no OT | 44-63 | 41.1 | -9.0 | -24.8 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 21-30 | 41.2 | -8.8 | -25.4 |
| fd_juice | early | 2h\|tt_home | 22-29 | 43.1 | -7.1 | -20.3 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 3.4 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 3.4 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
