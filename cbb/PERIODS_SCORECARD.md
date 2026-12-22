# CBB period scorecard — halves and half team totals

Generated 2026-12-22 02:48 UTC. 4299 graded period markets (476 had no unique final matched and are not graded).

## Read this first: fit vs forward

**1119 markets before 2026-11-17 (fit) · 3180 on or after it (forward).** Every signal and threshold here was chosen by looking at the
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

- **spread**: default side won 48.0% (n=1257)
- **total**: default side won 48.7% (n=854)
- **ml**: default side won 70.9% (n=755)
- **tt_home**: default side won 50.9% (n=709)
- **tt_away**: default side won 52.5% (n=693)
- **2h_tt_ot**: default side won 87.9% (n=66)
- **2h_tt_no_ot**: default side won 49.9% (n=1336)

Proposals appear at 50 decided markets. Nothing changes automatically.

# FORWARD (out-of-sample — this is the evidence)

## EARLY  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 120-117 | 50.6 | 49.6 | 1.1 | -13.24 | -5.6 | 0.27 | no edge shown yet |
| pin_price | 14-49-3 | 22.2 | 32.4 | -10.2 | -32.15 | -48.7 | 0.54 | DROP: below break-even |
| follow_move | 210-192-7 | 52.2 | 49.4 | 2.8 | +10.38 | 2.5 | -0.05 | no edge shown yet |
| fd_juice | 39-44 | 47.0 | 50.1 | -3.1 | -11.11 | -13.4 | 0.31 | no edge shown yet |
| follow_move+pin_value | 0-4 | 0.0 | 49.0 | -49.0 | -4.0 | -100.0 | 1.25 | keep collecting (4/50) |
| follow_move+pin_price | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 | 0.25 | keep collecting (2/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 47.8 | 52.2 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (fwd)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 339-307 | 52.5 | 49.7 | 2.8 | -14.65 | -2.3 |  | no edge shown yet |
| pin_price | 36-111-6 | 24.5 | 31.3 | -6.8 | -18.49 | -12.1 |  | DROP: below break-even |
| follow_move | 1174-1229-22 | 48.9 | 49.8 | -0.9 | -138.0 | -5.7 |  | DROP: below break-even |
| fd_juice | 193-179 | 51.9 | 50.2 | 1.7 | -18.14 | -4.9 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |
| follow_move+pin_price | 10-34-2 | 22.7 | 30.5 | -7.8 | +9.62 | 20.9 |  | keep collecting (44/50) |
| follow_move+pin_value | 34-31 | 52.3 | 50.1 | 2.2 | -1.25 | -1.9 |  | no edge shown yet |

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
| pin_value | 189-178 | 51.5 | 49.7 | 1.8 | -14.39 | -3.9 | 0.25 | no edge shown yet |
| pin_price | 23-76-3 | 23.2 | 31.3 | -8.0 | -21.29 | -20.9 | 0.53 | DROP: below break-even |
| follow_move | 345-308-10 | 52.8 | 50.1 | 2.7 | +8.33 | 1.3 | -0.05 | no edge shown yet |
| fd_juice | 56-73 | 43.4 | 49.9 | -6.5 | -26.18 | -20.3 | 0.26 | DROP: below break-even |
| follow_move+pin_value | 3-7 | 30.0 | 50.1 | -20.1 | -4.29 | -42.9 | 0.6 | keep collecting (10/50) |
| follow_move+pin_price | 1-2 | 33.3 | 29.1 | 4.2 | +3.9 | 130.0 | -0.23 | keep collecting (3/50) |
| fd_juice+pin_value | 1-0 | 100.0 | 48.0 | 52.0 | +0.83 | 83.3 | 0.0 | keep collecting (1/50) |

## CLOSE  (pooled)

| signal | record | hit % | expected % | edge | units | ROI % | CLV avg | status |
|---|---|---|---|---|---|---|---|---|
| pin_value | 482-416 | 53.7 | 49.7 | 3.9 | +0.52 | 0.1 |  | no edge shown yet |
| pin_price | 49-157-7 | 23.8 | 30.7 | -6.9 | -5.65 | -2.7 |  | DROP: below break-even |
| follow_move | 1555-1663-28 | 48.3 | 49.6 | -1.3 | -186.03 | -5.7 |  | DROP: below break-even |
| fd_juice | 252-254 | 49.8 | 50.1 | -0.3 | -44.28 | -8.8 |  | no edge shown yet |
| follow_move+pin_price | 16-45-3 | 26.2 | 29.9 | -3.7 | +32.42 | 50.7 |  | DROP: below break-even |
| follow_move+pin_value | 47-44 | 51.6 | 50.1 | 1.6 | -2.73 | -3.0 |  | no edge shown yet |
| fd_juice+pin_value | 5-3 | 62.5 | 49.5 | 13.0 | +1.15 | 14.4 |  | keep collecting (8/50) |

## By period and market (pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % |
|---|---|---|---|---|---|---|
| pin_value | close | 1h | 482-416 | 53.7 | 3.9 | 0.1 |
| pin_value | close | 1h\|spread | 220-200 | 52.4 | 2.6 | -2.7 |
| pin_value | close | 1h\|total | 262-216 | 54.8 | 5.2 | 2.5 |
| pin_price | close | 1h | 49-157-7 | 23.8 | -6.9 | -2.7 |
| pin_price | close | 1h\|ml | 44-151-7 | 22.6 | -7.0 | -2.2 |
| pin_price | close | 1h\|spread | 5-4 | 55.6 | 5.3 | 9.8 |
| pin_price | close | 1h\|total | 0-2 | 0.0 | -51.3 | -100.0 |
| follow_move | close | 1h | 853-890-28 | 48.9 | -0.4 | -3.5 |
| follow_move | close | 1h\|ml | 334-353-28 | 48.6 | 0.6 | 0.6 |
| follow_move | close | 1h\|spread | 225-213 | 51.4 | 1.2 | -1.1 |
| follow_move | close | 1h\|total | 294-324 | 47.6 | -2.6 | -9.8 |
| follow_move | close | 2h | 702-773 | 47.6 | -2.4 | -8.5 |
| follow_move | close | 2h OT game | 25-30 | 45.5 | -4.5 | -13.2 |
| follow_move | close | 2h no OT | 677-743 | 47.7 | -2.3 | -8.3 |
| follow_move | close | 2h\|spread | 233-241 | 49.2 | -1.0 | -5.5 |
| follow_move | close | 2h\|tt_away | 220-271 | 44.8 | -5.2 | -13.9 |
| follow_move | close | 2h\|tt_home | 249-261 | 48.8 | -1.1 | -6.0 |
| fd_juice | close | 1h | 27-22 | 55.1 | 4.8 | 1.1 |
| fd_juice | close | 1h\|spread | 24-18 | 57.1 | 6.8 | 4.8 |
| fd_juice | close | 1h\|total | 3-4 | 42.9 | -7.0 | -21.6 |
| fd_juice | close | 2h | 225-232 | 49.2 | -0.8 | -9.8 |
| fd_juice | close | 2h OT game | 15-11 | 57.7 | 7.4 | 6.5 |
| fd_juice | close | 2h no OT | 210-221 | 48.7 | -1.3 | -10.8 |
| fd_juice | close | 2h\|spread | 30-26 | 53.6 | 3.5 | -1.5 |
| fd_juice | close | 2h\|tt_away | 99-103 | 49.0 | -1.3 | -10.3 |
| fd_juice | close | 2h\|tt_home | 96-103 | 48.2 | -1.6 | -11.6 |
| follow_move+pin_price | close | 1h | 16-45-3 | 26.2 | -3.7 | 50.7 |
| follow_move+pin_value | close | 1h | 47-44 | 51.6 | 1.6 | -3.0 |
| fd_juice+pin_value | close | 1h | 5-3 | 62.5 | 13.0 | 14.4 |
| follow_move+pin_price | close | 1h\|ml | 14-45-3 | 23.7 | -5.4 | 49.1 |
| follow_move+pin_value | close | 1h\|spread | 16-10 | 61.5 | 11.1 | 15.1 |
| fd_juice+pin_value | close | 1h\|spread | 4-2 | 66.7 | 17.3 | 22.0 |
| follow_move+pin_price | close | 1h\|spread | 2-0 | 100.0 | 48.0 | 98.0 |
| follow_move+pin_value | close | 1h\|total | 31-34 | 47.7 | -2.2 | -10.3 |
| fd_juice+pin_value | close | 1h\|total | 1-1 | 50.0 | 0.0 | -8.4 |
| pin_value | early | 1h | 189-178 | 51.5 | 1.8 | -3.9 |
| pin_value | early | 1h\|spread | 94-72 | 56.6 | 6.8 | 5.5 |
| pin_value | early | 1h\|total | 95-106 | 47.3 | -2.3 | -11.7 |
| pin_price | early | 1h | 23-76-3 | 23.2 | -8.0 | -20.9 |
| pin_price | early | 1h\|ml | 19-74-3 | 20.4 | -9.6 | -24.1 |
| pin_price | early | 1h\|spread | 3-0 | 100.0 | 50.7 | 97.4 |
| pin_price | early | 1h\|total | 1-2 | 33.3 | -18.0 | -35.2 |
| follow_move | early | 1h | 211-192-10 | 52.4 | 2.0 | -0.3 |
| follow_move | early | 1h\|ml | 89-84-10 | 51.4 | 0.8 | -2.5 |
| follow_move | early | 1h\|spread | 60-44 | 57.7 | 7.8 | 11.3 |
| follow_move | early | 1h\|total | 62-64 | 49.2 | -1.1 | -6.5 |
| follow_move | early | 2h | 134-116 | 53.6 | 3.7 | 3.7 |
| follow_move | early | 2h OT game | 7-4 | 63.6 | 12.6 | 22.7 |
| follow_move | early | 2h no OT | 127-112 | 53.1 | 3.3 | 2.9 |
| follow_move | early | 2h\|spread | 39-30 | 56.5 | 6.7 | 8.6 |
| follow_move | early | 2h\|tt_away | 44-43 | 50.6 | 0.8 | -1.6 |
| follow_move | early | 2h\|tt_home | 51-43 | 54.3 | 4.3 | 5.2 |
| fd_juice | early | 1h | 5-4 | 55.6 | 6.4 | 2.1 |
| fd_juice | early | 1h\|spread | 3-3 | 50.0 | 0.7 | -7.9 |
| fd_juice | early | 1h\|total | 2-1 | 66.7 | 18.0 | 22.2 |
| fd_juice | early | 2h | 51-69 | 42.5 | -7.4 | -22.0 |
| fd_juice | early | 2h OT game | 3-0 | 100.0 | 47.6 | 85.1 |
| fd_juice | early | 2h no OT | 48-69 | 41.0 | -8.8 | -24.7 |
| fd_juice | early | 2h\|spread | 3-4 | 42.9 | -8.0 | -21.0 |
| fd_juice | early | 2h\|tt_away | 23-34 | 40.4 | -9.6 | -26.6 |
| fd_juice | early | 2h\|tt_home | 25-31 | 44.6 | -5.1 | -17.4 |
| follow_move+pin_value | early | 1h | 3-7 | 30.0 | -20.1 | -42.9 |
| follow_move+pin_price | early | 1h | 1-2 | 33.3 | 4.2 | 130.0 |
| fd_juice+pin_value | early | 1h | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_price | early | 1h\|ml | 1-2 | 33.3 | 4.2 | 130.0 |
| follow_move+pin_value | early | 1h\|spread | 2-1 | 66.7 | 16.0 | 27.5 |
| fd_juice+pin_value | early | 1h\|spread | 1-0 | 100.0 | 52.0 | 83.3 |
| follow_move+pin_value | early | 1h\|total | 1-6 | 14.3 | -35.5 | -73.1 |
