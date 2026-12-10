# CBB period scorecard — halves and half team totals

Generated 2026-12-10 03:26 UTC. 3216 graded period markets (374 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 2097 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.3% (n=943)
- **total**: default side won 49.8% (n=640)
- **ml**: default side won 69.6% (n=562)
- **tt_home**: default side won 49.2% (n=530)
- **tt_away**: default side won 51.1% (n=519)
- **2h_tt_ot**: default side won 86.7% (n=45)
- **2h_tt_no_ot**: default side won 48.5% (n=1004)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 81-85 | 48.8 | 49.9 | -1.1 | -14.99 | -9.0 | 0.19 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 33.4 | -9.7 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 165-146-6 | 53.1 | 49.1 | 4.0 | +18.6 | 5.9 | -0.05 | no edge shown yet |
| fd_juice | 29-37 | 43.9 | 50.6 | -6.7 | -12.61 | -19.1 | 0.38 | no edge shown yet |
| follow_move+pin_value | 0-3 | 0.0 | 49.8 | -49.8 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 31.6 | -31.6 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 239-211 | 53.1 | 49.9 | 3.2 | -4.66 | -1.0 |  | no edge shown yet |
| pin_price | 26-69-2 | 27.4 | 33.6 | -6.2 | -4.02 | -4.1 |  | DROP: below break-even |
| follow_move | 774-802-14 | 49.1 | 49.5 | -0.4 | -79.68 | -5.0 |  | DROP: below break-even |
| fd_juice | 129-113 | 53.3 | 50.2 | 3.1 | -6.0 | -2.5 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.2 | 7.9 | +0.33 | 4.8 |  | keep collecting (7/50) |
| follow_move+pin_price | 8-23 | 25.8 | 32.2 | -6.4 | +10.84 | 35.0 |  | keep collecting (31/50) |
| follow_move+pin_value | 25-22 | 53.2 | 50.4 | 2.8 | -0.18 | -0.4 |  | keep collecting (47/50) |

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
| pin_value | 150-146 | 50.7 | 49.9 | 0.8 | -16.13 | -5.4 | 0.2 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 31.7 | -7.4 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 300-262-9 | 53.4 | 50.1 | 3.3 | +16.55 | 2.9 | -0.05 | no edge shown yet |
| fd_juice | 46-66 | 41.1 | 50.1 | -9.0 | -27.68 | -24.7 | 0.29 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 30.4 | 19.6 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 382-320 | 54.4 | 49.9 | 4.5 | +10.52 | 1.5 |  | no edge shown yet |
| pin_price | 39-115-3 | 25.3 | 32.0 | -6.6 | +8.82 | 5.6 |  | DROP: below break-even |
| follow_move | 1155-1236-20 | 48.3 | 49.4 | -1.1 | -127.7 | -5.3 |  | DROP: below break-even |
| fd_juice | 188-188 | 50.0 | 50.2 | -0.2 | -32.14 | -8.5 |  | no edge shown yet |
| follow_move+pin_price | 14-34-1 | 29.2 | 30.9 | -1.7 | +33.64 | 68.7 |  | keep collecting (48/50) |
| follow_move+pin_value | 38-35 | 52.1 | 50.2 | 1.9 | -1.66 | -2.3 |  | no edge shown yet |
| fd_juice+pin_value | 4-3 | 57.1 | 49.3 | 7.9 | +0.33 | 4.8 |  | keep collecting (7/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 382-320 | 54.4 | 4.5 | 1.5 |
| pin_value | close | 1h\|spread | 172-155 | 52.6 | 2.8 | -2.2 |
| pin_value | close | 1h\|total | 210-165 | 56.0 | 6.0 | 4.8 |
| pin_price | close | 1h | 39-115-3 | 25.3 | -6.6 | 5.6 |
| pin_price | close | 1h\|ml | 35-111-3 | 24.0 | -7.0 | 6.0 |
| pin_price | close | 1h\|spread | 4-3 | 57.1 | 6.9 | 12.9 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -50.2 | -100.0 |
| follow_move | close | 1h | 641-650-20 | 49.7 | 0.7 | -1.1 |
| follow_move | close | 1h\|ml | 248-259-20 | 48.9 | 1.9 | 3.7 |
| follow_move | close | 1h\|spread | 176-152 | 53.7 | 3.4 | 3.3 |
| follow_move | close | 1h\|total | 217-239 | 47.6 | -2.4 | -9.8 |
| follow_move | close | 2h | 514-586 | 46.7 | -3.3 | -10.3 |
| follow_move | close | 2h OT game | 17-21 | 44.7 | -5.2 | -14.5 |
| follow_move | close | 2h no OT | 497-565 | 46.8 | -3.3 | -10.1 |
| follow_move | close | 2h\|spread | 169-181 | 48.3 | -1.8 | -7.2 |
| follow_move | close | 2h\|tt_away | 164-214 | 43.4 | -6.6 | -16.9 |
| follow_move | close | 2h\|tt_home | 181-191 | 48.7 | -1.4 | -6.4 |
| fd_juice | close | 1h | 21-15 | 58.3 | 8.1 | 7.1 |
| fd_juice | close | 1h\|spread | 18-13 | 58.1 | 7.8 | 6.7 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.0 | 9.7 |
| fd_juice | close | 2h | 167-173 | 49.1 | -1.0 | -10.2 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -7.0 | -21.3 |
| fd_juice | close | 2h no OT | 161-165 | 49.4 | -0.8 | -9.7 |
| fd_juice | close | 2h\|spread | 23-18 | 56.1 | 5.9 | 3.1 |
| fd_juice | close | 2h\|tt_away | 73-68 | 51.8 | 1.7 | -5.5 |
| fd_juice | close | 2h\|tt_home | 71-87 | 44.9 | -5.3 | -17.8 |
| follow_move+pin_price | close | 1h | 14-34-1 | 29.2 | -1.7 | 68.7 |
| follow_move+pin_value | close | 1h | 38-35 | 52.1 | 1.9 | -2.3 |
| fd_juice+pin_value | close | 1h | 4-3 | 57.1 | 7.9 | 4.8 |
| follow_move+pin_price | close | 1h\|ml | 13-34-1 | 27.7 | -2.8 | 68.0 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.9 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 3-2 | 60.0 | 11.0 | 10.0 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 48.3 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 24-25 | 49.0 | -1.0 | -7.8 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 150-146 | 50.7 | 0.8 | -5.4 |
| pin_value | early | 1h\|spread | 72-62 | 53.7 | 3.9 | 0.1 |
| pin_value | early | 1h\|total | 78-84 | 48.1 | -1.8 | -10.1 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -7.4 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -8.4 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 51.7 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -50.2 | -100.0 |
| follow_move | early | 1h | 179-160-9 | 52.8 | 2.7 | 1.5 |
| follow_move | early | 1h\|ml | 77-70-9 | 52.4 | 2.0 | 1.3 |
| follow_move | early | 1h\|spread | 52-35 | 59.8 | 9.9 | 15.2 |
| follow_move | early | 1h\|total | 50-55 | 47.6 | -2.4 | -9.6 |
| follow_move | early | 2h | 121-102 | 54.3 | 4.3 | 5.0 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.9 | 15.3 |
| follow_move | early | 2h no OT | 115-98 | 54.0 | 4.1 | 4.6 |
| follow_move | early | 2h\|spread | 34-27 | 55.7 | 5.9 | 7.3 |
| follow_move | early | 2h\|tt_away | 41-37 | 52.6 | 2.7 | 2.1 |
| follow_move | early | 2h\|tt_home | 46-38 | 54.8 | 4.7 | 6.1 |
| fd_juice | early | 1h | 4-4 | 50.0 | 0.5 | -8.0 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | 0.2 | -8.4 |
| fd_juice | early | 2h | 42-62 | 40.4 | -9.7 | -26.0 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 48.9 | 88.5 |
| fd_juice | early | 2h no OT | 41-62 | 39.8 | -10.3 | -27.1 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.2 | -38.7 |
| fd_juice | early | 2h\|tt_away | 19-29 | 39.6 | -10.4 | -28.2 |
| fd_juice | early | 2h\|tt_home | 21-29 | 42.0 | -8.2 | -22.3 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 19.6 | 245.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.7 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 19.6 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.7 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
