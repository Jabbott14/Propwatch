# Propwatch — read before doing anything in this repo

This file loads automatically. The rest of the knowledge base does not, which is why
this file exists.

## Step 0, every session, before answering anything substantive

Search the attached claude.ai project before investigating anything. Not after. The docs
are in the project, not on disk — use `project_search` / `project_read`, not grep.

Open `claude/AAA-propwatch-brain-read-first.md` first. It is the index to 31 other docs
and it says what is already known.

**Why this is a rule and not a suggestion:** an hour was spent on 2026-11-22
investigating whether Pinnacle moving before FanDuel predicts anything. The answer was
already in `propwatch-line-value-state.md` rule 22, tested, **0-for-17**. The knowledge
existed and was unfindable. That is worse than not knowing — the time is spent and the
conclusion arrives with false novelty.

Also search `propwatch-line-value-state.md` specifically before any line / money /
Pinnacle question. It is a parallel knowledge base with its own numbered rules and it
does not show up in casual search.

## Best methods: read `nfl/METHODS.md` / `cbb/METHODS.md` FIRST (2026-12-27)

`methods.py` ranks every method (each signal, the public side, fading the public, Justin's own
combination in steps, the old STRONG rule, and machine-found trials) by its own FORWARD record,
one bet per game, and lists every live play under the best-ranked method behind it. It runs in
`hypotheses.yml` after each NFL/CBB grade. Justin: *"self learn and evolve this so I can just ask
you see what our best methods are."* When he asks what is working, or for a card, answer from it.

- **"STRONG" is not our best signal.** §8 CONVICTION is one tracked method (`old_strong`), 9-9 on
  distinct plays at 2026-12-27. Lead a card with the top-ranked methods, not with that label.
- **Never quote `pin_move` totals as 22-3 / +67.7%.** That was 11-21..12-04; since 12-05 it is 24-17.
- Methods overlap. Ten names on one play is not ten reasons.
- Forward counts only from a method's frozen date. `backtest` is never a reason to bet.
- `evolve()` tests about 1,000 combinations and starts at most 3 trials a week per sport at 0-0.
  A trial at 30 forward bets either ranks or is retired by code. Do not promote one by hand.
- To add an idea of Justin's: a row in `methods.base()` with today's date. Changing a rule means a
  new name and a new date.
- Stale board before a card? `bash rebuild_board.sh nfl` (~3 min), then read METHODS.md.
- Engine signals, thresholds, `MARKET_GATE` and `HOLDOUT_FROM` were not touched by this.

## The five rules that caught every false finding

Five false findings were caught in one session. None was caught by care. Each was caught
by a number being *absurd*.

1. **Compute from the primary source.** Never infer a result from another signal's W/L,
   never quote a board scalar, never reuse a figure from an earlier run. The two worst
   errors both came from inference.
2. **State a sanity check and its value alongside every finding.** A −110 market's
   pooled rate must sit near 50%. If it doesn't, the measurement is wrong.
3. **Split by market before reporting any pooled rate.** This has failed four times.
4. **An empty filter is evidence about the filter first.** "Pinnacle never collects prop
   prices" was a `designation` filter matching nothing.
5. **An absurd number is a bug until proven otherwise.** Three of the five.

Rules 2, 3 and 4 now run mechanically in both graders (`check_rate`, `composition`,
`field_coverage`) and print to the Actions log. Rules 1 and 5 depend on a person.

## Multiple comparisons bound everything

806 graded cells with n≥30. Chance alone produces ~40 at z≥1.65 and ~18 at z≥2.0.
**Every finding this project has produced sits inside that range.** Quote this number
next to any new cell before calling it a finding.

## What is known

**This section said "no signal has demonstrated an edge, in-sample or out" for ten runs
while the scorecard said otherwise. The line-value runs flagged it every run from 68 to 75
and nobody fixed the sentence. It is corrected here. The claim is true for SPREADS and
false for TOTALS, and the split is the single most useful thing in the scorecard.**

Fresh at `nfl/SCORECARD.md` 2026-12-04 08:32Z, 72 graded games, holdout `2026-11-21`,
CLOSE rows, **forward (evidence)**:

| signal | NFL SPREAD | NFL TOTAL |
|---|---|---|
| `pin_move` | **5-16, 23.8%, −11.29u, −53.8%** | **22-3, 88.0%, +16.93u, +67.7%** |
| `follow_move` | 8-18-1, 30.8%, −10.42u, −38.6% | 18-4, 81.8%, +12.42u, +56.5% |
| `rlm` | 3-11-1, 21.4%, −8.06u, −53.7% | 10-3, 76.9%, +6.15u, +47.3% |
| `rlm_quiet` | 3-10-1, 23.1%, −7.06u, −50.4% | 10-3, 76.9%, +6.15u, +47.3% |
| `pin_rlm` / `rlm_ratio` | 0-3 each, −100% | 1-0 each (n=1) |
| `money_moving` | 9-16-1, 36.0%, −29.6% | 17-11, 60.7%, +15.4% |
| `sharp_gap` | 10-14-1, 41.7%, −18.7% | 13-12, 52.0%, −0.3% |
| `money_level` | 14-13-1, 51.9%, −1.6% | 15-14, 51.7%, −1.3% |
| `pin_value` | **7-4, 63.6%, +2.24u, +20.4%** | 9-6, 60.0%, +12.7% |

**Every divergence-driven spread cell is negative in BOTH halves, and fit and forward
agree.** No fit/forward inversion on NFL spreads is *stronger* evidence of no edge than
either half alone. The same signal family is the best thing on the board for totals. So
**the market, not the signal, is the variable that matters** — and the signal that looks
strongest is the one to distrust most on spreads.

`pin_value` is the only positive spread cell, and it is also the project's cautionary
tale: 108-68 in CBB first halves, survived three attempts to break it in-sample —
corrected base rate, corrected sample, outlier strip at z = +2.07 — then went **8-11,
−20.6%** forward. A number that survived every in-sample check and died out of sample.
**Treat its +20.4% on n=11 as the shape that has already failed once here.**

Nothing has 30 decided forward outcomes. Everything above is inside the 806-cell band.

Closed with evidence — do not relitigate without new data: price gating, the dog angle,
"line moved against the money" without checking whether Pinnacle led (0-for-17), hit
rate as the currency.

## How the work is scored

- **FIT = in-sample = a hypothesis. FORWARD = out-of-sample = evidence.** Never present
  a FIT record as a reason to bet. `HOLDOUT_FROM` currently `2026-11-21`.
- Changing any threshold moves the holdout and restarts the forward test. That cost is
  deliberate.
- **ROI, not hit rate.** `money_level` hit 73.4% against a 69.8% base and lost 14.87
  units, because it lays −880 favourites.
- Base rates **per market and per stat**. Pooling is the recurring killer.
- `picks.json` logs what **the system suggested**, not what Justin bet. A bet he found
  himself is a miss on our side, and is not logged as a win.

## Working with Justin

- He makes the bet calls. Flagging is not deciding. Unit = $100.
- **Track every method in parallel.** His words: *"I don't want to hyperfocus on any
  method till we find the right one that produces the most consistent returns."*
- His ideas are hypotheses held to the same bar as everything else, **and the bar runs
  both ways**: his price-gating instinct overturned a gate that was costing plays; his
  dog-week read was tested and closed. His words: *"I don't want to say just be strict
  to what I'm saying bc if it doesn't work it doesn't."*
- Do not disregard a stated thesis without measuring it. `rlm_quiet` — low tickets AND
  low money, line moves there anyway — exists because it was disregarded twice first.
- His most-repeated idea is most-bet games as the place to fade the public. Measured
  2026-11-22: it **inverts with volume** (52.1% under 1k bets → 47.4% at 4k+; spreads at
  4k+ read 43.0%, −17.9% on n=114). Not promoted. Volume stays a slice, not a signal.
  NFL is untested there (n=43).
- Be specific about units and sides. Sign errors on CLV have happened.

## Cards are logged by code, not by hand — `cardlog.py`

`claude/propwatch-card-ledger.md` is the record of every card given to Justin. Every card
between 2026-11-24 and 2026-12-03 was lost or had to be rebuilt from git history, because
it was assembled by hand in a chat and written to nothing. `picks.json` has had no entry
since `2026-11-24T00:10Z` despite the brain doc saying conviction plays go there.

**Never hand-classify a card.** `python3 cardlog.py gen` applies the brain-doc §8 rule to
`nfl/BOARD.md`; `grade` scores open entries at the LOGGED line and price **in either
sport**; `summary` reports by market; `maintain` does all three and writes `CARDS.md`.
`cards.yml` runs `maintain` twice daily in Actions, so nothing here depends on a Claude
session. The "Propwatch — card grader" task is DISABLED — it existed only to copy text
into the project doc.

**`cardlog.py gen-cbb` builds the CBB card from `cbb/BOARD.md`.** CBB conviction is the
board's own **band A** (weighted ROI ≥ +20%), deliberately an existing threshold rather
than a signal list picked off the forward table — fitting a new gate to the numbers used
to choose it would move `HOLDOUT_FROM`. Bands B and C are leans; D is dropped.

**SPORT before signal, not just market before signal.** From `cbb/SCORECARD.md`
FORWARD/CLOSE, 1,452 graded games, ROI per market:

| | CBB spread | CBB total | CBB moneyline |
|---|---|---|---|
| `pin_rlm` | **+14.3%** (27-18) | +5.9% (80-65) | −7.8% |
| `money_delta` | −6.7% | **+6.8%** (152-121) | −4.2% |
| `consensus_gap` | +0.3% | +4.9% (91-73) | −5.2% |
| `rlm_ratio` | +1.5% | +4.0% (129-109) | −8.7% |
| `pin_value` | +0.7% | +0.9% | −7.3 edge, DROP |
| `pin_move` | **−1.1%** | **−5.2%** | +8.2% (160-162) |
| `follow_move` | −2.8% | −4.0% | −7.1% |
| `money_level` | −3.4% | −7.5% | −7.0% |

**`pin_move` is the best signal in the project on NFL totals at +67.7% forward, and it
is NEGATIVE on CBB totals and spreads.** `follow_move` loses in every CBB market. So the
NFL §8 rule — built on `pin_move`, `follow_move`, `rlm`, `rlm_quiet`, `pin_rlm` — would
promote CBB plays off signals that lose money in that sport. Never port a gate across
sports.

**The board-scoring sign error — FIXED 2026-12-07 in BOTH graders.** `score()` was
`pos - neg` over all signal weights. Both are sums of SIGNED weights, so wherever every
weight is negative — the normal case on NFL spreads — subtracting a *more* negative
opposing side turned "everything on this side loses money, but the other side loses
more" into a large **positive** score, under a band labelled "weighted ROI".

On the real 2026-12-06 pre-kickoff board, **5 of 11 positive-scoring markets had every
agreeing signal negative forward, and they were the top of the board**: PHI@ARI spread
away at **+64** on `money_level` −3.0, `sharp_gap` −14.0, `consensus_gap` −5.9,
`pin_value` −1.1 and `pin_move` −24.1; SF@NYG spread away at **+53.8** on six negatives;
then DAL@SEA +28.3, CAR@MIN +22.1, GB@NO +6.1. The two highest-ranked plays of that
slate were arithmetic artifacts. The CBB board had 3 of 5 band-C markets the same shape.
**Third sign error in this project, and like the other two it was caught by a number
being absurd, not by care.**

Both `pos` and `neg` now take `max(0, weight)`: a signal that loses money forward is not
evidence for the side it picks, nor for the other side — it is just a signal that loses
money. A market with no positively weighted agreeing signal scores ≤ 0 and lands in
band D.

**The holdout did NOT move, and that was verified rather than assumed.** `score()` and
`band()` are referenced only inside `board_md()`; `summarize()` grades each signal
independently from `r["calls"]`. Re-running the patched grader over all 84 graded games
changed exactly two lines — the `Generated` timestamp in `nfl/SCORECARD.md` and
`summary.json`. No record, hit rate, ROI, edge or CLV figure moved. It changes what the
board RANKS, not what the scorecard MEASURES.

**`MARKET_GATE` is why this never reached a conviction card** — all five affected markets
were spreads, which the gate excludes. The board was wrong; the card was not. `gen_cbb`
keeps an independent guard (an agreeing signal must have positive forward ROI) as defence
in depth, so a regression here surfaces instead of propagating.

Grading is
unified: each sport loads its own `graded/games.json`, matched on its own game key (NFL
full names "Away @ Home"; CBB abbreviations "AWAY@HOME"). **The two graders write
`final` in different shapes** — NFL the string `"away-home"`, CBB the dict
`{"as":87,"hs":70}` — so `_score()` handles both explicitly and returns None for
anything else rather than guessing. CBB entries were skipped outright until
2026-12-07, which left the 12-01 CBB card open for a week after its games finished.

**Side flips are refused.** `maintain` and `merge` never log the opposite side of a market
that is already open in `cards.json`; the first entry stands and the flip is printed. On
2026-12-08 four CBB totals were logged on both sides as the board rebuilt between runs;
the later-logged side of each was removed from the ledger 2026-12-10.

Two parsing traps that each silently returned ZERO qualifiers on a board with fifteen, now
encoded in `cardlog.py`:
- The board has an **11-column FLAGGED table and a 15-column main board**. Address columns
  by header NAME. Reading the main board by position returned 0 core signals on all ten
  totals on 2026-12-03.
- The `calls` column is **semicolon-separated**, not comma. `name->side (record); ...`
- `nfl/graded/games.json` holds only FINISHED games (71, none without a `final`), so an
  upcoming kickoff cannot be looked up there. `final` is the string `"away-home"`.

**§8's conviction rule has no market gate, and needs one.** Rules 1-4 promote nearly every
market where the line moved off the public: **18 plays in the 11-26 → 12-01 week, 7-11,
−4.65u**, and 13 of 15 qualifiers on the live 2026-12-03 board. Split by market, the week
was **totals 6-0 +5.39u, spreads 1-5 −4.05u, moneylines 0-6 −6.00u**. The pooled number is
not reportable — break-even differs by ~25 points between a −110 total and a +700 dog.
Because the public sits on favourites, the rule systematically takes dogs on the moneyline.
`MARKET_GATE` in `cardlog.py` restricts CONVICTION to totals, the only market with a forward
record (`pin_move` totals 21-3, n=24). Leans are still logged and graded so the gate stays
measurable. Widening `MARKET_GATE` moves the holdout.

Also: the CONVICTION label was **anti-predictive** that week — CONVICTION 5-9, LEAN 2-2.
And **CAR@TB −3 was a conviction play that lost by 18** while the line-value CONFLICT rule
declined it (`propwatch-line-value-run67.md`). Two systems disagreed on one game and the
line-value rule was right. An earlier note in the ledger claiming CAR@TB "was never a card
play" was wrong; run67's "won 38-20" was the *declined* side winning.

## PIN-GAP: Pinnacle moved, FanDuel behind -- never miss it again (2026-12-13)

`pinscan.py` reads the RAW archive (not the board) and lists every live NFL spread,
total and moneyline where Pinnacle has moved >= 0.5 pt (ML: >= 2pp implied), whether the
move is still at its extreme, and how far FanDuel trails. `pinscan.yml` commits
`PINSCAN.md` every ~10 min via a self-dispatch loop (cron is unreliable here).
`cardlog.py gen` appends every LIVE + FanDuel-behind hit as group **PIN-GAP** (0.5u),
logged and graded separately from §8, so the threshold is measurable.

Why: on 12-13 Pinnacle took KC@CIN's total 46.5 -> 50 (limit $2k -> $20k) with FanDuel on
47.5, then moved the spread -2.5 -> -2 before kickoff. The board's signals on that game
were SPLIT and it was built the same hour Pinnacle crossed 50, so the card never saw it.
Justin found both. **Every card reads PINSCAN.md first.** A PIN-GAP hit on the opposite
side of an open §8 lean is a CONFLICT and must be reported, not silently refused.
`pin_series()` has no moneylines; `pinscan.pin_moneylines()` adds them.
Known feed defect: Action Network's FanDuel row can disagree with FanDuel's own lobby
(NYG@SEA 12-13: AN -7.5, lobby -8.5). Check `props/` lobby lines before quoting a gap.

## Every play on every card is logged and graded (2026-12-15)

Justin: *"Every play should be logged and every trend should be picked up and
continuously tested."* Friend-text cards carry halves, quarters, team totals, props and TD
scorers; none could be graded, so none were logged. Now:
- `python3 cardlog.py add plays.json` logs hand-given plays. Markets:
  `<1h|2h|q4>|<total|spread|ml>`, `<1h|2h|q4>|tt|<home|away>`,
  `prop|<pass_yds|recv_yds|rush_yds|receptions|pass_tds>` (+ `player`),
  `prop|anytime_td` (side `yes`, + `player`). Periods settle from the AN linescore;
  props from `nfl/graded/props.json`; TDs from `data/td_scorers.json` (`tdscorers.py`, ESPN),
  because props.json only records a TD when that market carried a signal.
- **Every card a session gives must be logged with `add` in the same turn**, every
  category. A play not in `cards.json` did not happen as far as the record is concerned.
- `CARDS.md` reports by family (total / spread / moneyline / half-quarter-team total /
  player prop / td scorer) and by group, never pooled.
- `hypotheses.yml` runs `tdscorers.py` and `cardlog.py maintain` after every grader.
- First retro-log (12-13/12-14 friend texts, 39 plays): halves/quarters 8-9, props 4-7,
  TDs pending the scorer feed. Prices on the 12-13 props were not recorded; graded at -110.

## Prediction markets: Kalshi tape + Kalshi/Polymarket prices (2026-12-24)

Justin: prediction markets publish every trade, so they show real money BY SIDE -- unlike
our Action Network splits, which are an undisclosed aggregate copied onto every book row.
- `kalshi.py` / `kalshi.yml` (hourly at :17): every open KXNFLGAME / KXNFLSPREAD /
  KXNFLTOTAL market plus every public trade since the last run -> `raw/kalshi/`,
  `data/kalshi_state.json`, `KALSHI.md`. First run: 775 markets, 160,852 trades, 0 errors.
- **Contract YES-share is NOT a side.** Kalshi takers buy YES on both teams (first run:
  PHI 95%, HOU 92% in one game). The by-side measure is taker DOLLARS backing an outcome:
  YES $ in A's market + NO $ in B's. A favourite's dollar share is inflated by price alone.
- `collect.yml` also archives AN's Kalshi (4727) and Polymarket (4795) PRICES each cycle
  in `raw/actionnet_pm/` -- a SEPARATE folder so no grader median sees two new "books".
  Their `bet_info` is the same copied consensus split, not their own action.
- Polymarket's gamma API lists only NFL futures under tag `nfl`; game markets not found yet.
- **Nothing here is a signal.** Forward-only from 2026-12-24; a rule built on it gets a
  frozen name and date in `hypotheses.py` once games are graded against it.

## New ideas go in `hypotheses.py`, frozen and dated

Added 2026-12-13 because nothing tested NEW ideas -- only the signals already built.
Covers NFL and CBB (`python3 hypotheses.py nfl cbb`), each with its OWN core signal
list. `weather.py` (Open-Meteo, runs in Actions) feeds NFL wind/cold/precip rows; graded
games use OBSERVED weather. `ml.py` is a walk-forward logistic regression per sport x
market -- first read 2026-12-13: CBB totals -0.5%, spreads -5.3%, moneylines -16.4%
(i.e. the model finds nothing beyond the vig in CBB; NFL n=86 is noise). `injuries.py` snapshots ESPN's NFL
injury report every run (raw kept in `raw/espn_injuries/`, summary in `INJURIES.md`);
ESPN serves only the CURRENT report, so injury history starts 2026-12-13 and anything
built on it is forward-only. All of it runs
in `hypotheses.yml` after every grader. Each hypothesis is a named rule with a frozen date; games before that date are
DISCOVERY (in-sample, never a reason to bet), games after are FORWARD. Runs after every
grade-nfl via `hypotheses.yml`, writes `nfl/HYPOTHESES.md`. To test an idea Justin raises,
add a row there -- never re-slice the scorecard by hand. Changing a definition means a
new name and a new date.

First discovery read (86 games, all in-sample): the totals edge is NOT an under edge
(`pin_move` 21-10 under, 21-10 over at close); fading the public ALONE loses in every
market; fade-public-plus-Pinnacle on totals is 20-9, and the Pinnacle half is doing the
work; every core signal is negative at EARLY on totals.

## The register

`claude/propwatch-idea-register.md`, printed on every grader run. Items marked RECORDED
are computed and consumed by nothing. `audit.py` prints how long each has sat there.
Recorded-and-forgotten is the failure mode this repo is prone to.

## Deterministic work goes in Actions. Sessions only judge.

Scheduled Claude tasks **draw down Justin's subscription usage exactly like interactive
sessions do** ("Scheduled tasks draw down subscription usage the same way interactive
sessions do" — the Claude Code scheduled-tasks docs). He was told otherwise at one point
and that was wrong. GitHub Actions is free; a Claude session is not.

Measured 2026-12-03 from each task's own run durations: eight scheduled tasks, ~95 runs
and **~16 hours of session time a week**. The line watch alone was ~9.2h of it (19m 45s
× 28 runs), because step 4 of its prompt rebuilt the Pinnacle series by hand every run.
The props watch fired most often and cost least (2m 41s × 35 = 1.6h).

**The rule this produced:** if a step is deterministic, it goes in a workflow and gets
committed. A session should read a committed artefact, apply judgement, and write prose.
Moving step 4 into `pin_series()` / `pin_verdict()` took it from ~20 minutes to ~3
seconds, and `WATCH.json` lets the task exit in one read when `counts.broken` is 0.
Before adding any step to a scheduled task prompt, ask whether it is arithmetic. If it
is, it belongs in code.

**Nothing that costs usage may be load-bearing.** From 2026-12-04 every scheduled task
on the account failed with `USAGE_LIMIT_REACHED` and kept failing — card grader, line
watch, props watch. Sunday 12-06's card was never logged, Thursday's never graded, and
the only symptom was silence. Justin: *"I'm just trying to figure out ways we can
minimize using so much of my usage up bc I'm running out every week."* So the system of
record is now in the repo, written by Actions, and a session only judges.

- `cards.yml` — 11:40 and 23:40 UTC. `cardlog.py maintain` grades `cards.json` at each
  entry's LOGGED line and price, appends new §8 qualifiers, writes `CARDS.md`.
  **`cards.json` is the system of record; the project doc is a mirror.** The "Propwatch
  — card grader" task is DISABLED — it existed only to move text into the project doc.
- `props.yml` — hourly at :51. `props.py` builds every FanDuel prop/period series and
  the Pinnacle prop join, writes `PROPS_WATCH.{json,md}`. ~27s.
- `watch.yml` — hourly at :21, commits `WATCH.md` + `WATCH.json`
**`collect.yml`'s `continue-on-error: true` is GONE (2026-12-07).** It is why the NFL
collector could die silently for 9.7 hours: a crash five minutes in produced a GREEN
run, the successor was dispatched as normal, and the only symptom was a quiet-looking
market. A dead feed and a dead market are indistinguishable to every reader of this
archive. Safe to remove because the loop exits 0 on its normal path and the self-dispatch
step carries `if: always()`, so the chain still continues — a crash just shows RED now.
`audit.py` section 0 is the second line of defence.

- `probe_an.yml` — daily, tests whether Action Network serves a line-movement history
  endpoint. The endpoint we collect (`/web/v2/scoreboard/nfl?period=game`) does **not**:
  an odds row is `{book_id, type, side, odds, value, bet_info{tickets,money}}` with no
  timestamp and no history. Our own snapshot cadence is the only movement record we
  have. Results land in `data/_an_probe.json`; the candidate paths are guesses.

## Props: the biggest forward sample in the project, and it says mostly no

Justin, 2026-12-07: *"I feel like you never even feed me props either which we need to
fix."* Five weeks of cards, zero props. The reason is measured, not an oversight.

Props carry the biggest forward sample here. **Refreshed 2026-12-24 from
`nfl/PROPS_SCORECARD.md` FORWARD/CLOSE (2,284 forward props). The table that stood here
until then (`pin_lead` 47-36 +7.2%) was stale, and every card prompt quoted it:**

| signal | forward CLOSE | ROI | status |
|---|---|---|---|
| `pin_value` | 277-300 | −10.6% | DROP |
| `pin_price` | 75-195 | −19.3% | DROP |
| `fd_move` | 646-622 | −2.9% | no edge |
| `fd_juice` | 361-280 | +0.3% | no edge — **56.3% hit rate, flat money** |
| `pin_lead` | **75-71** | **−3.7%** | **no edge — no longer the positive cell** |
| `td_steam` | 26-66 | −2.8% | no edge |
| **`fd_move` at EARLY** | **66-42** | **+17.0%** | the only positive prop cell, PROMOTE, n=108 |

`fd_move` EARLY: hit 61.1% against 50.8% expected, z≈+2.1, which is **inside** the
806-cell chance band (~18 cells at z≥2.0). *When* you take a prop move may matter more than
that it moved. A hypothesis that has earned attention, not a reason to bet.

**`PROPS_WATCH.json`'s PIN LEADING bucket was 100% false until 2026-12-24.** FanDuel's
O/U runners read `"<Player> Over"`, so the substring join to Pinnacle never matched a real
over/under prop. Only handicap-0 scorer, drive and leader markets joined, and they joined
across games, because Pinnacle's prop key had no game in it: 48 of 48 entries, 40 of them
finished games. `match_pin` now requires the same game, an exact `<player> <stat>`
description via `FD_TO_PIN_STAT`, and a similar number, and a market FanDuel no longer
lists cannot be PIN LEADING. Joins went from 3,443 (all junk) to 420. The `pin_lead`
**grader** record above is computed in the props grader, not by `props.py`, so this fix
does not change it. Whether that grader's join has the same defect is **untested**.

`fd_juice` is the standing proof that hit rate is the wrong currency, alongside
`money_level` on sides.

**Pinnacle risks $1,000–$3,000 on a prop at kickoff against $75,000 on a side**, and
$250–$500 earlier in the week. The sharpest book in the world is saying it is 25–75×
less confident in its own prop number. Never size or frame a prop like a side.

Three bugs in `props.py`, each caught by a number being absurd:
- Measuring movement across the **whole week** flagged 4,380 of 9,953 markets. Over
  seven days nearly every prop moves once, so "it moved" carries no information.
  Windowed to 3h (MOVING) and 8h (PIN LEADING). RETRACED stays week-scale.
- The Pinnacle join on **name and stat alone** made 6 of 6 PIN LEADING entries false:
  *"Cooper Kupp Most Receiving Yards"* is a game-leader market at handicap 0, joined to
  Pinnacle's *"Kupp Total Receiving Yards 26.5"*. **The numbers must agree too.**
- `--at=` replay admitted points *after* the replay moment, giving 758 MOVING on a
  Sunday replay against 48 live. Bounded to `0 <= age <= hours`.

Use `python3 props.py --at=2026-12-06T1500Z` to replay a past moment and check an empty
bucket is really empty rather than broken. On that Sunday it finds 13 PIN LEADING; a
Monday-night board finds 0. `JUICE_PP=3.0` is a guess and should be set from data.

## The scheduled line watch

`watch.py` runs on a schedule, writes `WATCH.md` and commits it every run. BROKEN /
LOADED / FOLLOWED. The committed `WATCH.md` IS the prior state — compare against it via
git history, never against memory, and **before calling anything a new crossing, diff the
FILE** (`git diff <last WATCH.md commit> HEAD -- watch.py`), not the commit list, which is
noisy from collector commits. A detector change makes two consecutive boards
non-comparable; when one has happened, run the previous version against the current
snapshot before saying a market moved. That rule exists because a rewrite on 2026-11-24
put a market in BROKEN with no market event behind it.

Run logs, and they are a CHAIN that casual search does not surface:
`claude/propwatch-watch-runs.md` holds runs 1-3 **and the procedure above**, then
`claude/propwatch-watch-run4.md`, `-run5.md`, `-run6.md`, one per run. **Read the latest
one before reading any `WATCH.md` bucket as a new setup** — most entries on any given
board are re-reports with the kill already written down, and each run ends with
pre-declared conditions that the next run is expected to resolve by name.

Standing debts as of run 6: **no closers have ever been stored for a declined board**
(ten of them now), so the watch has no feedback loop; and the single positive price rung
has decayed to nothing by the following run five runs running, which is latency, not edge.

## Before building a signal from a data cut

Ask what mechanism it trades against, and whether that mechanism is documented anywhere
outside our own archive. A correlation with no mechanism is a hypothesis. A mechanism
that shows up in the data is a finding.

## Known traps in the code

- **NFL stores pin rows as `(t, ty, d, pts, PRICE, LIMIT)`; CBB stores
  `(t, ty, d, pts, LIMIT, price)`.** Fields 4 and 5 are swapped between the two graders.
  Reading index 4 as a limit in NFL produced "Pinnacle limit of $105".
- Cross-book lead-lag is measurable ACROSS snapshots, not within one. All seven books
  share our snapshot timestamp, so sub-snapshot ordering is gone — but which snapshot a
  book first showed a new number is recorded for every book in every snapshot. That is
  ordering at 3 min (inside 2h of kickoff) / 10 min / 60 min resolution. **This file
  previously called it "permanently unmeasurable", which was wrong and closed the line
  of analysis for two days.** `xbook.py` measures it. Steam as breadth is still valid
  and still unbuilt.
- **The books are NAMED, and one of them was never a book** (2026-12-11, re-verified
  2026-12-18). Four independent outside catalogues reading the same AN feed give
  **15 = Action Network's CONSENSUS row, 30 = the opener, 68 = DraftKings,
  69 = FanDuel, 71 = BetRivers, 75 = BetMGM**. **49 = Caesars NV** — named 2026-12-22 by
  Action Network's OWN directory (`/web/v1/books`, archived daily in `data/_an_books.json`
  since 12-20), which also confirms every id above and 123 = Caesars NJ, 79 = bet365 NJ.
  49 is a real traded book (below) and a NEVADA instance. Ids are **state-specific** —
  these are the New Jersey instances, so no price here is necessarily available in
  Florida (Hard Rock FL is id 2725 and we do not collect it).
- **`bookaudit.py` is the test that tells a book from a derived row**, and it must be
  run before any id is scored as a book. Over 3,240 snapshots / 191,698 cells with ≥3
  books, how often an id sits strictly OUTSIDE [min,max] of the others:
  **consensus(15) 0.03%, b49 2.44%, BetMGM 4.14%, DraftKings 4.33%, FanDuel 6.10%,
  BetRivers 10.50%, opener(30) 87.60%**. A median is pinned between its inputs and
  essentially cannot leave the field; a trader disagrees with everyone sometimes. So
  **15 is derived and 49 is a real book with narrow coverage** (present in 69.4% of
  cells). `xbook.py` scored 15 as a book until 12-11 and a derived row cannot lead, so
  it tied for the lead in every event it joined and inflated the null for every real
  book. Excluding 15 and 30, verified against `git show origin/main:xbook.py` on the
  identical 3,240-snapshot archive: **BetMGM +5.3/z+4.73 → +8.2/z+6.87; FanDuel
  −8.8/z−4.42 → −10.1/z−5.05; DraftKings −3.3/−2.27 → −4.4/−2.98; BetRivers
  −1.5/−1.15 → −3.6/−2.67; b49 +0.6/+0.48 → +1.3/+0.98.** Every real book moved away
  from zero. **This measures who moves FIRST and says nothing about whether moving
  first predicts the close. There is no ROI figure.** BetMGM's mechanism is documented
  and is NOT sharp money: Entain bought Angstrom Sports (~$266m, 2023) to price it off
  models, and a model-priced book reprices on news before money arrives — so it should
  lead NEWS-driven moves and not flow-driven ones. Untested.
- **THE SPLITS ARE NOT FANDUEL'S. They are Action Network's consensus-row aggregate,
  copied onto every book row** (2026-12-18). Within a cell, `bet_info` is byte-identical
  across ids 15/49/68/69/71/75 — 97.2–98.0% of cells for every one of them, not just
  bk15 — and bk30 carries none. An outside source reading the same feed says the splits
  live on the consensus row. **Consequences:** (1) the 12-11 argument that bk15 was
  derived *because* its `bet_info` matched FanDuel's in 98.0% of cells was not evidence
  — every book matches — and must not be quoted again; the bk15 finding stands on the
  outside-field measure instead. (2) `rlm`, `rlm_quiet`, `rlm_ratio`, `sharp_gap`,
  `money_*` and every volume slice are **not** fading FanDuel's customers, as this file
  and the register have said all season; they fade an Action Network aggregate of
  undisclosed composition. No record changes and nothing needs regrading — the numbers
  are the same numbers — but the Everson/Prime disagreement is no longer "two books'
  clienteles differ", it is "we do not know what our splits aggregate".
- **`watch_prices.py` priced bk15 as a bettable rung.** `price_board` takes the max EV
  across books, so the top of the price board could be a price available at no
  sportsbook. Both 15 and 30 are now in `EXCLUDE_BOOKS`, and bk15 is out of `watch.py`'s
  books column.
- **Action Network dropped FanDuel from the CBB feed after 2026-12-11T04:57Z** (NFL still
  has it). Every CBB signal reads book 69, so the board went blank for Dec 11-12 with no
  error. Fixed 2026-12-12: `collect.py` now keeps the split on book 15 (AN consensus,
  identical to 69's split in 98.0% of cells) and `cbb/fdref.py` rebuilds the reference
  from **FanDuel's own lobby line** + that split. Book 15's LINE is never the reference --
  it equals FanDuel's only 79.5% (spreads) / 68.8% (totals). Join validated on 299 book-69
  games 12-04..10: 278 matched, 0 side flips, closing line within 1 pt on 99.6% of
  spreads / 97.4% of totals. Dec 11-12 split series are LOST (only one raw payload a day).
  The board now prints a FEED WARNING whenever FanDuel's last row trails the newest
  snapshot by > 6h -- an empty board must never again look like a quiet slate.
- **Action Network's NFL FanDuel LINE froze at 2026-12-11T00:02Z** (rows kept arriving,
  line/price never changed; the split stayed live). Found 12-13 when FanDuel's lobby had
  PIT@JAX at 37.5 against AN's 39.5. Every card number and every follow_move/rlm call from
  12-11 to 12-13 21:20Z read a frozen line, and several 12-13 card prices were never on
  FanDuel (CHI@MIA quoted 40.5, lobby 39.5; KC@CIN 47.5 vs 49.5). `nfl_fdref.py` now splices
  the lobby line into the grader, `watch.fd_series` and `pinscan` from the freeze on.
  **Before quoting any FanDuel number, it must come from the lobby, not AN.**
- **`nfl_fdref.load_lobby` must load from `FREEZE_FROM`, never a rolling window.** With
  `days=10`, on 2026-12-23 the 12-13 lobby files aged out and 11 graded 12-13/12-14 games
  reverted to AN's frozen line -- `follow_move` totals 36-17 -> 31-18 with zero new games.
  Fixed 12-24. A record that moves without new games is a bug.
- CBB series must be truncated at tip. Not doing so contaminated 26.7% of series and
  changed 10% of graded closes.
- Moneyline openers are `[handicap, price]`; index 0 is a literal 0 for a moneyline.

## NCAAF (college football) -- graded automatically from 2026-12-26

`.github/workflows/grade_ncaaf.yml` is `grade_cbb.yml` pointed at `ncaaf/` (the NCAAF collector was
built from the CBB one and writes the same layout; `ncaaf/fdref.py` is a copy of `cbb/fdref.py`).
Every 3 hours it writes `ncaaf/SCORECARD.md`, `ncaaf/BOARD.md`, `ncaaf/graded/{games,summary}.json`.
No session work is needed for a CFB card: read `ncaaf/BOARD.md` exactly as you would `cbb/BOARD.md`.
The signal rules were chosen on CBB, so EVERY NCAAF game is out-of-sample to them (0 fit / all
forward). First run 2026-12-26: 99 graded games, 6 finals unmatched. Key numbers 3/7/10/14 apply.
Same CBB code traps (Pinnacle row field order, truncate at kickoff). Bowl season is sparse; the real
sample arrives next September.
