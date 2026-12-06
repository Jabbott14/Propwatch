# CBB period scorecard — halves and half team totals

Generated 2026-12-06 00:23 UTC. 2892 graded period markets (308 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 1773 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 47.8% (n=846)
- **total**: default side won 50.6% (n=571)
- **ml**: default side won 68.5% (n=514)
- **tt_home**: default side won 49.8% (n=478)
- **tt_away**: default side won 52.3% (n=463)
- **2h_tt_ot**: default side won 86.4% (n=44)
- **2h_tt_no_ot**: default side won 49.3% (n=897)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 76-70 | 52.1 | 50.2 | 1.8 | -4.26 | -2.9 | 0.14 | no edge shown yet |
| pin_price | 9-29-2 | 23.7 | 35.1 | -11.5 | -19.13 | -47.8 | 0.47 | keep collecting (38/50) |
| follow_move | 155-128-4 | 54.8 | 49.1 | 5.6 | +27.99 | 9.8 | -0.01 | no edge shown yet |
| fd_juice | 24-34 | 41.4 | 50.4 | -9.0 | -13.98 | -24.1 | 0.43 | DROP: below break-even |
| follow_move+pin_value | 0-3 | 0.0 | 50.2 | -50.2 | -3.0 | -100.0 | 0.67 | keep collecting (3/50) |
| follow_move+pin_price | 0-1 | 0.0 | 33.5 | -33.5 | -1.0 | -100.0 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 211-171 | 55.2 | 50.1 | 5.1 | +11.28 | 3.0 |  | no edge shown yet |
| pin_price | 23-61-2 | 27.4 | 35.3 | -8.0 | -0.33 | -0.4 |  | DROP: below break-even |
| follow_move | 661-676-12 | 49.4 | 49.4 | -0.0 | -48.43 | -3.6 |  | DROP: below break-even |
| fd_juice | 107-93 | 53.5 | 50.3 | 3.2 | -4.28 | -2.1 |  | no edge shown yet |
| fd_juice+pin_value | 3-3 | 50.0 | 49.1 | 0.9 | -0.5 | -8.3 |  | keep collecting (6/50) |
| follow_move+pin_price | 8-22 | 26.7 | 34.2 | -7.5 | +11.84 | 39.5 |  | keep collecting (30/50) |
| follow_move+pin_value | 24-20 | 54.5 | 50.3 | 4.2 | +0.94 | 2.1 |  | keep collecting (44/50) |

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
| pin_value | 145-131 | 52.5 | 50.1 | 2.5 | -5.4 | -2.0 | 0.18 | no edge shown yet |
| pin_price | 18-56-2 | 24.3 | 32.7 | -8.4 | -8.27 | -10.9 | 0.49 | DROP: below break-even |
| follow_move | 290-244-7 | 54.3 | 50.0 | 4.3 | +25.93 | 4.8 | -0.03 | no edge shown yet |
| fd_juice | 41-63 | 39.4 | 49.9 | -10.5 | -29.05 | -27.9 | 0.31 | DROP: below break-even |
| follow_move+pin_value | 3-6 | 33.3 | 50.2 | -16.9 | -3.29 | -36.6 | 0.33 | keep collecting (9/50) |
| follow_move+pin_price | 1-1 | 50.0 | 31.5 | 18.5 | +4.9 | 245.0 | -0.6 | keep collecting (2/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 354-280 | 55.8 | 50.0 | 5.9 | +26.46 | 4.2 |  | PROMOTE: beats break-even and its own base rate |
| pin_price | 36-107-3 | 25.2 | 32.9 | -7.8 | +12.51 | 8.6 |  | DROP: below break-even |
| follow_move | 1042-1110-18 | 48.4 | 49.4 | -0.9 | -96.45 | -4.4 |  | DROP: below break-even |
| fd_juice | 166-168 | 49.7 | 50.2 | -0.5 | -30.43 | -9.1 |  | no edge shown yet |
| follow_move+pin_price | 14-33-1 | 29.8 | 32.0 | -2.2 | +34.64 | 72.2 |  | keep collecting (47/50) |
| follow_move+pin_value | 37-33 | 52.9 | 50.1 | 2.8 | -0.55 | -0.8 |  | no edge shown yet |
| fd_juice+pin_value | 3-3 | 50.0 | 49.3 | 0.7 | -0.5 | -8.3 |  | keep collecting (6/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 354-280 | 55.8 | 5.9 | 4.2 |
| pin_value | close | 1h\|spread | 159-137 | 53.7 | 3.9 | -0.1 |
| pin_value | close | 1h\|total | 195-143 | 57.7 | 7.5 | 7.9 |
| pin_price | close | 1h | 36-107-3 | 25.2 | -7.8 | 8.6 |
| pin_price | close | 1h\|ml | 33-103-3 | 24.3 | -7.8 | 9.8 |
| pin_price | close | 1h\|spread | 3-3 | 50.0 | 0.0 | -1.0 |
| pin_price | close | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | close | 1h | 584-582-18 | 50.1 | 1.3 | 0.9 |
| follow_move | close | 1h\|ml | 227-237-18 | 48.9 | 1.9 | 6.5 |
| follow_move | close | 1h\|spread | 160-135 | 54.2 | 3.9 | 4.2 |
| follow_move | close | 1h\|total | 197-210 | 48.4 | -1.5 | -8.3 |
| follow_move | close | 2h | 458-528 | 46.5 | -3.5 | -10.8 |
| follow_move | close | 2h OT game | 17-20 | 45.9 | -4.1 | -12.1 |
| follow_move | close | 2h no OT | 441-508 | 46.5 | -3.5 | -10.8 |
| follow_move | close | 2h\|spread | 148-163 | 47.6 | -2.5 | -8.6 |
| follow_move | close | 2h\|tt_away | 149-192 | 43.7 | -6.1 | -16.3 |
| follow_move | close | 2h\|tt_home | 161-173 | 48.2 | -1.8 | -7.3 |
| fd_juice | close | 1h | 19-15 | 55.9 | 5.4 | 2.7 |
| fd_juice | close | 1h\|spread | 16-13 | 55.2 | 4.6 | 1.4 |
| fd_juice | close | 1h\|total | 3-2 | 60.0 | 10.1 | 9.7 |
| fd_juice | close | 2h | 147-153 | 49.0 | -1.1 | -10.4 |
| fd_juice | close | 2h OT game | 6-8 | 42.9 | -6.8 | -21.3 |
| fd_juice | close | 2h no OT | 141-145 | 49.3 | -0.9 | -9.9 |
| fd_juice | close | 2h\|spread | 17-17 | 50.0 | -0.5 | -7.9 |
| fd_juice | close | 2h\|tt_away | 64-58 | 52.5 | 2.3 | -4.4 |
| fd_juice | close | 2h\|tt_home | 66-78 | 45.8 | -4.2 | -16.2 |
| follow_move+pin_price | close | 1h | 14-33-1 | 29.8 | -2.2 | 72.2 |
| follow_move+pin_value | close | 1h | 37-33 | 52.9 | 2.8 | -0.8 |
| fd_juice+pin_value | close | 1h | 3-3 | 50.0 | 0.7 | -8.3 |
| follow_move+pin_price | close | 1h\|ml | 13-33-1 | 28.3 | -3.3 | 71.6 |
| follow_move+pin_value | close | 1h\|spread | 14-10 | 58.3 | 7.8 | 9.0 |
| fd_juice+pin_value | close | 1h\|spread | 2-2 | 50.0 | 1.1 | -8.3 |
| follow_move+pin_price | close | 1h\|spread | 1-0 | 100.0 | 47.8 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 23-23 | 50.0 | 0.1 | -5.9 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 145-131 | 52.5 | 2.5 | -2.0 |
| pin_value | early | 1h\|spread | 68-56 | 54.8 | 5.0 | 2.2 |
| pin_value | early | 1h\|total | 77-75 | 50.7 | 0.4 | -5.3 |
| pin_price | early | 1h | 18-56-2 | 24.3 | -8.4 | -10.9 |
| pin_price | early | 1h\|ml | 16-55-2 | 22.5 | -9.5 | -12.6 |
| pin_price | early | 1h\|spread | 2-0 | 100.0 | 52.2 | 97.1 |
| pin_price | early | 1h\|total | 0-1 | 0.0 | -49.4 | -100.0 |
| follow_move | early | 1h | 177-147-7 | 54.6 | 4.4 | 5.2 |
| follow_move | early | 1h\|ml | 76-63-7 | 54.7 | 4.0 | 6.2 |
| follow_move | early | 1h\|spread | 52-32 | 61.9 | 12.1 | 19.4 |
| follow_move | early | 1h\|total | 49-52 | 48.5 | -1.3 | -7.9 |
| follow_move | early | 2h | 113-97 | 53.8 | 4.0 | 4.1 |
| follow_move | early | 2h OT game | 6-4 | 60.0 | 9.4 | 15.3 |
| follow_move | early | 2h no OT | 107-93 | 53.5 | 3.7 | 3.5 |
| follow_move | early | 2h\|spread | 32-25 | 56.1 | 6.5 | 8.1 |
| follow_move | early | 2h\|tt_away | 38-36 | 51.4 | 1.6 | -0.3 |
| follow_move | early | 2h\|tt_home | 43-36 | 54.4 | 4.4 | 5.3 |
| fd_juice | early | 1h | 3-4 | 42.9 | -7.0 | -21.0 |
| fd_juice | early | 1h\|spread | 2-3 | 40.0 | -9.6 | -26.1 |
| fd_juice | early | 1h\|total | 1-1 | 50.0 | -0.6 | -8.4 |
| fd_juice | early | 2h | 38-59 | 39.2 | -10.8 | -28.4 |
| fd_juice | early | 2h OT game | 1-0 | 100.0 | 47.7 | 88.5 |
| fd_juice | early | 2h no OT | 37-59 | 38.5 | -11.4 | -29.6 |
| fd_juice | early | 2h\|spread | 2-4 | 33.3 | -17.4 | -38.7 |
| fd_juice | early | 2h\|tt_away | 18-26 | 40.9 | -8.8 | -25.8 |
| fd_juice | early | 2h\|tt_home | 18-29 | 38.3 | -11.8 | -29.6 |
| follow_move+pin_value | early | 1h | 3-6 | 33.3 | -16.9 | -36.6 |
| follow_move+pin_price | early | 1h | 1-1 | 50.0 | 18.5 | 245.0 |
| follow_move+pin_price | early | 1h\|ml | 1-1 | 50.0 | 18.5 | 245.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 15.9 | 27.5 |
| follow_move+pin_value | early | 1h\|total | 1-5 | 16.7 | -33.3 | -68.6 |
