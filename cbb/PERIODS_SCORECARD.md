# CBB period scorecard — halves and half team totals

Generated 2026-12-06 18:03 UTC. 2940 graded period markets (296 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1821 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.2% (n=861)
- **total**: default side won 50.0% (n=582)
- **ml**: default side won 68.7% (n=518)
- **tt_home**: default side won 49.6% (n=488)
- **tt_away**: default side won 51.8% (n=471)
- **2h_tt_ot**: default side won 86.4% (n=44)
- **2h_tt_no_ot**: default side won 49.0% (n=915)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-81 | 50.0 | 49.9 | 0.1 | -10.99 | -6.8 | 0.18 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 34.8 | -11.1 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 156-131-4 | 54.4 | 49.2 | 5.2 | +25.02 | 8.6 | -0.01 | no edge shown yet |
| fd_juice | 25-36 | 41.0 | 50.5 | -9.5 | -15.15 | -24.8 | 0.43 | DROP: below break-even |
| follow_move+pin_value | 0-3 | 0.0 | 49.9 | -49.9 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 33.1 | -33.1 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 217-180 | 54.7 | 49.9 | 4.7 | +7.42 | 1.9 |  | no edge shown yet |
| pin_price | 23-62-2 | 27.1 | 34.9 | -7.9 | -1.33 | -1.5 |  | DROP: below break-even |
| follow_move | 674-693-12 | 49.3 | 49.5 | -0.2 | -54.67 | -4.0 |  | DROP: below break-even |
| fd_juice | 114-95 | 54.5 | 50.2 | 4.3 | -0.42 | -0.2 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 8.0 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 8-22 | 26.7 | 33.8 | -7.1 | +11.84 | 39.5 |  | keep collecting (30/50) |
| follow_move+pin_value | 24-20 | 54.5 | 50.4 | 4.2 | +0.94 | 2.1 |  | keep collecting (44/50) |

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
| pin_value | 150-142 | 51.4 | 49.9 | 1.4 | -12.13 | -4.2 | 0.2 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 32.5 | -8.2 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 291-247-7 | 54.1 | 50.1 | 4.0 | +22.96 | 4.2 | -0.03 | no edge shown yet |
| fd_juice | 42-65 | 39.3 | 50.0 | -10.7 | -30.22 | -28.2 | 0.31 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 31.3 | 18.7 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 360-289 | 55.5 | 49.9 | 5.6 | +22.59 | 3.5 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 36-108-3 | 25.0 | 32.7 | -7.7 | +11.51 | 7.8 |  | DROP: below break-even |
| follow_move | 1055-1127-18 | 48.4 | 49.4 | -1.0 | -102.7 | -4.7 |  | DROP: below break-even |
| fd_juice | 173-170 | 50.4 | 50.1 | 0.3 | -26.57 | -7.7 |  | no edge shown yet |
| follow_move+pin_price | 14-33-1 | 29.8 | 31.7 | -1.9 | +34.64 | 72.2 |  | keep collecting (47/50) |
| follow_move+pin_value | 37-33 | 52.9 | 50.2 | 2.7 | -0.55 | -0.8 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 7.9 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 360-289 | 55.5 | 5.6 | 3.5 |
| pin_value | close | 1h\|spread | 163-141 | 53.6 | 3.8 | -0.3 |
| pin_value | close | 1h\|total | 197-148 | 57.1 | 7.1 | 6.8 |
| pin_price | close | 1h | 36-108-3 | 25.0 | -7.7 | 7.8 |
| pin_price | close | 1h\|ml | 33-104-3 | 24.1 | -7.7 | 9.0 |
| pin_price | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -1.0 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -50.0 | -100.0 |
| follow_move | close | 1h | 589-590-18 | 50.0 | 1.1 | 0.4 |
| follow_move | close | 1h\|ml | 229-239-18 | 48.9 | 2.0 | 6.1 |
| follow_move | close | 1h\|spread | 161-136 | 54.2 | 3.9 | 4.2 |
| follow_move | close | 1h\|total | 199-215 | 48.1 | -1.9 | -8.9 |
| follow_move | close | 2h | 466-537 | 46.5 | -3.5 | -10.8 |
| follow_move | close | 2h OT game | 17-20 | 45.9 | -4.1 | -12.1 |
| follow_move | close | 2h no OT | 449-517 | 46.5 | -3.5 | -10.7 |
| follow_move | close | 2h\|spread | 151-164 | 47.9 | -2.1 | -7.9 |
| follow_move | close | 2h\|tt_away | 150-196 | 43.4 | -6.5 | -16.9 |
| follow_move | close | 2h\|tt_home | 165-177 | 48.2 | -1.8 | -7.2 |
| fd_juice | close | 1h | 20-15 | 57.1 | 6.8 | 5.0 |
| fd_juice | close | 1h\|spread | 17-13 | 56.7 | 6.3 | 4.2 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.0 | 9.7 |
| fd_juice | close | 2h | 153-155 | 49.7 | -0.5 | -9.2 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.9 | -21.3 |
| fd_juice | close | 2h no OT | 147-147 | 50.0 | -0.1 | -8.6 |
| fd_juice | close | 2h\|spread | 20-17 | 54.1 | 3.7 | -0.6 |
| fd_juice | close | 2h\|tt_away | 66-59 | 52.8 | 2.7 | -3.7 |
| fd_juice | close | 2h\|tt_home | 67-79 | 45.9 | -4.2 | -16.1 |
| follow_move+pin_price | close | 1h | 14-33-1 | 29.8 | -1.9 | 72.2 |
| follow_move+pin_value | close | 1h | 37-33 | 52.9 | 2.7 | -0.8 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 7.9 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-33-1 | 28.3 | -3.0 | 71.6 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.9 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.1 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.2 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-23 | 50.0 | 0.0 | -5.9 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 150-142 | 51.4 | 1.4 | -4.2 |
| pin_value | early | 1h\|spread | 72-60 | 54.5 | 4.7 | 1.6 |
| pin_value | early | 1h\|total | 78-82 | 48.8 | -1.2 | -8.9 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -8.2 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -9.3 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 51.8 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -50.0 | -100.0 |
| follow_move | early | 1h | 178-148-7 | 54.6 | 4.3 | 4.9 |
| follow_move | early | 1h\|ml | 77-64-7 | 54.6 | 3.9 | 5.5 |
| follow_move | early | 1h\|spread | 52-32 | 61.9 | 12.0 | 19.4 |
| follow_move | early | 1h\|total | 49-52 | 48.5 | -1.5 | -7.9 |
| follow_move | early | 2h | 113-99 | 53.3 | 3.4 | 3.1 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.6 | 15.3 |
| follow_move | early | 2h no OT | 107-95 | 53.0 | 3.1 | 2.5 |
| follow_move | early | 2h\|spread | 32-26 | 55.2 | 5.4 | 6.2 |
| follow_move | early | 2h\|tt_away | 38-36 | 51.4 | 1.5 | -0.3 |
| follow_move | early | 2h\|tt_home | 43-37 | 53.8 | 3.7 | 3.9 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.5 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| fd_juice | early | 2h | 38-61 | 38.4 | -11.6 | -29.9 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.2 | 88.5 |
| fd_juice | early | 2h no OT | 37-61 | 37.8 | -12.2 | -31.1 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.3 | -38.7 |
| fd_juice | early | 2h\|tt_away | 18-28 | 39.1 | -10.7 | -29.0 |
| fd_juice | early | 2h\|tt_home | 18-29 | 38.3 | -11.8 | -29.6 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 18.7 | 245.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 18.7 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
