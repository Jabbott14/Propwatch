# CBB period scorecard — halves and half team totals

Generated 2026-12-09 11:49 UTC. 3164 graded period markets (290 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2045 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.4% (n=926)
- **total**: default side won 50.2% (n=629)
- **ml**: default side won 69.9% (n=554)
- **tt_home**: default side won 49.1% (n=523)
- **tt_away**: default side won 51.1% (n=511)
- **2h_tt_ot**: default side won 86.7% (n=45)
- **2h_tt_no_ot**: default side won 48.4% (n=989)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-83 | 49.4 | 50.0 | -0.7 | -12.99 | -7.9 | 0.16 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 33.1 | -9.4 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 162-145-5 | 52.8 | 49.0 | 3.8 | +16.7 | 5.4 | -0.05 | no edge shown yet |
| fd_juice | 28-37 | 43.1 | 50.7 | -7.6 | -13.59 | -20.9 | 0.4 | DROP: below break-even |
| follow_move+pin_value | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 31.2 | -31.2 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 236-202 | 53.9 | 50.0 | 3.9 | +1.88 | 0.4 |  | no edge shown yet |
| pin_price | 25-69-2 | 26.6 | 33.2 | -6.6 | -6.27 | -6.5 |  | DROP: below break-even |
| follow_move | 753-783-13 | 49.0 | 49.5 | -0.4 | -79.12 | -5.1 |  | DROP: below break-even |
| fd_juice | 127-111 | 53.4 | 50.2 | 3.1 | -5.68 | -2.4 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.3 | 7.9 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 8-23 | 25.8 | 31.8 | -6.0 | +10.84 | 35.0 |  | keep collecting (31/50) |
| follow_move+pin_value | 25-20 | 55.6 | 50.3 | 5.3 | +1.82 | 4.1 |  | keep collecting (45/50) |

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
| pin_value | 150-144 | 51.0 | 50.0 | 1.0 | -14.13 | -4.8 | 0.19 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 31.4 | -7.1 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 297-261-8 | 53.2 | 50.0 | 3.2 | +14.64 | 2.6 | -0.05 | no edge shown yet |
| fd_juice | 45-66 | 40.5 | 50.1 | -9.6 | -28.66 | -25.8 | 0.3 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.8 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 30.1 | 19.9 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.4 | 51.6 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 379-311 | 54.9 | 50.0 | 5.0 | +17.06 | 2.5 |  | no edge shown yet |
| pin_price | 38-115-3 | 24.8 | 31.7 | -6.9 | +6.57 | 4.2 |  | DROP: below break-even |
| follow_move | 1134-1217-19 | 48.2 | 49.4 | -1.1 | -127.14 | -5.4 |  | DROP: below break-even |
| fd_juice | 186-186 | 50.0 | 50.2 | -0.2 | -31.82 | -8.6 |  | no edge shown yet |
| follow_move+pin_price | 14-34-1 | 29.2 | 30.6 | -1.4 | +33.64 | 68.7 |  | keep collecting (48/50) |
| follow_move+pin_value | 38-33 | 53.5 | 50.1 | 3.4 | +0.34 | 0.5 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.3 | 7.8 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 379-311 | 54.9 | 5.0 | 2.5 |
| pin_value | close | 1h\|spread | 170-151 | 53.0 | 3.1 | -1.5 |
| pin_value | close | 1h\|total | 209-160 | 56.6 | 6.6 | 6.0 |
| pin_price | close | 1h | 38-115-3 | 24.8 | -6.9 | 4.2 |
| pin_price | close | 1h\|ml | 34-111-3 | 23.4 | -7.2 | 4.5 |
| pin_price | close | 1h\|spread | 4-3 | 57.1 | 6.9 | 12.9 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.8 | -100.0 |
| follow_move | close | 1h | 631-637-19 | 49.8 | 1.0 | -0.8 |
| follow_move | close | 1h\|ml | 243-256-19 | 48.7 | 1.8 | 3.6 |
| follow_move | close | 1h\|spread | 172-148 | 53.8 | 3.5 | 3.4 |
| follow_move | close | 1h\|total | 216-233 | 48.1 | -1.8 | -8.8 |
| follow_move | close | 2h | 503-580 | 46.4 | -3.6 | -10.8 |
| follow_move | close | 2h OT game | 17-21 | 44.7 | -5.2 | -14.5 |
| follow_move | close | 2h no OT | 486-559 | 46.5 | -3.6 | -10.7 |
| follow_move | close | 2h\|spread | 165-180 | 47.8 | -2.3 | -8.1 |
| follow_move | close | 2h\|tt_away | 160-211 | 43.1 | -6.8 | -17.4 |
| follow_move | close | 2h\|tt_home | 178-189 | 48.5 | -1.6 | -6.7 |
| fd_juice | close | 1h | 21-15 | 58.3 | 8.1 | 7.1 |
| fd_juice | close | 1h\|spread | 18-13 | 58.1 | 7.8 | 6.7 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.0 | 9.7 |
| fd_juice | close | 2h | 165-171 | 49.1 | -1.1 | -10.2 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -7.0 | -21.3 |
| fd_juice | close | 2h no OT | 159-163 | 49.4 | -0.8 | -9.8 |
| fd_juice | close | 2h\|spread | 22-18 | 55.0 | 4.8 | 1.1 |
| fd_juice | close | 2h\|tt_away | 73-67 | 52.1 | 2.1 | -4.9 |
| fd_juice | close | 2h\|tt_home | 70-86 | 44.9 | -5.4 | -18.0 |
| follow_move+pin_price | close | 1h | 14-34-1 | 29.2 | -1.4 | 68.7 |
| follow_move+pin_value | close | 1h | 38-33 | 53.5 | 3.4 | 0.5 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 7.8 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-34-1 | 27.7 | -2.5 | 68.0 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.9 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.0 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.4 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 24-23 | 51.1 | 1.1 | -3.9 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 150-144 | 51.0 | 1.0 | -4.8 |
| pin_value | early | 1h\|spread | 72-61 | 54.1 | 4.3 | 0.9 |
| pin_value | early | 1h\|total | 78-83 | 48.4 | -1.6 | -9.5 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -7.1 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -8.2 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 51.6 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.8 | -100.0 |
| follow_move | early | 1h | 179-159-8 | 53.0 | 2.8 | 1.8 |
| follow_move | early | 1h\|ml | 77-70-8 | 52.4 | 2.0 | 1.4 |
| follow_move | early | 1h\|spread | 52-34 | 60.5 | 10.6 | 16.6 |
| follow_move | early | 1h\|total | 50-55 | 47.6 | -2.3 | -9.6 |
| follow_move | early | 2h | 118-102 | 53.6 | 3.7 | 3.8 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.9 | 15.3 |
| follow_move | early | 2h no OT | 112-98 | 53.3 | 3.4 | 3.2 |
| follow_move | early | 2h\|spread | 33-27 | 55.0 | 5.2 | 5.9 |
| follow_move | early | 2h\|tt_away | 40-37 | 51.9 | 2.1 | 0.9 |
| follow_move | early | 2h\|tt_home | 45-38 | 54.2 | 4.2 | 5.0 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.3 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.5 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.2 | -8.4 |
| fd_juice | early | 2h | 41-62 | 39.8 | -10.3 | -27.2 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.9 | 88.5 |
| fd_juice | early | 2h no OT | 40-62 | 39.2 | -10.9 | -28.3 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.2 | -38.7 |
| fd_juice | early | 2h\|tt_away | 19-29 | 39.6 | -10.4 | -28.2 |
| fd_juice | early | 2h\|tt_home | 20-29 | 40.8 | -9.4 | -24.8 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.8 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 19.9 | 245.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.6 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 19.9 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.6 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
