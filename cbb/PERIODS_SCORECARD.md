# CBB period scorecard — halves and half team totals

Generated 2026-12-30 23:53 UTC. 4770 graded period markets (452 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3651 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.5% (n=1395)
- **total**: default side won 48.7% (n=953)
- **ml**: default side won 71.3% (n=826)
- **tt_home**: default side won 50.7% (n=789)
- **tt_away**: default side won 52.1% (n=774)
- **2h_tt_ot**: default side won 88.1% (n=67)
- **2h_tt_no_ot**: default side won 49.7% (n=1496)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 145-135 | 51.8 | 49.6 | 2.2 | -9.52 | -3.4 | 0.24 | no edge shown yet |
| pin_price | 17-56-3 | 23.3 | 31.5 | -8.2 | -29.87 | -39.3 | 0.55 | no edge shown yet |
| follow_move | 231-215-7 | 51.8 | 49.6 | 2.2 | +8.72 | 1.9 | -0.07 | no edge shown yet |
| fd_juice | 42-47 | 47.2 | 50.1 | -2.9 | -11.51 | -12.9 | 0.3 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.0 | -49.0 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 28.8 | -28.8 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.5 | 51.5 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 394-351 | 52.9 | 49.7 | 3.2 | -10.88 | -1.5 |  | no edge shown yet |
| pin_price | 46-126-6 | 26.7 | 31.1 | -4.3 | -8.27 | -4.6 |  | no edge shown yet |
| follow_move | 1357-1413-24 | 49.0 | 49.7 | -0.7 | -153.96 | -5.5 |  | DROP: below break-even |
| fd_juice | 216-199 | 52.0 | 50.1 | 1.9 | -19.39 | -4.7 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.4 | 6.1 | +0.15 | 1.7 |  | keep collecting (9/50) |
| follow_move+pin_price | 14-39-2 | 26.4 | 30.5 | -4.1 | +12.53 | 22.8 |  | no edge shown yet |
| follow_move+pin_value | 41-35 | 53.9 | 50.0 | 3.9 | +0.87 | 1.1 |  | no edge shown yet |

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
| pin_value | 214-196 | 52.2 | 49.7 | 2.5 | -10.67 | -2.6 | 0.23 | no edge shown yet |
| pin_price | 26-83-3 | 23.9 | 30.7 | -6.8 | -19.01 | -17.0 | 0.54 | no edge shown yet |
| follow_move | 366-331-10 | 52.5 | 50.2 | 2.3 | +6.67 | 0.9 | -0.06 | no edge shown yet |
| fd_juice | 59-76 | 43.7 | 49.9 | -6.2 | -26.58 | -19.7 | 0.25 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.0 | -20.0 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 28.7 | 4.6 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.5 | 51.5 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 537-460 | 53.9 | 49.8 | 4.1 | +4.3 | 0.4 |  | no edge shown yet |
| pin_price | 59-172-7 | 25.5 | 30.6 | -5.0 | +4.57 | 1.9 |  | no edge shown yet |
| follow_move | 1738-1847-30 | 48.5 | 49.6 | -1.1 | -201.98 | -5.6 |  | DROP: below break-even |
| fd_juice | 275-274 | 50.1 | 50.1 | 0.0 | -45.54 | -8.3 |  | DROP: below break-even |
| follow_move+pin_price | 20-50-3 | 28.6 | 30.0 | -1.4 | +35.33 | 48.4 |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_value | 54-48 | 52.9 | 50.0 | 2.9 | -0.62 | -0.6 |  | no edge shown yet |
| fd_juice+pin_value | 5-4 | 55.6 | 49.5 | 6.0 | +0.15 | 1.7 |  | keep collecting (9/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 537-460 | 53.9 | 4.1 | 0.4 |
| pin_value | close | 1h\|spread | 244-224 | 52.1 | 2.3 | -3.2 |
| pin_value | close | 1h\|total | 293-236 | 55.4 | 5.7 | 3.6 |
| pin_price | close | 1h | 59-172-7 | 25.5 | -5.0 | 1.9 |
| pin_price | close | 1h\|ml | 53-166-7 | 24.2 | -5.3 | 2.1 |
| pin_price | close | 1h\|spread | 6-4 | 60.0 | 9.7 | 18.4 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.3 | -100.0 |
| follow_move | close | 1h | 944-987-30 | 48.9 | -0.3 | -3.8 |
| follow_move | close | 1h\|ml | 360-390-30 | 48.0 | 0.3 | -1.0 |
| follow_move | close | 1h\|spread | 251-232 | 52.0 | 1.9 | 0.1 |
| follow_move | close | 1h\|total | 333-365 | 47.7 | -2.5 | -9.6 |
| follow_move | close | 2h | 794-860 | 48.0 | -2.0 | -7.7 |
| follow_move | close | 2h OT game | 26-31 | 45.6 | -4.3 | -12.8 |
| follow_move | close | 2h no OT | 768-829 | 48.1 | -1.9 | -7.5 |
| follow_move | close | 2h\|spread | 258-269 | 49.0 | -1.1 | -5.9 |
| follow_move | close | 2h\|tt_away | 253-301 | 45.7 | -4.3 | -12.3 |
| follow_move | close | 2h\|tt_home | 283-290 | 49.4 | -0.6 | -4.8 |
| fd_juice | close | 1h | 27-23 | 54.0 | 3.8 | -1.0 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.8 | 4.8 |
| fd_juice | close | 1h\|total | 3-5 | 37.5 | -12.2 | -31.4 |
| fd_juice | close | 2h | 248-251 | 49.7 | -0.3 | -9.0 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.5 | 6.5 |
| fd_juice | close | 2h no OT | 233-240 | 49.3 | -0.8 | -9.9 |
| fd_juice | close | 2h\|spread | 35-28 | 55.6 | 5.4 | 2.1 |
| fd_juice | close | 2h\|tt_away | 107-113 | 48.6 | -1.6 | -11.1 |
| fd_juice | close | 2h\|tt_home | 106-110 | 49.1 | -0.8 | -10.2 |
| follow_move+pin_price | close | 1h | 20-50-3 | 28.6 | -1.4 | 48.4 |
| follow_move+pin_value | close | 1h | 54-48 | 52.9 | 2.9 | -0.6 |
| fd_juice+pin_value | close | 1h | 5-4 | 55.6 | 6.0 | 1.7 |
| follow_move+pin_price | close | 1h\|ml | 18-50-3 | 26.5 | -2.8 | 47.0 |
| follow_move+pin_value | close | 1h\|spread | 18-11 | 62.1 | 11.7 | 16.3 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.2 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.5 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 36-37 | 49.3 | -0.6 | -7.3 |
| fd_juice+pin_value | close | 1h\|total | 1-2 | 33.3 | -16.2 | -38.9 |
| pin_value | early | 1h | 214-196 | 52.2 | 2.5 | -2.6 |
| pin_value | early | 1h\|spread | 105-81 | 56.5 | 6.5 | 5.1 |
| pin_value | early | 1h\|total | 109-115 | 48.7 | -0.9 | -9.0 |
| pin_price | early | 1h | 26-83-3 | 23.9 | -6.8 | -17.0 |
| pin_price | early | 1h\|ml | 22-81-3 | 21.4 | -8.2 | -19.7 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.5 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -18.0 | -35.2 |
| follow_move | early | 1h | 222-206-10 | 51.9 | 1.5 | -0.7 |
| follow_move | early | 1h\|ml | 94-89-10 | 51.4 | 0.6 | -1.8 |
| follow_move | early | 1h\|spread | 63-48 | 56.8 | 6.8 | 9.6 |
| follow_move | early | 1h\|total | 65-69 | 48.5 | -1.8 | -7.9 |
| follow_move | early | 2h | 144-125 | 53.5 | 3.6 | 3.7 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.8 | 22.7 |
| follow_move | early | 2h no OT | 137-121 | 53.1 | 3.2 | 2.9 |
| follow_move | early | 2h\|spread | 41-34 | 54.7 | 4.8 | 5.2 |
| follow_move | early | 2h\|tt_away | 51-45 | 53.1 | 3.3 | 3.3 |
| follow_move | early | 2h\|tt_home | 52-46 | 53.1 | 3.1 | 2.9 |
| fd_juice | early | 1h | 6-4 | 60.0 | 10.8 | 10.3 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.5 | -7.9 |
| fd_juice | early | 1h\|total | 3-1 | 75.0 | 26.3 | 37.5 |
| fd_juice | early | 2h | 53-72 | 42.4 | -7.6 | -22.1 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 48.1 | 85.1 |
| fd_juice | early | 2h no OT | 50-72 | 41.0 | -8.9 | -24.7 |
| fd_juice | early | 2h\|spread | 3-5 | 37.5 | -13.3 | -30.9 |
| fd_juice | early | 2h\|tt_away | 24-35 | 40.7 | -9.3 | -26.0 |
| fd_juice | early | 2h\|tt_home | 26-32 | 44.8 | -5.0 | -16.9 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.0 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.6 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 51.5 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.6 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.2 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 51.5 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.5 | -73.1 |
