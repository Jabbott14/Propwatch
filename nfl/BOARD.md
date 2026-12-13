# NFL board

Generated 2026-12-13 21:22 UTC. Upcoming games with a FanDuel line, grouped by how many signals
agree on each market. Every game is listed; nothing is cut. Each call shows that
signal's graded CLOSE record so far, so you can see which ones are earning.

`Pin` is Pinnacle's number and the size it will take — **Gate A, a price floor and
a guide to which book to use. It is not a veto.** `gap` is FanDuel minus Pinnacle in
points. `public` names the ticket majority when it is over 60% — when the line has
moved the other way, `rlm` fires.

This is analysis, not picks.

## FLAGGED — reverse line movement with split confirmation

The crowd holds the tickets on the other side, the money on this side is
outsized relative to its ticket count (>= 1.2x), and the number moved
here anyway. Pinnacle tier first: that is the sharp book moving, not a retail
book reacting to its own flow.


`moved` is **that tier's own book** moving — Pinnacle's number for the Pinnacle
tier, FanDuel's for the FanDuel tier. `FD now` is what you would actually be
buying. Those are two different books and this table used to print one next to
the other in a single row.

`retraced` is how far Pinnacle's number has already come BACK against the move
in the `moved` column. `moved` compares first-seen with current, so a number
that went 136.5 -> 131 -> 135 prints as a drop while it is actually climbing.
A large `retraced` means the move is finished and reversing, and you would be
buying the wrong end of it. This is shown, not gated -- it is not a signal.

| tier | game | market | side | book | moved | retraced | FD now | tickets | money/tix | record |
|---|---|---|---|---|---|---|---|---|---|---|
| PINNACLE moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | Pinnacle | 131 -> 130 | **+1.8** | 122 | 13% | 1.38 | 5-10 fit · 8-19 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | Pinnacle | 40.5 -> 38 | — | 37.5 | 26% | 1.31 | 5-10 fit · 8-19 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away | Pinnacle | 236 -> 234 | — | 245 | 11% | 1.64 | 5-10 fit · 8-19 fwd |
| FanDuel moved vs public | Los Angeles Rams @ San Francisco 49ers | moneyline | away | FanDuel | 220 -> 200 | **+3.1** | 200 | 5% | 2.6 | 6-14 fit · 7-15 fwd |
| FanDuel moved vs public | New York Giants @ Seattle Seahawks | total | under | FanDuel | 40.5 -> 39.5 | **+1** | 39.5 | 24% | 1.42 | 6-14 fit · 7-15 fwd |
| FanDuel moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | FanDuel | 40.5 -> 37.5 | — | 37.5 | 26% | 1.31 | 6-14 fit · 7-15 fwd |

Ranked by **weighted ROI**: each agreeing signal contributes its own return per
unit risked, and contributes nothing until it has 30 decided outcomes. A signal
earns positive weight only if it **both** beats its own base rate and makes
money. Hit-rate edge alone is blind to price — `money_level` on CBB moneylines
beats its base rate by 3.6 points while returning −3.5%, because it lays −880
favourites, and on 2026-11-17 that ranked a −880 chalk first on the board.
Raw agreement count is shown too, but it is the weaker number — a
market can have seven signals agreeing where four of them have losing records.

**SPLIT** marks a market where at least two signals point each way. Those average
to a weak score and land in band D looking empty, when in fact our inputs are
in conflict — usually the markets worth the most attention. They sort first
inside whatever band they fall in.

Each call shows **two** records: `fit` (the games the signal was chosen on —
before 2026-11-21, so a good number there proves nothing) and `fwd` (games
since, which it had no hand in choosing). A `*` means the weight came from the
forward record, which happens once that record reaches 30 decided
outcomes. No asterisk means the lean rests on fitted numbers only.

## A  weighted ROI >= +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under **SPLIT** | +30.7 | 8-2 | 37.5 (-110) | 40.5 | 3 | 38 ($10,000) | +0.5 | over 74% | 26% / 34% | 22784 | follow_move->under (10-9 fit · 28-10 fwd*); rlm->under (4-5 fit · 14-7 fwd); rlm_ratio->under (3-1 fit · 4-2 fwd); rlm_quiet->under (3-4 fit · 13-6 fwd); money_level->over (23-19 fit · 28-22 fwd*); sharp_gap->under (21-22 fit · 25-21 fwd*); money_moving->under (15-18 fit · 25-23 fwd*); pin_value->over (12-11 fit · 13-11 fwd); pin_move->under (14-13 fit · 31-9 fwd*); pin_rlm->under (3-1 fit · 4-2 fwd) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | total | under **SPLIT** | +28.6 | 7-2 | 39.5 (-105) | 40.5 | 1 | 40.5 ($20,000) **retraced +1** | +1 | over 76% | 24% / 34% | 62174 | money_delta->under (4-7 fit · 9-13 fwd); follow_move->under (10-9 fit · 28-10 fwd*); rlm->under (4-5 fit · 14-7 fwd); rlm_ratio->under (3-1 fit · 4-2 fwd); rlm_quiet->under (3-4 fit · 13-6 fwd); money_level->over (23-19 fit · 28-22 fwd*); sharp_gap->under (21-22 fit · 25-21 fwd*); money_moving->under (15-18 fit · 25-23 fwd*); pin_value->over (12-11 fit · 13-11 fwd) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | spread | home **SPLIT** | +24.3 | 3-3 | -9.5 (-110) | -7 | 2.5 | -10 ($100,000) | +0.5 |  | 48% / 41% | 62174 | follow_move->home (16-21 fit · 19-24-1 fwd*); money_level->away (25-17 fit · 23-25-1 fwd*); sharp_gap->away (17-25 fit · 23-21-1 fwd*); money_moving->away (10-21 fit · 18-26-1 fwd*); pin_value->home (16-3 fit · 10-14 fwd); pin_move->home (8-10 fit · 15-24 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | total | over | +61.5 | 5-1 | 51.5 (-106) | 49.5 | 2 | 51 ($20,000) | +0.5 |  | 64% / 70% | 62992 | follow_move->over (10-9 fit · 28-10 fwd*); money_level->over (23-19 fit · 28-22 fwd*); sharp_gap->over (21-22 fit · 25-21 fwd*); money_moving->over (15-18 fit · 25-23 fwd*); pin_value->under (12-11 fit · 13-11 fwd); pin_move->over (14-13 fit · 31-9 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | moneyline | away **SPLIT** | +5 | 8-2 | 200 (+200) | 220 | 2 | 205 ($75,000) **retraced +3.1** |  | home 95% | 5% / 13% | 71928 | money_delta->away (4-5 fit · 4-8 fwd); follow_move->away (17-18 fit · 22-25 fwd*); rlm->away (4-16 fit · 8-16 fwd); rlm_ratio->away (3-7 fit · 2-9 fwd); rlm_quiet->away (2-15 fit · 8-14 fwd); money_level->home (35-7 fit · 34-16 fwd*); sharp_gap->away (21-19 fit · 15-31 fwd*); money_moving->away (14-19 fit · 20-26 fwd*); consensus_gap->away (13-30 fit · 18-32 fwd*); pin_move->home (15-11 fit · 16-24 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | moneyline | away **SPLIT** | +3.2 | 4-3 | 400 (+400) | 265 | 7.1 | 368 ($75,000) |  |  | 7% / 20% | 62174 | follow_move->home (17-18 fit · 22-25 fwd*); money_level->home (35-7 fit · 34-16 fwd*); sharp_gap->away (21-19 fit · 15-31 fwd*); money_moving->away (14-19 fit · 20-26 fwd*); consensus_gap->away (13-30 fit · 18-32 fwd*); pin_value->away (2-7 fit · 4-13 fwd); pin_move->home (15-11 fit · 16-24 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | spread | home **SPLIT** | -0.6 | 2-2 | 2.5 (-108) | 2.5 |  | 2.5 ($100,000) |  |  | 39% / 37% | 62992 | money_delta->home (3-14 fit · 8-8 fwd); money_level->away (25-17 fit · 23-25-1 fwd*); sharp_gap->away (17-25 fit · 23-21-1 fwd*); money_moving->home (10-21 fit · 18-26-1 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | -0.6 | 4-2 | 6.5 (-110) | 7 | 0.5 | 6.5 ($50,000) |  |  | 44% / 36% | 22784 | money_delta->away (3-14 fit · 8-8 fwd); follow_move->away (16-21 fit · 19-24-1 fwd*); rlm_quiet->away (1-9 fit · 7-12-1 fwd); money_level->home (25-17 fit · 23-25-1 fwd*); sharp_gap->home (17-25 fit · 23-21-1 fwd*); money_moving->away (10-21 fit · 18-26-1 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | moneyline | away **SPLIT** | -3.2 | 3-3 | -144 (-144) | -142 | 0.4 | -144 ($75,000) **retraced +1.8** |  |  | 87% / 82% | 62992 | follow_move->away (17-18 fit · 22-25 fwd*); money_level->away (35-7 fit · 34-16 fwd*); sharp_gap->home (21-19 fit · 15-31 fwd*); money_moving->away (14-19 fit · 20-26 fwd*); consensus_gap->home (13-30 fit · 18-32 fwd*); pin_rlm->home (2-7 fit · 2-12 fwd) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | home **SPLIT** | -3.2 | 3-3 | -300 (-300) | -290 | 0.6 | -277 ($30,000) |  |  | 89% / 82% | 22784 | follow_move->home (17-18 fit · 22-25 fwd*); money_level->home (35-7 fit · 34-16 fwd*); sharp_gap->away (21-19 fit · 15-31 fwd*); money_moving->home (14-19 fit · 20-26 fwd*); consensus_gap->away (13-30 fit · 18-32 fwd*); pin_rlm->away (2-7 fit · 2-12 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | spread | home **SPLIT** | -4 | 3-3 | -5.5 (-110) | -4 | 1.5 | -5.5 ($100,000) **retraced +1** |  |  | 64% / 58% | 71928 | follow_move->home (16-21 fit · 19-24-1 fwd*); money_level->home (25-17 fit · 23-25-1 fwd*); sharp_gap->away (17-25 fit · 23-21-1 fwd*); money_moving->away (10-21 fit · 18-26-1 fwd*); consensus_gap->away (5-3 fit · 5-6-1 fwd); pin_move->home (8-10 fit · 15-24 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | tt_away | over | +0 | 1-0 | 20.5 (+102) | 20.5 |  | 21.5 ($3,000) | -1 |  | 0% / 0% | 71928 | pin_value->over (14-12 fit · 13-19 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_away | over | +0 | 1-0 | 25.5 (-120) | 25.5 |  | 26.5 ($3,000) | -1 |  | 0% / 0% | 62992 | pin_value->over (14-12 fit · 13-19 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | tt_home | over | -1.8 | 1-1 | 24.5 (-104) | 23.5 | 1 | 23.5 ($3,000) | +1 |  | 0% / 0% | 62174 | follow_move->over (9-10 fit · 16-20 fwd*); pin_value->under (17-12 fit · 19-15 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | tt_home | under | -1.8 | 1-1 | 22.5 (+102) | 23.5 | 1 | 23.5 ($3,000) | +1 |  | 0% / 0% | 22784 | follow_move->under (9-10 fit · 16-20 fwd*); pin_value->over (17-12 fit · 19-15 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | total | over | -22.2 | 2-1 | 46.5 (-110) | 46.5 |  | 46.5 ($20,000) |  |  | 77% / 79% | 71928 | money_level->over (23-19 fit · 28-22 fwd*); sharp_gap->over (21-22 fit · 25-21 fwd*); pin_move->under (14-13 fit · 31-9 fwd*) |

