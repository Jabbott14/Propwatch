# CBB period scorecard — halves and half team totals

Generated 2026-12-08 23:41 UTC. 3049 graded period markets (296 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1930 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.2% (n=892)
- **total**: default side won 50.7% (n=605)
- **ml**: default side won 69.0% (n=536)
- **tt_home**: default side won 49.7% (n=503)
- **tt_away**: default side won 52.3% (n=493)
- **2h_tt_ot**: default side won 86.7% (n=45)
- **2h_tt_no_ot**: default side won 49.3% (n=951)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-81 | 50.0 | 50.2 | -0.2 | -10.99 | -6.8 | 0.18 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 34.3 | -10.6 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 156-136-4 | 53.4 | 49.1 | 4.3 | +20.02 | 6.8 | -0.03 | no edge shown yet |
| fd_juice | 26-36 | 41.9 | 50.5 | -8.6 | -14.35 | -23.1 | 0.4 | DROP: below break-even |
| follow_move+pin_value | 0-3 | 0.0 | 50.3 | -50.3 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 32.5 | -32.5 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 229-190 | 54.7 | 50.1 | 4.5 | +7.76 | 1.9 |  | no edge shown yet |
| pin_price | 25-66-2 | 27.5 | 34.5 | -7.0 | -3.27 | -3.5 |  | DROP: below break-even |
| follow_move | 707-737-12 | 49.0 | 49.4 | -0.4 | -69.17 | -4.8 |  | DROP: below break-even |
| fd_juice | 121-101 | 54.5 | 50.2 | 4.3 | -0.67 | -0.3 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 8-22 | 26.7 | 33.2 | -6.5 | +11.84 | 39.5 |  | keep collecting (30/50) |
| follow_move+pin_value | 24-20 | 54.5 | 50.1 | 4.4 | +0.94 | 2.1 |  | keep collecting (44/50) |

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
| pin_value | 150-142 | 51.4 | 50.1 | 1.3 | -12.13 | -4.2 | 0.2 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 32.2 | -7.9 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 291-252-7 | 53.6 | 50.1 | 3.5 | +17.96 | 3.3 | -0.03 | no edge shown yet |
| fd_juice | 43-65 | 39.8 | 50.0 | -10.2 | -29.42 | -27.2 | 0.3 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 31.0 | 19.0 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 372-299 | 55.4 | 50.0 | 5.4 | +22.94 | 3.4 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 38-112-3 | 25.3 | 32.5 | -7.2 | +9.57 | 6.3 |  | DROP: below break-even |
| follow_move | 1088-1171-18 | 48.2 | 49.3 | -1.2 | -117.19 | -5.1 |  | DROP: below break-even |
| fd_juice | 180-176 | 50.6 | 50.1 | 0.4 | -26.81 | -7.5 |  | no edge shown yet |
| follow_move+pin_price | 14-33-1 | 29.8 | 31.4 | -1.6 | +34.64 | 72.2 |  | keep collecting (47/50) |
| follow_move+pin_value | 37-33 | 52.9 | 50.0 | 2.8 | -0.55 | -0.8 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 7.9 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 372-299 | 55.4 | 5.4 | 3.4 |
| pin_value | close | 1h\|spread | 168-147 | 53.3 | 3.5 | -0.8 |
| pin_value | close | 1h\|total | 204-152 | 57.3 | 7.1 | 7.2 |
| pin_price | close | 1h | 38-112-3 | 25.3 | -7.2 | 6.3 |
| pin_price | close | 1h\|ml | 34-108-3 | 23.9 | -7.6 | 6.7 |
| pin_price | close | 1h\|spread | 4-3 | 57.1 | 6.9 | 12.9 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.3 | -100.0 |
| follow_move | close | 1h | 605-610-18 | 49.8 | 1.0 | -0.1 |
| follow_move | close | 1h\|ml | 233-248-18 | 48.4 | 1.6 | 4.7 |
| follow_move | close | 1h\|spread | 166-138 | 54.6 | 4.3 | 5.0 |
| follow_move | close | 1h\|total | 206-224 | 47.9 | -1.9 | -9.2 |
| follow_move | close | 2h | 483-561 | 46.3 | -3.7 | -11.1 |
| follow_move | close | 2h OT game | 17-21 | 44.7 | -5.3 | -14.5 |
| follow_move | close | 2h no OT | 466-540 | 46.3 | -3.7 | -11.0 |
| follow_move | close | 2h\|spread | 159-172 | 48.0 | -2.1 | -7.7 |
| follow_move | close | 2h\|tt_away | 155-205 | 43.1 | -6.8 | -17.4 |
| follow_move | close | 2h\|tt_home | 169-184 | 47.9 | -2.2 | -7.9 |
| fd_juice | close | 1h | 21-15 | 58.3 | 8.1 | 7.1 |
| fd_juice | close | 1h\|spread | 18-13 | 58.1 | 7.8 | 6.7 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 159-161 | 49.7 | -0.4 | -9.2 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.8 | -21.3 |
| fd_juice | close | 2h no OT | 153-153 | 50.0 | -0.2 | -8.6 |
| fd_juice | close | 2h\|spread | 20-17 | 54.1 | 3.7 | -0.6 |
| fd_juice | close | 2h\|tt_away | 71-62 | 53.4 | 3.3 | -2.6 |
| fd_juice | close | 2h\|tt_home | 68-82 | 45.3 | -4.8 | -17.1 |
| follow_move+pin_price | close | 1h | 14-33-1 | 29.8 | -1.6 | 72.2 |
| follow_move+pin_value | close | 1h | 37-33 | 52.9 | 2.8 | -0.8 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 7.9 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-33-1 | 28.3 | -2.7 | 71.6 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.9 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.1 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.2 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-23 | 50.0 | 0.2 | -5.9 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 150-142 | 51.4 | 1.3 | -4.2 |
| pin_value | early | 1h\|spread | 72-60 | 54.5 | 4.7 | 1.6 |
| pin_value | early | 1h\|total | 78-82 | 48.8 | -1.5 | -8.9 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -7.9 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -9.0 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 51.8 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.3 | -100.0 |
| follow_move | early | 1h | 178-152-7 | 53.9 | 3.8 | 3.7 |
| follow_move | early | 1h\|ml | 77-66-7 | 53.8 | 3.2 | 4.1 |
| follow_move | early | 1h\|spread | 52-33 | 61.2 | 11.3 | 18.0 |
| follow_move | early | 1h\|total | 49-53 | 48.0 | -1.8 | -8.8 |
| follow_move | early | 2h | 113-100 | 53.1 | 3.2 | 2.6 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.4 | 15.3 |
| follow_move | early | 2h no OT | 107-96 | 52.7 | 2.9 | 2.0 |
| follow_move | early | 2h\|spread | 32-26 | 55.2 | 5.4 | 6.2 |
| follow_move | early | 2h\|tt_away | 38-37 | 50.7 | 0.9 | -1.6 |
| follow_move | early | 2h\|tt_home | 43-37 | 53.8 | 3.7 | 3.9 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.3 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.7 | -8.4 |
| fd_juice | early | 2h | 39-61 | 39.0 | -11.0 | -28.8 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 47.7 | 88.5 |
| fd_juice | early | 2h no OT | 38-61 | 38.4 | -11.6 | -30.0 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 19-28 | 40.4 | -9.4 | -26.7 |
| fd_juice | early | 2h\|tt_home | 18-29 | 38.3 | -11.8 | -29.6 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 19.0 | 245.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 19.0 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
