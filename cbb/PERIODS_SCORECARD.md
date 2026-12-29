# CBB period scorecard — halves and half team totals

Generated 2026-12-29 17:28 UTC. 4660 graded period markets (404 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3541 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.2% (n=1362)
- **total**: default side won 48.4% (n=931)
- **ml**: default side won 71.0% (n=809)
- **tt_home**: default side won 51.0% (n=769)
- **tt_away**: default side won 52.2% (n=756)
- **2h_tt_ot**: default side won 88.1% (n=67)
- **2h_tt_no_ot**: default side won 49.9% (n=1458)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 143-134 | 51.6 | 49.5 | 2.1 | -10.25 | -3.7 | 0.25 | no edge shown yet |
| pin_price | 17-55-3 | 23.6 | 31.9 | -8.3 | -28.87 | -38.5 | 0.56 | no edge shown yet |
| follow_move | 225-208-7 | 52.0 | 49.6 | 2.4 | +10.38 | 2.4 | -0.07 | no edge shown yet |
| fd_juice | 41-47 | 46.6 | 50.1 | -3.5 | -12.34 | -14.0 | 0.31 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 48.9 | -48.9 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.1 | 51.9 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 386-338 | 53.3 | 49.6 | 3.7 | -4.73 | -0.7 |  | no edge shown yet |
| pin_price | 44-124-6 | 26.2 | 31.3 | -5.1 | -8.18 | -4.7 |  | no edge shown yet |
| follow_move | 1303-1376-24 | 48.6 | 49.7 | -1.1 | -163.49 | -6.0 |  | DROP: below break-even |
| fd_juice | 209-196 | 51.6 | 50.1 | 1.5 | -22.05 | -5.4 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.3 | 6.2 | +0.15 | 1.7 |  | keep collecting (9/50) |
| follow_move+pin_price | 13-38-2 | 25.5 | 31.0 | -5.5 | +12.19 | 23.0 |  | no edge shown yet |
| follow_move+pin_value | 40-33 | 54.8 | 50.0 | 4.8 | +2.0 | 2.7 |  | no edge shown yet |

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
| pin_value | 212-195 | 52.1 | 49.6 | 2.5 | -11.4 | -2.8 | 0.24 | no edge shown yet |
| pin_price | 26-82-3 | 24.1 | 31.0 | -6.9 | -18.01 | -16.2 | 0.55 | no edge shown yet |
| follow_move | 360-324-10 | 52.6 | 50.2 | 2.4 | +8.33 | 1.2 | -0.06 | no edge shown yet |
| fd_juice | 58-76 | 43.3 | 49.9 | -6.6 | -27.41 | -20.5 | 0.25 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.0 | -20.0 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.0 | 4.3 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 529-447 | 54.2 | 49.7 | 4.5 | +10.44 | 1.1 |  | no edge shown yet |
| pin_price | 57-170-7 | 25.1 | 30.7 | -5.6 | +4.66 | 2.0 |  | no edge shown yet |
| follow_move | 1684-1810-30 | 48.2 | 49.6 | -1.4 | -211.51 | -6.0 |  | DROP: below break-even |
| fd_juice | 268-271 | 49.7 | 50.0 | -0.3 | -48.19 | -8.9 |  | DROP: below break-even |
| follow_move+pin_price | 19-49-3 | 27.9 | 30.3 | -2.4 | +34.99 | 49.3 |  | no edge shown yet |
| follow_move+pin_value | 53-46 | 53.5 | 50.0 | 3.5 | +0.51 | 0.5 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.4 | 6.1 | +0.15 | 1.7 |  | keep collecting (9/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 529-447 | 54.2 | 4.5 | 1.1 |
| pin_value | close | 1h\|spread | 241-216 | 52.7 | 2.9 | -2.0 |
| pin_value | close | 1h\|total | 288-231 | 55.5 | 5.9 | 3.8 |
| pin_price | close | 1h | 57-170-7 | 25.1 | -5.6 | 2.0 |
| pin_price | close | 1h\|ml | 51-164-7 | 23.7 | -5.9 | 2.2 |
| pin_price | close | 1h\|spread | 6-4 | 60.0 | 9.6 | 18.4 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.6 | -100.0 |
| follow_move | close | 1h | 918-965-30 | 48.8 | -0.5 | -3.8 |
| follow_move | close | 1h\|ml | 352-381-30 | 48.0 | 0.2 | -0.4 |
| follow_move | close | 1h\|spread | 243-226 | 51.8 | 1.7 | -0.2 |
| follow_move | close | 1h\|total | 323-358 | 47.4 | -2.8 | -10.1 |
| follow_move | close | 2h | 766-845 | 47.5 | -2.5 | -8.6 |
| follow_move | close | 2h OT game | 26-31 | 45.6 | -4.3 | -12.8 |
| follow_move | close | 2h no OT | 740-814 | 47.6 | -2.4 | -8.4 |
| follow_move | close | 2h\|spread | 251-262 | 48.9 | -1.2 | -6.0 |
| follow_move | close | 2h\|tt_away | 244-297 | 45.1 | -4.9 | -13.4 |
| follow_move | close | 2h\|tt_home | 271-286 | 48.7 | -1.3 | -6.2 |
| fd_juice | close | 1h | 27-23 | 54.0 | 3.8 | -1.0 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.8 | 4.8 |
| fd_juice | close | 1h\|total | 3-5 | 37.5 | -12.1 | -31.4 |
| fd_juice | close | 2h | 241-248 | 49.3 | -0.7 | -9.8 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.4 | 6.5 |
| fd_juice | close | 2h no OT | 226-237 | 48.8 | -1.2 | -10.7 |
| fd_juice | close | 2h\|spread | 34-28 | 54.8 | 4.7 | 0.8 |
| fd_juice | close | 2h\|tt_away | 105-110 | 48.8 | -1.4 | -10.7 |
| fd_juice | close | 2h\|tt_home | 102-110 | 48.1 | -1.7 | -11.9 |
| follow_move+pin_price | close | 1h | 19-49-3 | 27.9 | -2.4 | 49.3 |
| follow_move+pin_value | close | 1h | 53-46 | 53.5 | 3.5 | 0.5 |
| fd_juice+pin_value | close | 1h | 5-4 | 55.6 | 6.1 | 1.7 |
| follow_move+pin_price | close | 1h\|ml | 17-49-3 | 25.8 | -3.9 | 47.9 |
| follow_move+pin_value | close | 1h\|spread | 18-10 | 64.3 | 13.9 | 20.4 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.3 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.2 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 35-36 | 49.3 | -0.6 | -7.3 |
| fd_juice+pin_value | close | 1h\|total | 1-2 | 33.3 | -16.1 | -38.9 |
| pin_value | early | 1h | 212-195 | 52.1 | 2.5 | -2.8 |
| pin_value | early | 1h\|spread | 105-80 | 56.8 | 6.9 | 5.7 |
| pin_value | early | 1h\|total | 107-115 | 48.2 | -1.2 | -9.9 |
| pin_price | early | 1h | 26-82-3 | 24.1 | -6.9 | -16.2 |
| pin_price | early | 1h\|ml | 22-80-3 | 21.6 | -8.3 | -18.9 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.6 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -18.2 | -35.2 |
| follow_move | early | 1h | 219-201-10 | 52.1 | 1.7 | -0.2 |
| follow_move | early | 1h\|ml | 93-86-10 | 52.0 | 1.1 | -0.5 |
| follow_move | early | 1h\|spread | 62-46 | 57.4 | 7.5 | 10.8 |
| follow_move | early | 1h\|total | 64-69 | 48.1 | -2.2 | -8.6 |
| follow_move | early | 2h | 141-123 | 53.4 | 3.5 | 3.4 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.7 | 22.7 |
| follow_move | early | 2h no OT | 134-119 | 53.0 | 3.1 | 2.6 |
| follow_move | early | 2h\|spread | 41-33 | 55.4 | 5.6 | 6.6 |
| follow_move | early | 2h\|tt_away | 48-45 | 51.6 | 1.8 | 0.3 |
| follow_move | early | 2h\|tt_home | 52-45 | 53.6 | 3.6 | 4.0 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.5 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.6 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 18.2 | 22.2 |
| fd_juice | early | 2h | 53-72 | 42.4 | -7.5 | -22.1 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 47.9 | 85.1 |
| fd_juice | early | 2h no OT | 50-72 | 41.0 | -8.9 | -24.7 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.4 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 26-32 | 44.8 | -4.9 | -16.9 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.0 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.3 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.3 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.1 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.8 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.5 | -73.1 |
