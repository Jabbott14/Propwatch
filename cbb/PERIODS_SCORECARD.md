# CBB period scorecard — halves and half team totals

Generated 2027-01-01 23:56 UTC. 4933 graded period markets (440 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3814 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.4% (n=1439)
- **total**: default side won 49.5% (n=986)
- **ml**: default side won 71.3% (n=858)
- **tt_home**: default side won 50.7% (n=812)
- **tt_away**: default side won 52.3% (n=803)
- **2h_tt_ot**: default side won 86.8% (n=68)
- **2h_tt_no_ot**: default side won 50.0% (n=1547)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 147-137 | 51.8 | 49.9 | 1.9 | -9.77 | -3.4 | 0.25 | no edge shown yet |
| pin_price | 17-58-4 | 22.7 | 31.3 | -8.7 | -31.87 | -40.3 | 0.57 | no edge shown yet |
| follow_move | 239-220-7 | 52.1 | 49.6 | 2.4 | +9.75 | 2.1 | -0.1 | no edge shown yet |
| fd_juice | 42-48 | 46.7 | 50.1 | -3.5 | -12.51 | -13.9 | 0.29 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.6 | -49.6 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 28.8 | -28.8 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 409-369 | 52.6 | 49.8 | 2.7 | -16.04 | -2.1 |  | no edge shown yet |
| pin_price | 48-133-7 | 26.5 | 31.3 | -4.8 | -11.79 | -6.3 |  | no edge shown yet |
| follow_move | 1411-1489-25 | 48.7 | 49.6 | -0.9 | -179.89 | -6.2 |  | DROP: below break-even |
| fd_juice | 226-209 | 52.0 | 50.1 | 1.8 | -21.12 | -4.9 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.5 | 6.0 | +0.15 | 1.7 |  | keep collecting (9/50) |
| follow_move+pin_price | 15-43-2 | 25.9 | 30.7 | -4.8 | +11.18 | 18.6 |  | no edge shown yet |
| follow_move+pin_value | 42-37 | 53.2 | 50.0 | 3.1 | -0.3 | -0.4 |  | no edge shown yet |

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
| pin_value | 216-198 | 52.2 | 49.9 | 2.3 | -10.91 | -2.6 | 0.24 | no edge shown yet |
| pin_price | 26-85-4 | 23.4 | 30.6 | -7.2 | -21.01 | -18.3 | 0.55 | no edge shown yet |
| follow_move | 374-336-10 | 52.7 | 50.2 | 2.4 | +7.69 | 1.1 | -0.08 | no edge shown yet |
| fd_juice | 59-77 | 43.4 | 49.9 | -6.5 | -27.58 | -20.3 | 0.24 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.1 | -20.1 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 28.7 | 4.7 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.4 | 51.6 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 552-478 | 53.6 | 49.9 | 3.7 | -0.86 | -0.1 |  | no edge shown yet |
| pin_price | 61-179-8 | 25.4 | 30.7 | -5.3 | +1.05 | 0.4 |  | no edge shown yet |
| follow_move | 1792-1923-31 | 48.2 | 49.5 | -1.2 | -227.91 | -6.1 |  | DROP: below break-even |
| fd_juice | 285-284 | 50.1 | 50.1 | 0.0 | -47.27 | -8.3 |  | DROP: below break-even |
| follow_move+pin_price | 21-54-3 | 28.0 | 30.2 | -2.2 | +33.98 | 43.6 |  | no edge shown yet |
| follow_move+pin_value | 55-50 | 52.4 | 50.1 | 2.3 | -1.78 | -1.7 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.6 | 6.0 | +0.15 | 1.7 |  | keep collecting (9/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 552-478 | 53.6 | 3.7 | -0.1 |
| pin_value | close | 1h\|spread | 248-232 | 51.7 | 1.8 | -4.1 |
| pin_value | close | 1h\|total | 304-246 | 55.3 | 5.4 | 3.4 |
| pin_price | close | 1h | 61-179-8 | 25.4 | -5.3 | 0.4 |
| pin_price | close | 1h\|ml | 55-172-8 | 24.2 | -5.4 | 0.9 |
| pin_price | close | 1h\|spread | 6-5 | 54.5 | 4.1 | 7.7 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -50.5 | -100.0 |
| follow_move | close | 1h | 976-1031-31 | 48.6 | -0.4 | -4.4 |
| follow_move | close | 1h\|ml | 371-410-31 | 47.5 | 0.2 | -2.1 |
| follow_move | close | 1h\|spread | 257-243 | 51.4 | 1.3 | -1.0 |
| follow_move | close | 1h\|total | 348-378 | 47.9 | -2.1 | -9.2 |
| follow_move | close | 2h | 816-892 | 47.8 | -2.2 | -8.1 |
| follow_move | close | 2h OT game | 26-32 | 44.8 | -5.0 | -14.3 |
| follow_move | close | 2h no OT | 790-860 | 47.9 | -2.1 | -7.9 |
| follow_move | close | 2h\|spread | 265-281 | 48.5 | -1.5 | -6.8 |
| follow_move | close | 2h\|tt_away | 261-314 | 45.4 | -4.7 | -12.8 |
| follow_move | close | 2h\|tt_home | 290-297 | 49.4 | -0.5 | -4.8 |
| fd_juice | close | 1h | 29-23 | 55.8 | 5.5 | 2.3 |
| fd_juice | close | 1h\|spread | 25-18 | 58.1 | 7.8 | 6.7 |
| fd_juice | close | 1h\|total | 4-5 | 44.4 | -5.4 | -18.8 |
| fd_juice | close | 2h | 256-261 | 49.5 | -0.5 | -9.4 |
| fd_juice | close | 2h OT game | 15-12 | 55.6 | 5.3 | 2.6 |
| fd_juice | close | 2h no OT | 241-249 | 49.2 | -0.9 | -10.0 |
| fd_juice | close | 2h\|spread | 35-29 | 54.7 | 4.5 | 0.5 |
| fd_juice | close | 2h\|tt_away | 111-117 | 48.7 | -1.5 | -11.0 |
| fd_juice | close | 2h\|tt_home | 110-115 | 48.9 | -1.0 | -10.5 |
| follow_move+pin_price | close | 1h | 21-54-3 | 28.0 | -2.2 | 43.6 |
| follow_move+pin_value | close | 1h | 55-50 | 52.4 | 2.3 | -1.7 |
| fd_juice+pin_value | close | 1h | 5-4 | 55.6 | 6.0 | 1.7 |
| follow_move+pin_price | close | 1h\|ml | 19-53-3 | 26.4 | -2.9 | 44.0 |
| follow_move+pin_value | close | 1h\|spread | 18-11 | 62.1 | 11.7 | 16.3 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.2 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-1 | 66.7 | 15.0 | 32.0 |
| follow_move+pin_value | close | 1h\|total | 37-39 | 48.7 | -1.2 | -8.6 |
| fd_juice+pin_value | close | 1h\|total | 1-2 | 33.3 | -16.5 | -38.9 |
| pin_value | early | 1h | 216-198 | 52.2 | 2.3 | -2.6 |
| pin_value | early | 1h\|spread | 105-82 | 56.1 | 6.2 | 4.5 |
| pin_value | early | 1h\|total | 111-116 | 48.9 | -0.9 | -8.6 |
| pin_price | early | 1h | 26-85-4 | 23.4 | -7.2 | -18.3 |
| pin_price | early | 1h\|ml | 22-83-4 | 21.0 | -8.5 | -21.0 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.5 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -17.2 | -35.2 |
| follow_move | early | 1h | 229-207-10 | 52.5 | 2.1 | 0.2 |
| follow_move | early | 1h\|ml | 98-89-10 | 52.4 | 1.4 | -0.5 |
| follow_move | early | 1h\|spread | 65-48 | 57.5 | 7.6 | 11.1 |
| follow_move | early | 1h\|total | 66-70 | 48.5 | -1.6 | -7.8 |
| follow_move | early | 2h | 145-129 | 52.9 | 3.0 | 2.5 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.7 | 22.7 |
| follow_move | early | 2h no OT | 138-125 | 52.5 | 2.6 | 1.7 |
| follow_move | early | 2h\|spread | 41-35 | 53.9 | 4.1 | 3.8 |
| follow_move | early | 2h\|tt_away | 52-46 | 53.1 | 3.2 | 3.2 |
| follow_move | early | 2h\|tt_home | 52-48 | 52.0 | 2.0 | 0.9 |
| fd_juice | early | 1h | 6-4 | 60.0 | 10.5 | 10.3 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.5 | -7.9 |
| fd_juice | early | 1h\|total | 3-1 | 75.0 | 25.5 | 37.5 |
| fd_juice | early | 2h | 53-73 | 42.1 | -7.9 | -22.7 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 47.9 | 85.1 |
| fd_juice | early | 2h no OT | 50-73 | 40.7 | -9.2 | -25.3 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.3 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 26-33 | 44.1 | -5.7 | -18.3 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.1 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.7 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.6 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.7 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.6 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.6 | -73.1 |
