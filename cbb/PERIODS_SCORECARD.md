# CBB period scorecard — halves and half team totals

Generated 2026-12-03 02:51 UTC. 2666 graded period markets (308 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1547 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.8% (n=779)
- **total**: default side won 50.6% (n=522)
- **ml**: default side won 67.8% (n=472)
- **tt_home**: default side won 50.2% (n=444)
- **tt_away**: default side won 52.6% (n=430)
- **2h_tt_ot**: default side won 85.4% (n=41)
- **2h_tt_no_ot**: default side won 49.7% (n=833)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 66-60 | 52.4 | 50.3 | 2.0 | -2.92 | -2.3 | 0.14 | no edge shown yet |
| pin_price | 6-24-2 | 20.0 | 35.4 | -15.4 | -17.1 | -53.4 | 0.58 | keep collecting (30/50) |
| follow_move | 141-107-3 | 56.9 | 49.3 | 7.6 | +36.73 | 14.6 | -0.04 | no edge shown yet |
| fd_juice | 21-32 | 39.6 | 50.2 | -10.6 | -14.62 | -27.6 | 0.47 | DROP: below break-even |
| follow_move+pin_value | 0-2 | 0.0 | 50.5 | -50.5 | -2.0 | -100.0 | 1.0 | keep collecting (2/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 172-140 | 55.1 | 50.1 | 5.0 | +8.77 | 2.8 |  | no edge shown yet |
| pin_price | 20-47-2 | 29.9 | 36.4 | -6.5 | +9.16 | 13.3 |  | DROP: below break-even |
| follow_move | 584-599-11 | 49.4 | 49.3 | 0.0 | -35.88 | -3.0 |  | DROP: below break-even |
| fd_juice | 93-87 | 51.7 | 50.3 | 1.4 | -10.22 | -5.7 |  | no edge shown yet |
| fd_juice+pin_value | 1-3 | 25.0 | 47.8 | -22.8 | -2.15 | -53.8 |  | keep collecting (4/50) |
| follow_move+pin_price | 8-18 | 30.8 | 35.7 | -4.9 | +15.84 | 60.9 |  | keep collecting (26/50) |
| follow_move+pin_value | 24-16 | 60.0 | 50.3 | 9.7 | +4.94 | 12.3 |  | keep collecting (40/50) |

# FIT (in-sample — this is the hypothesis)

## EARLY  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 69-61 | 53.1 | 49.9 | 3.1 | -1.14 | -0.9 | 0.22 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 10-27 | 27.0 | 28.9 | -1.8 | +17.16 | 46.4 | 0.59 | keep collecting (37/50) |
| follow_move | 135-116-3 | 53.8 | 51.5 | 2.3 | -2.06 | -0.8 | -0.04 | HYPOTHESIS (in-sample) -- no edge shown yet |
| fd_juice | 17-29 | 37.0 | 50.1 | -13.1 | -15.07 | -32.8 | 0.15 | keep collecting (46/50) |
| follow_move+pin_value | 3-3 | 50.0 | 50.1 | -0.1 | -0.29 | -4.9 | 0.17 | keep collecting (6/50) |
| follow_move+pin_price | 2-0 | 100.0 | 28.3 | 71.7 | +12.2 | 610.0 | 1.05 | keep collecting (2/50) |

## CLOSE  (fit)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 143-109 | 56.7 | 49.9 | 6.9 | +15.18 | 6.0 |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_price | 14-46-1 | 23.3 | 29.0 | -5.6 | +17.74 | 29.1 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | 381-434-6 | 46.7 | 49.3 | -2.5 | -48.02 | -5.8 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| fd_juice | 59-75 | 44.0 | 49.8 | -5.8 | -26.14 | -19.5 |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_price | 7-11-1 | 38.9 | 28.3 | 10.6 | +27.7 | 145.8 |  | keep collecting (18/50) |
| follow_move+pin_value | 13-13 | 50.0 | 49.9 | 0.1 | -1.48 | -5.7 |  | keep collecting (26/50) |

# Pooled (contaminated — mixes fit and forward)

## EARLY  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 135-121 | 52.7 | 50.1 | 2.7 | -4.07 | -1.6 | 0.18 | no edge shown yet |
| pin_price | 16-51-2 | 23.9 | 32.7 | -8.8 | +0.06 | 0.1 | 0.58 | DROP: below break-even |
| follow_move | 276-223-6 | 55.3 | 50.1 | 5.2 | +34.67 | 6.9 | -0.04 | no edge shown yet |
| fd_juice | 38-61 | 38.4 | 49.8 | -11.4 | -29.69 | -30.0 | 0.32 | DROP: below break-even |
| follow_move+pin_value | 3-5 | 37.5 | 50.4 | -12.9 | -2.29 | -28.6 | 0.38 | keep collecting (8/50) |
| follow_move+pin_price | 2-0 | 100.0 | 32.2 | 67.8 | +12.2 | 610.0 | 1.05 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 315-249 | 55.9 | 50.0 | 5.9 | +23.95 | 4.2 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 34-93-3 | 26.8 | 33.3 | -6.5 | +26.9 | 20.7 |  | DROP: below break-even |
| follow_move | 965-1033-17 | 48.3 | 49.3 | -1.0 | -83.9 | -4.2 |  | DROP: below break-even |
| fd_juice | 152-162 | 48.4 | 50.1 | -1.7 | -36.37 | -11.6 |  | no edge shown yet |
| follow_move+pin_price | 15-29-1 | 34.1 | 32.7 | 1.4 | +43.54 | 96.8 |  | keep collecting (44/50) |
| follow_move+pin_value | 37-29 | 56.1 | 50.1 | 6.0 | +3.45 | 5.2 |  | no edge shown yet |
| fd_juice+pin_value | 1-3 | 25.0 | 48.2 | -23.2 | -2.15 | -53.8 |  | keep collecting (4/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 315-249 | 55.9 | 5.9 | 4.2 |
| pin_value | close | 1h\|spread | 138-126 | 52.3 | 2.5 | -2.7 |
| pin_value | close | 1h\|total | 177-123 | 59.0 | 8.9 | 10.4 |
| pin_price | close | 1h | 34-93-3 | 26.8 | -6.5 | 20.7 |
| pin_price | close | 1h\|ml | 31-90-3 | 25.6 | -6.9 | 21.7 |
| pin_price | close | 1h\|spread | 3-2 | 60.0 | 10.4 | 18.8 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | close | 1h | 542-543-17 | 50.0 | 1.2 | 1.5 |
| follow_move | close | 1h\|ml | 208-221-17 | 48.5 | 1.8 | 8.1 |
| follow_move | close | 1h\|spread | 150-127 | 54.2 | 3.8 | 4.0 |
| follow_move | close | 1h\|total | 184-195 | 48.5 | -1.3 | -8.0 |
| follow_move | close | 2h | 423-490 | 46.3 | -3.6 | -11.0 |
| follow_move | close | 2h OT game | 14-20 | 41.2 | -8.9 | -20.9 |
| follow_move | close | 2h no OT | 409-470 | 46.5 | -3.4 | -10.7 |
| follow_move | close | 2h\|spread | 139-151 | 47.9 | -2.1 | -7.9 |
| follow_move | close | 2h\|tt_away | 136-178 | 43.3 | -6.3 | -17.0 |
| follow_move | close | 2h\|tt_home | 148-161 | 47.9 | -2.1 | -8.0 |
| fd_juice | close | 1h | 16-14 | 53.3 | 3.0 | -1.9 |
| fd_juice | close | 1h\|spread | 15-12 | 55.6 | 5.1 | 2.2 |
| fd_juice | close | 1h\|total | 1-2 | 33.3 | -16.1 | -38.9 |
| fd_juice | close | 2h | 136-148 | 47.9 | -2.2 | -12.6 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.8 | -21.3 |
| fd_juice | close | 2h no OT | 130-140 | 48.1 | -2.0 | -12.2 |
| fd_juice | close | 2h\|spread | 16-17 | 48.5 | -2.0 | -10.7 |
| fd_juice | close | 2h\|tt_away | 60-56 | 51.7 | 1.5 | -5.8 |
| fd_juice | close | 2h\|tt_home | 60-75 | 44.4 | -5.5 | -18.9 |
| follow_move+pin_price | close | 1h | 15-29-1 | 34.1 | 1.4 | 96.8 |
| follow_move+pin_value | close | 1h | 37-29 | 56.1 | 6.0 | 5.2 |
| fd_juice+pin_value | close | 1h | 1-3 | 25.0 | -23.2 | -53.8 |
| follow_move+pin_price | close | 1h\|ml | 14-29-1 | 32.6 | 0.4 | 96.7 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 1-2 | 33.3 | -14.4 | -38.4 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 47.8 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-19 | 54.8 | 4.9 | 3.1 |
| fd_juice+pin_value | close | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| pin_value | early | 1h | 135-121 | 52.7 | 2.7 | -1.6 |
| pin_value | early | 1h\|spread | 61-54 | 53.0 | 3.1 | -1.1 |
| pin_value | early | 1h\|total | 74-67 | 52.5 | 2.3 | -2.0 |
| pin_price | early | 1h | 16-51-2 | 23.9 | -8.8 | 0.1 |
| pin_price | early | 1h\|ml | 15-50-2 | 23.1 | -9.1 | 0.1 |
| pin_price | early | 1h\|spread | 1-0 | 100.0 | 52.2 | 98.0 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | early | 1h | 170-136-6 | 55.6 | 5.2 | 7.3 |
| follow_move | early | 1h\|ml | 75-58-6 | 56.4 | 5.5 | 10.1 |
| follow_move | early | 1h\|spread | 50-29 | 63.3 | 13.4 | 21.9 |
| follow_move | early | 1h\|total | 45-49 | 47.9 | -2.0 | -9.2 |
| follow_move | early | 2h | 106-87 | 54.9 | 5.1 | 6.2 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.2 | 15.3 |
| follow_move | early | 2h no OT | 100-83 | 54.6 | 4.9 | 5.7 |
| follow_move | early | 2h\|spread | 31-23 | 57.4 | 7.7 | 10.6 |
| follow_move | early | 2h\|tt_away | 35-30 | 53.8 | 4.2 | 4.4 |
| follow_move | early | 2h\|tt_home | 40-34 | 54.1 | 4.1 | 4.6 |
| fd_juice | early | 1h | 3-4 | 42.9 | -7.0 | -21.0 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.6 | -26.1 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.6 | -8.4 |
| fd_juice | early | 2h | 35-57 | 38.0 | -11.8 | -30.7 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 47.4 | 88.5 |
| fd_juice | early | 2h no OT | 34-57 | 37.4 | -12.4 | -32.0 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 17-26 | 39.5 | -10.0 | -28.4 |
| fd_juice | early | 2h\|tt_home | 16-27 | 37.2 | -12.7 | -31.8 |
| follow_move+pin_value | early | 1h | 3-5 | 37.5 | -12.9 | -28.6 |
| follow_move+pin_price | early | 1h | 2-0 | 100.0 | 67.8 | 610.0 |
| follow_move+pin_price | early | 1h\|ml | 2-0 | 100.0 | 67.8 | 610.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.9 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-4 | 20.0 | -30.1 | -62.3 |
