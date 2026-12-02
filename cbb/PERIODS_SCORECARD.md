# CBB period scorecard — halves and half team totals

Generated 2026-12-02 03:16 UTC. 2483 graded period markets (386 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1364 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.9% (n=718)
- **total**: default side won 50.6% (n=492)
- **ml**: default side won 67.4% (n=436)
- **tt_home**: default side won 50.1% (n=413)
- **tt_away**: default side won 52.3% (n=407)
- **2h_tt_ot**: default side won 85.4% (n=41)
- **2h_tt_no_ot**: default side won 49.4% (n=779)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 62-59 | 51.2 | 50.3 | 0.9 | -5.41 | -4.5 | 0.14 | no edge shown yet |
| pin_price | 5-23-2 | 17.9 | 36.5 | -18.7 | -17.52 | -58.4 | 0.71 | keep collecting (28/50) |
| follow_move | 135-97-3 | 58.2 | 49.4 | 8.8 | +40.94 | 17.4 | -0.05 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 20-32 | 38.5 | 50.3 | -11.9 | -15.45 | -29.7 | 0.5 | DROP: below break-even |
| follow_move+pin_value | 0-2 | 0.0 | 50.6 | -50.6 | -2.0 | -100.0 | 1.0 | keep collecting (2/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 151-124 | 54.9 | 50.1 | 4.8 | +6.66 | 2.4 |  | no edge shown yet |
| pin_price | 16-43-2 | 27.1 | 37.0 | -9.9 | +8.52 | 14.0 |  | DROP: below break-even |
| follow_move | 518-524-9 | 49.7 | 49.5 | 0.2 | -21.56 | -2.1 |  | DROP: below break-even |
| fd_juice | 80-78 | 50.6 | 50.3 | 0.3 | -11.85 | -7.5 |  | no edge shown yet |
| fd_juice+pin_value | 1-2 | 33.3 | 48.1 | -14.8 | -1.15 | -38.4 |  | keep collecting (3/50) |
| follow_move+pin_price | 7-16 | 30.4 | 36.1 | -5.7 | +16.86 | 73.3 |  | keep collecting (23/50) |
| follow_move+pin_value | 21-14 | 60.0 | 50.2 | 9.8 | +4.31 | 12.3 |  | keep collecting (35/50) |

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
| pin_value | 131-120 | 52.2 | 50.1 | 2.1 | -6.55 | -2.6 | 0.18 | no edge shown yet |
| pin_price | 15-50-2 | 23.1 | 33.1 | -10.0 | -0.36 | -0.5 | 0.64 | DROP: below break-even |
| follow_move | 270-213-6 | 55.9 | 50.2 | 5.7 | +38.88 | 8.0 | -0.05 | PROMOTE: beats break-even and its own base rate |
| fd_juice | 37-61 | 37.8 | 49.9 | -12.1 | -30.52 | -31.1 | 0.34 | DROP: below break-even |
| follow_move+pin_value | 3-5 | 37.5 | 50.3 | -12.8 | -2.29 | -28.6 | 0.38 | keep collecting (8/50) |
| follow_move+pin_price | 2-0 | 100.0 | 32.6 | 67.4 | +12.2 | 610.0 | 1.05 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 294-233 | 55.8 | 50.0 | 5.8 | +21.83 | 4.1 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 30-89-3 | 25.2 | 33.4 | -8.2 | +26.26 | 21.5 |  | DROP: below break-even |
| follow_move | 899-958-15 | 48.4 | 49.4 | -1.0 | -69.58 | -3.7 |  | DROP: below break-even |
| fd_juice | 139-153 | 47.6 | 50.1 | -2.5 | -37.99 | -13.0 |  | DROP: below break-even |
| follow_move+pin_price | 14-27-1 | 34.1 | 32.6 | 1.6 | +44.56 | 106.1 |  | keep collecting (41/50) |
| follow_move+pin_value | 34-27 | 55.7 | 50.0 | 5.7 | +2.83 | 4.6 |  | no edge shown yet |
| fd_juice+pin_value | 1-2 | 33.3 | 48.4 | -15.1 | -1.15 | -38.4 |  | keep collecting (3/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 294-233 | 55.8 | 5.8 | 4.1 |
| pin_value | close | 1h\|spread | 128-116 | 52.5 | 2.7 | -2.3 |
| pin_value | close | 1h\|total | 166-117 | 58.7 | 8.5 | 9.7 |
| pin_price | close | 1h | 30-89-3 | 25.2 | -8.2 | 21.5 |
| pin_price | close | 1h\|ml | 29-86-3 | 25.2 | -7.7 | 24.0 |
| pin_price | close | 1h\|spread | 1-2 | 33.3 | -14.6 | -34.0 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | close | 1h | 508-498-15 | 50.5 | 1.6 | 3.0 |
| follow_move | close | 1h\|ml | 196-198-15 | 49.7 | 2.6 | 11.8 |
| follow_move | close | 1h\|spread | 140-118 | 54.3 | 4.0 | 4.1 |
| follow_move | close | 1h\|total | 172-182 | 48.6 | -1.3 | -7.9 |
| follow_move | close | 2h | 391-460 | 45.9 | -4.0 | -11.8 |
| follow_move | close | 2h OT game | 14-20 | 41.2 | -8.8 | -20.9 |
| follow_move | close | 2h no OT | 377-440 | 46.1 | -3.8 | -11.4 |
| follow_move | close | 2h\|spread | 125-141 | 47.0 | -3.1 | -9.8 |
| follow_move | close | 2h\|tt_away | 131-166 | 44.1 | -5.6 | -15.5 |
| follow_move | close | 2h\|tt_home | 135-153 | 46.9 | -3.1 | -9.9 |
| fd_juice | close | 1h | 15-13 | 53.6 | 3.1 | -1.5 |
| fd_juice | close | 1h\|spread | 14-11 | 56.0 | 5.4 | 3.0 |
| fd_juice | close | 1h\|total | 1-2 | 33.3 | -16.1 | -38.9 |
| fd_juice | close | 2h | 124-140 | 47.0 | -3.1 | -14.2 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.8 | -21.3 |
| fd_juice | close | 2h no OT | 118-132 | 47.2 | -2.9 | -13.8 |
| fd_juice | close | 2h\|spread | 14-15 | 48.3 | -1.9 | -10.9 |
| fd_juice | close | 2h\|tt_away | 57-53 | 51.8 | 1.6 | -5.6 |
| fd_juice | close | 2h\|tt_home | 53-72 | 42.4 | -7.6 | -22.6 |
| follow_move+pin_price | close | 1h | 14-27-1 | 34.1 | 1.6 | 106.1 |
| follow_move+pin_value | close | 1h | 34-27 | 55.7 | 5.7 | 4.6 |
| fd_juice+pin_value | close | 1h | 1-2 | 33.3 | -15.1 | -38.4 |
| follow_move+pin_price | close | 1h\|ml | 14-27-1 | 34.1 | 1.6 | 106.1 |
| follow_move+pin_value | close | 1h\|spread | 13-9 | 59.1 | 8.7 | 10.4 |
| fd_juice+pin_value | close | 1h\|spread | 1-1 | 50.0 | 2.1 | -7.7 |
| follow_move+pin_value | close | 1h\|total | 21-18 | 53.8 | 4.0 | 1.4 |
| fd_juice+pin_value | close | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| pin_value | early | 1h | 131-120 | 52.2 | 2.1 | -2.6 |
| pin_value | early | 1h\|spread | 59-54 | 52.2 | 2.3 | -2.7 |
| pin_value | early | 1h\|total | 72-66 | 52.2 | 1.9 | -2.6 |
| pin_price | early | 1h | 15-50-2 | 23.1 | -10.0 | -0.5 |
| pin_price | early | 1h\|ml | 14-49-2 | 22.2 | -10.3 | -0.5 |
| pin_price | early | 1h\|spread | 1-0 | 100.0 | 52.1 | 98.0 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | early | 1h | 168-128-6 | 56.8 | 6.3 | 9.5 |
| follow_move | early | 1h\|ml | 74-54-6 | 57.8 | 6.5 | 12.7 |
| follow_move | early | 1h\|spread | 49-27 | 64.5 | 14.7 | 24.1 |
| follow_move | early | 1h\|total | 45-47 | 48.9 | -0.9 | -7.3 |
| follow_move | early | 2h | 102-85 | 54.5 | 4.7 | 5.4 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.3 | 15.3 |
| follow_move | early | 2h no OT | 96-81 | 54.2 | 4.5 | 4.9 |
| follow_move | early | 2h\|spread | 30-22 | 57.7 | 8.0 | 11.1 |
| follow_move | early | 2h\|tt_away | 34-29 | 54.0 | 4.3 | 4.6 |
| follow_move | early | 2h\|tt_home | 38-34 | 52.8 | 2.8 | 2.1 |
| fd_juice | early | 1h | 3-4 | 42.9 | -7.0 | -21.0 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.6 | -26.1 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.6 | -8.4 |
| fd_juice | early | 2h | 34-57 | 37.4 | -12.5 | -31.9 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 47.7 | 88.5 |
| fd_juice | early | 2h no OT | 33-57 | 36.7 | -13.2 | -33.3 |
| fd_juice | early | 2h\|spread | 1-4 | 20.0 | -31.3 | -63.1 |
| fd_juice | early | 2h\|tt_away | 17-26 | 39.5 | -10.1 | -28.4 |
| fd_juice | early | 2h\|tt_home | 16-27 | 37.2 | -12.8 | -31.8 |
| follow_move+pin_value | early | 1h | 3-5 | 37.5 | -12.8 | -28.6 |
| follow_move+pin_price | early | 1h | 2-0 | 100.0 | 67.4 | 610.0 |
| follow_move+pin_price | early | 1h\|ml | 2-0 | 100.0 | 67.4 | 610.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-4 | 20.0 | -30.1 | -62.3 |
