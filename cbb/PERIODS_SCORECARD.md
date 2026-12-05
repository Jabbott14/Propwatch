# CBB period scorecard — halves and half team totals

Generated 2026-12-05 08:11 UTC. 2804 graded period markets (248 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1685 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.9% (n=823)
- **total**: default side won 50.5% (n=549)
- **ml**: default side won 68.2% (n=497)
- **tt_home**: default side won 49.8% (n=464)
- **tt_away**: default side won 52.5% (n=451)
- **2h_tt_ot**: default side won 85.7% (n=42)
- **2h_tt_no_ot**: default side won 49.5% (n=873)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 72-67 | 51.8 | 50.2 | 1.6 | -4.73 | -3.4 | 0.16 | no edge shown yet |
| pin_price | 7-28-2 | 20.0 | 34.9 | -14.9 | -20.14 | -54.4 | 0.51 | keep collecting (35/50) |
| follow_move | 148-117-4 | 55.8 | 49.1 | 6.7 | +33.31 | 12.4 | -0.03 | no edge shown yet |
| fd_juice | 23-33 | 41.1 | 50.4 | -9.3 | -13.83 | -24.7 | 0.43 | DROP: below break-even |
| follow_move+pin_value | 0-2 | 0.0 | 50.3 | -50.3 | -2.0 | -100.0 | 1.0 | keep collecting (2/50) |
| follow_move+pin_price | 0-1 | 0.0 | 34.1 | -34.1 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 194-156 | 55.4 | 50.1 | 5.3 | +11.64 | 3.3 |  | no edge shown yet |
| pin_price | 20-53-2 | 27.4 | 35.4 | -8.0 | +3.16 | 4.2 |  | DROP: below break-even |
| follow_move | 635-647-12 | 49.5 | 49.4 | 0.1 | -40.01 | -3.1 |  | DROP: below break-even |
| fd_juice | 104-88 | 54.2 | 50.3 | 3.9 | -1.77 | -0.9 |  | no edge shown yet |
| fd_juice+pin_value | 2-3 | 40.0 | 48.5 | -8.5 | -1.32 | -26.4 |  | keep collecting (5/50) |
| follow_move+pin_price | 8-21 | 27.6 | 34.7 | -7.2 | +12.84 | 44.3 |  | keep collecting (29/50) |
| follow_move+pin_value | 24-18 | 57.1 | 50.3 | 6.8 | +2.94 | 7.0 |  | keep collecting (42/50) |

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
| pin_price | 16-55-2 | 22.5 | 32.5 | -10.0 | -9.28 | -12.7 | 0.51 | DROP: below break-even |
| follow_move | 283-233-7 | 54.8 | 50.0 | 4.8 | +31.26 | 6.0 | -0.04 | no edge shown yet |
| fd_juice | 40-62 | 39.2 | 49.9 | -10.7 | -28.9 | -28.3 | 0.3 | DROP: below break-even |
| follow_move+pin_value | 3-5 | 37.5 | 50.3 | -12.8 | -2.29 | -28.6 | 0.38 | keep collecting (8/50) |
| follow_move+pin_price | 1-1 | 50.0 | 31.8 | 18.2 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 337-265 | 56.0 | 50.0 | 6.0 | +26.81 | 4.5 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 33-99-3 | 25.0 | 32.9 | -7.9 | +16.0 | 11.9 |  | DROP: below break-even |
| follow_move | 1016-1081-18 | 48.5 | 49.3 | -0.9 | -88.03 | -4.2 |  | DROP: below break-even |
| fd_juice | 163-163 | 50.0 | 50.2 | -0.2 | -27.92 | -8.6 |  | no edge shown yet |
| follow_move+pin_price | 14-32-1 | 30.4 | 32.2 | -1.8 | +35.64 | 75.8 |  | keep collecting (46/50) |
| follow_move+pin_value | 37-31 | 54.4 | 50.1 | 4.3 | +1.45 | 2.1 |  | no edge shown yet |
| fd_juice+pin_value | 2-3 | 40.0 | 48.7 | -8.7 | -1.32 | -26.4 |  | keep collecting (5/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 337-265 | 56.0 | 6.0 | 4.5 |
| pin_value | close | 1h\|spread | 149-134 | 52.7 | 2.8 | -2.1 |
| pin_value | close | 1h\|total | 188-131 | 58.9 | 8.8 | 10.2 |
| pin_price | close | 1h | 33-99-3 | 25.0 | -7.9 | 11.9 |
| pin_price | close | 1h\|ml | 30-96-3 | 23.8 | -8.3 | 12.4 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.4 | 18.8 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move | close | 1h | 569-569-18 | 50.0 | 1.2 | 1.1 |
| follow_move | close | 1h\|ml | 219-233-18 | 48.5 | 1.7 | 6.6 |
| follow_move | close | 1h\|spread | 159-133 | 54.5 | 4.2 | 4.6 |
| follow_move | close | 1h\|total | 191-203 | 48.5 | -1.4 | -8.1 |
| follow_move | close | 2h | 447-512 | 46.6 | -3.3 | -10.5 |
| follow_move | close | 2h OT game | 15-20 | 42.9 | -7.2 | -17.6 |
| follow_move | close | 2h no OT | 432-492 | 46.8 | -3.2 | -10.2 |
| follow_move | close | 2h\|spread | 145-159 | 47.7 | -2.4 | -8.3 |
| follow_move | close | 2h\|tt_away | 145-186 | 43.8 | -5.9 | -16.0 |
| follow_move | close | 2h\|tt_home | 157-167 | 48.5 | -1.6 | -6.9 |
| fd_juice | close | 1h | 18-14 | 56.2 | 5.9 | 3.4 |
| fd_juice | close | 1h\|spread | 15-12 | 55.6 | 5.2 | 2.2 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 145-149 | 49.3 | -0.8 | -9.9 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.8 | -21.3 |
| fd_juice | close | 2h no OT | 139-141 | 49.6 | -0.5 | -9.3 |
| fd_juice | close | 2h\|spread | 17-17 | 50.0 | -0.5 | -7.9 |
| fd_juice | close | 2h\|tt_away | 63-57 | 52.5 | 2.4 | -4.3 |
| fd_juice | close | 2h\|tt_home | 65-75 | 46.4 | -3.6 | -15.1 |
| follow_move+pin_price | close | 1h | 14-32-1 | 30.4 | -1.8 | 75.8 |
| follow_move+pin_value | close | 1h | 37-31 | 54.4 | 4.3 | 2.1 |
| fd_juice+pin_value | close | 1h | 2-3 | 40.0 | -8.7 | -26.4 |
| follow_move+pin_price | close | 1h\|ml | 13-32-1 | 28.9 | -2.9 | 75.3 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 1-2 | 33.3 | -14.5 | -38.4 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 47.9 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-21 | 52.3 | 2.4 | -1.6 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 141-128 | 52.4 | 2.4 | -2.2 |
| pin_value | early | 1h\|spread | 64-56 | 53.3 | 3.4 | -0.6 |
| pin_value | early | 1h\|total | 77-72 | 51.7 | 1.5 | -3.4 |
| pin_price | early | 1h | 16-55-2 | 22.5 | -10.0 | -12.7 |
| pin_price | early | 1h\|ml | 14-54-2 | 20.6 | -11.2 | -14.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 52.1 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.5 | -100.0 |
| follow_move | early | 1h | 171-142-7 | 54.6 | 4.4 | 5.5 |
| follow_move | early | 1h\|ml | 75-62-7 | 54.7 | 4.1 | 7.0 |
| follow_move | early | 1h\|spread | 50-30 | 62.5 | 12.7 | 20.4 |
| follow_move | early | 1h\|total | 46-50 | 47.9 | -2.0 | -9.1 |
| follow_move | early | 2h | 112-91 | 55.2 | 5.4 | 6.8 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.3 | 15.3 |
| follow_move | early | 2h no OT | 106-87 | 54.9 | 5.2 | 6.3 |
| follow_move | early | 2h\|spread | 32-24 | 57.1 | 7.4 | 10.0 |
| follow_move | early | 2h\|tt_away | 38-33 | 53.5 | 3.9 | 4.0 |
| follow_move | early | 2h\|tt_home | 42-34 | 55.3 | 5.3 | 6.9 |
| fd_juice | early | 1h | 3-4 | 42.9 | -7.0 | -21.0 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.6 | -26.1 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.5 | -8.4 |
| fd_juice | early | 2h | 37-58 | 38.9 | -10.9 | -28.9 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 47.5 | 88.5 |
| fd_juice | early | 2h no OT | 36-58 | 38.3 | -11.6 | -30.1 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 17-26 | 39.5 | -10.1 | -28.4 |
| fd_juice | early | 2h\|tt_home | 18-28 | 39.1 | -10.9 | -28.0 |
| follow_move+pin_value | early | 1h | 3-5 | 37.5 | -12.8 | -28.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 18.2 | 245.0 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 18.2 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-4 | 20.0 | -30.1 | -62.3 |
