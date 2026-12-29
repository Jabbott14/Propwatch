# Propwatch audit

Generated 2026-12-29 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-29
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    not in the last 1 commits (shallow clone — not a failure)
  CBB collector    last    0.1h ago  (2026-12-29T20:39:56Z)
  NCAAF collector  not in the last 1 commits (shallow clone — not a failure)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             SOURCES FAILING as of 2026-12-29T20:21:44Z:
      vsin           HTTPError: HTTP Error 403: Forbidden
      vsin_circa     HTTPError: HTTP Error 403: Forbidden
      (that run reported pulls_fail=0 — the counter
       covers prop requests only, not these)
  cbb              all sources OK as of 2026-12-29T20:39:44Z
  ncaaf            all sources OK as of 2026-12-29T20:35:24Z

  1 feed/source problem(s). EVERY NUMBER BELOW THAT DEPENDS ON THEM IS SUSPECT --
  a dead feed does not look like an error downstream, it looks like a quiet
  market. Check the Actions tab before trusting anything in sections 2-5.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 8 OPEN (not built)

  [RECORDED]      37d  signals that are strict SUBSETS of other signals are graded against the wrong thing  <-- STALE
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      37d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling  <-- STALE
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      36d  the NFL collector dies silently and nothing notices  <-- STALE
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      37d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals  <-- stale
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      37d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports  <-- stale
             raw limits still compared

  [OPEN    ]      37d  steam = many books moving at once  <-- stale
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      37d  our own closing-line model, to price independently of the books  <-- stale
             needs hoopR

  [OPEN    ]      37d  Circa as a second sharp reference alongside Pinnacle  <-- stale
             raw/vsin_circa collected, never parsed

  [OPEN    ]      37d  record each book's OWN observed change time, not our snapshot time  <-- stale
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      37d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.  <-- stale
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      37d  'the public' is one book's clientele, not a fact about the world  <-- stale
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits. || 2026-12-18, THE PREMISE OF THIS ITEM IS WRONG IN A WAY THAT MATTERS, and the correction is bigger than the item. The splits in this archive are NOT FanDuel's. Action Network attaches ONE bet_info block to EVERY book row in a cell: over 3,240 snapshots the tickets/money percentages are identical to book 69's in 97.2-98.0% of cells for ids 15, 49, 68, 71 AND 75 alike, and bk30 carries none. Verified on individual cells too -- 23/36 on all six ids of the same game. An outside source reading this feed says the splits live on the consensus row (15). So every fade/RLM signal reads an ACTION NETWORK AGGREGATE of undisclosed composition, not one book's clientele. NOTHING NEEDS REGRADING -- the numbers are the same numbers and no record changes -- but the framing changes: the Everson/Prime disagreement is no longer 'two books' clienteles differ', it is 'we do not know what our splits aggregate'. Also closes the cheap hope that bk15's bet_info was a second source of splits: there is exactly one source, and there never was a per-book one.

  3 recorded item(s) past 14 days. Each is a feature being
  computed on every run and read by no grading code. Either grade it (which moves
  the holdout -- that cost is deliberate) or move it to TESTED with a result.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      2615  period=all (fit+fwd re-counted)
      1510  signal pair (derived from singles)
      1418  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 681
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 77    expected-by-chance   67.4   nothing here
    |z| >= 2.0   observed 42    expected-by-chance   31.0   marginally above chance
    |z| >= 2.5   observed 12    expected-by-chance    8.5   marginally above chance
    |z| >= 3.0   observed 2     expected-by-chance    1.8   nothing here

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   427 cells   257 positive / 170 negative   mean z +0.23   sign test p=0.000
         money_moving       n= 40  mean z -0.22
         pre_move           n=  2  mean z -0.07
         sharp_gap          n= 49  mean z +0.09
         follow_move        n= 61  mean z +0.42
         pin_rlm            n= 15  mean z +0.58
         rlm                n=  5  mean z +0.60

  FIT   254 cells   143 positive / 111 negative   mean z +0.03   sign test p=0.052
         money_moving       n= 30  mean z -0.49
         consensus_gap      n= 29  mean z -0.37
         pin_move           n= 18  mean z -0.17
         money_level        n= 38  mean z +0.39
         rlm_ratio          n= 12  mean z +0.49
         pin_rlm            n= 12  mean z +0.61

  Read the two mean-z lines together. Noise is 0 and 0. Overfit-then-failed is
  positive fit and 0 forward. Positive fit and NEGATIVE forward is a third thing,
  and the cells are not independent of each other (same games, nested slices), so
  the p-value above is optimistic. Treat it as a question, not a result.

  ### FORWARD (out of sample -- evidence)  (427 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  nfl   pin_move               close  total     all             48-23   67.6   50.0   17.6    28.6   2.97
  nfl   pin_move               close  total     40k+ bets       48-23   67.6   50.0   17.6    28.6   2.97
  cbb   pin_value              close  spread    1-3k bets     207-153   57.5   50.0    7.5     7.4   2.85
  cbb   follow_move            early  moneyline all           394-336   54.0   49.0    5.0    -2.0   2.69
  nfl   follow_move            close  total     all             42-22   65.6   49.9   15.7    25.0   2.52
  nfl   follow_move            close  total     40k+ bets       42-22   65.6   49.9   15.7    25.0   2.52
  cbb   consensus_gap          close  total     3k+ bets        52-30   63.4   50.0   13.4    20.2   2.43
  cbb   follow_move            close  total     <1k bets        98-67   59.4   50.0    9.4    13.6   2.41
  cbb   pin_value              close  total     all           369-307   54.6   50.0    4.5     3.5   2.38
  ncaaf sharp_gap              close  total     pin $2k+        33-50   39.8   52.8  -13.1   -24.1  -2.38
  ncaaf money_moving           close  total     pin $2k+        33-50   39.8   52.8  -13.1   -24.0  -2.38
  cbb   follow_move            early  spread    first seen l     22-9   71.0   49.7   21.3    36.3   2.37

  ### FIT (in sample -- hypotheses only)  (254 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  cbb   consensus_gap          close  moneyline all           141-279   33.6   44.9  -11.3   -20.0  -4.67
  cbb   consensus_gap          close  moneyline 1-3k bets      89-167   34.8   46.1  -11.4   -22.6  -3.64
  cbb   consensus_gap          early  moneyline all            71-127   35.9   45.3   -9.4   -22.9  -2.67
  cbb   rlm_quiet              close  total     pin $1-2k       25-47   34.7   50.2  -15.5   -33.4  -2.63
  cbb   consensus_gap          early  moneyline <1k bets       60-107   35.9   45.9  -10.0   -28.1  -2.59
  cbb   money_level            close  moneyline 1-3k bets      268-82   76.6   70.4    6.2    -0.0   2.53
  cbb   consensus_gap          close  moneyline pin $2k+        53-84   38.7   48.8  -10.1   -12.5  -2.37
  cbb   pin_value              close  total     pin limit <$    86-59   59.3   49.8    9.5    12.6   2.29
  cbb   rlm_quiet              close  moneyline pin $2k+        26-40   39.4   27.2   12.2    -4.6   2.23
  cbb   consensus_gap          close  moneyline <1k bets        21-55   27.6   40.1  -12.5   -39.2  -2.22
  cbb   money_level            close  total     3k+ bets        89-63   58.6   49.8    8.7    11.4   2.16
  cbb   money_delta            close  moneyline 1-3k bets       24-98   19.7   28.4   -8.8   -28.6  -2.14

## 3. OPEN QUESTIONS, AGED

  [   37d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?  <-- UNTOUCHED
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it OUTSIDE RESEARCH 2026-11-27 (claude/propwatch-microstructure.md): the only peer-reviewed mechanism found (Krieger & Fodor 2013, CBB) points at game PROMINENCE, not the limit, and predicts the effect on SPREADS where we read nothing -- and the Pinnacle limit is substantially a clock. Pre-declared test there is a per-game power-conference prominence field, not another limit slice.  (owner: unassigned)

  [   37d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?  <-- UNTOUCHED
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   37d] Does the volume/attention thesis hold in NFL, where public bias is stronger?  <-- UNTOUCHED
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   37d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?  <-- UNTOUCHED
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   37d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?  <-- UNTOUCHED
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: OUTSIDE RESEARCH 2026-12-25 (claude/propwatch-microstructure.md): two documented mechanisms for a retail number that moves with little money behind it -- (1) COPYING: retail books source and move lines off market makers (Pinnacle/Circa), so the move was caused by money elsewhere, already priced when we see it; (2) HEAD FAKES: a small bet on the side a bettor does NOT want, placed at a book others copy, to drag the market before the real bet goes the other way (ESPN Chalk; WNBA All-Star total 248->252 at Circa, copied to ~250 elsewhere, closed 197). rlm_ratio requires money on the moved-to side and so screens out both. Pre-declared test frozen 2026-12-25 in hypotheses.py: rlmq_pin / rlmq_nopin / rlmr_pin / rlmr_nopin. Prediction: nopin < pin, gap LARGER for rlm_quiet than rlm_ratio. DISCOVERY (in-sample, CBB close) does NOT support the second half: Pinnacle agreement helps both filters in all 3 markets, but the gap is no larger for rlm_quiet (totals ROI -4.9 vs -6.7, against rlm_ratio +6.0 vs -3.1), and rlm_quiet stays below rlm_ratio even where Pinnacle agrees. Mechanism exists; it does not yet explain the split. FORWARD decides; NFL n is too small to read.  (owner: unassigned)

  [   37d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?  <-- UNTOUCHED
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   37d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?  <-- UNTOUCHED
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   37d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?  <-- UNTOUCHED
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   36d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?  <-- UNTOUCHED
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   35d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.  <-- UNTOUCHED
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

  [   18d] What is Action Network book 49, and is it a derived row like book 15 rather than a sportsbook?
           why: Outside research named 15/30/68/69/71/75 and no catalogue names 49.
           next: NAME ANSWERED 2026-12-22: Action Network's own book directory (https://api.actionnetwork.com/web/v1/books, HTTP 200, archived in data/_an_books.json by probe_an.yml since 2026-12-20) names 49 = 'Caesars NV', and agrees with the four outside catalogues on every other id (15 Consensus, 30 Open, 68 DK NJ, 69 FanDuel NJ, 71 BetRivers NJ, 75 BetMGM NJ, 123 Caesars NJ). 49 is a Nevada instance, so its prices are not available to Justin in Florida either. Closed. Earlier text: SUBSTANCE ANSWERED 2026-12-18. bookaudit.py: 49 sits strictly outside the field in 2.44% of cells against consensus(15) at 0.03%. 49 is a TRADED book with narrow coverage (69.4% of cells); it stays in xbook.py. Lead effect decayed to +1.3/z=+0.98. Do not spend another session on the name; if AN's directory ever becomes reachable (probe_an.yml writes data/_an_books.json daily), read it for free.  (owner: unassigned)

  [   18d] Does BetMGM moving first predict the CLOSE, or is leading only a property of how its prices are produced?
           why: xbook.py reads BetMGM(75) +8.2pp over null, z=+6.87, and FanDuel(69) -10.1pp, z=-5.05, on 3,240 snapshots with the derived rows removed. The measurement is WHO MOVES FIRST and there is no ROI figure attached. The documented mechanism is model pricing (Entain/Angstrom), not sharp money.
           next: score each lead event by whether the leader's direction matched the eventual CLOSE, split by market -- NEVER pooled. Secondary: split lead events into NEWS-driven and FLOW-driven.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  50.1% n=335 ROI   -3.3   without  50.1% n=1103 ROI   -4.2   lift   +0.0pt /   +0.9ROI  z +0.00
    spread    all    FWD  with  50.2% n=241 ROI   -3.1   without  51.4% n=681 ROI   -1.6   lift   -1.2pt /   -1.6ROI  z -0.32
    spread    <1k         with  39.5% n= 38 ROI  -23.2   without  51.3% n=158 ROI   -2.0   lift  -11.8pt /  -21.2ROI  z -1.31
    spread    <1k    FWD  with  44.8% n= 29 ROI  -12.4   without  53.0% n=100 ROI   +1.6   lift   -8.2pt /  -14.0ROI  z -0.78
    spread    1-3k        with  53.9% n=193 ROI   +4.0   without  51.2% n=707 ROI   -2.1   lift   +2.7pt /   +6.2ROI  z +0.66
    spread    1-3k   FWD  with  54.9% n=133 ROI   +6.1   without  52.4% n=429 ROI   +0.4   lift   +2.4pt /   +5.7ROI  z +0.49
    spread    3k+         with  47.1% n=104 ROI   -9.6   without  46.2% n=238 ROI  -11.8   lift   +0.9pt /   +2.2ROI  z +0.15
    spread    3k+    FWD  with  44.3% n= 79 ROI  -15.3   without  47.4% n=152 ROI   -9.3   lift   -3.1pt /   -6.1ROI  z -0.44
    total     all         with  49.0% n=676 ROI   -5.9   without  51.8% n=1057 ROI   -1.4   lift   -2.8pt /   -4.5ROI  z -1.13
    total     all    FWD  with  50.6% n=480 ROI   -2.6   without  51.6% n=647 ROI   -1.8   lift   -1.0pt /   -0.9ROI  z -0.33
    total     <1k         with  61.6% n=112 ROI  +18.4   without  49.6% n=135 ROI   -5.5   lift  +12.0pt /  +23.9ROI  z +1.88
    total     <1k    FWD  with  62.4% n= 85 ROI  +19.9   without  55.6% n= 81 ROI   +5.5   lift   +6.8pt /  +14.5ROI  z +0.89
    total     1-3k        with  46.8% n=412 ROI  -10.0   without  52.8% n=667 ROI   +0.5   lift   -5.9pt /  -10.6ROI  z -1.89
    total     1-3k   FWD  with  47.7% n=287 ROI   -8.2   without  53.1% n=405 ROI   +1.0   lift   -5.4pt /   -9.1ROI  z -1.39
    total     3k+         with  45.4% n=152 ROI  -12.8   without  50.2% n=255 ROI   -4.3   lift   -4.8pt /   -8.5ROI  z -0.94
    total     3k+    FWD  with  49.1% n=108 ROI   -5.7   without  46.0% n=161 ROI  -12.3   lift   +3.1pt /   +6.6ROI  z +0.50
    moneyline all         with  29.4% n=691 ROI   -9.0   without  70.8% n=944 ROI   -4.8   lift  -41.4pt /   -4.2ROI  z -16.57   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  28.3% n=527 ROI  -11.4   without  68.9% n=582 ROI   -4.8   lift  -40.6pt /   -6.6ROI  z -13.51   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  28.1% n= 89 ROI   +0.6   without  73.2% n=157 ROI   -7.5   lift  -45.2pt /   +8.1ROI  z -6.87   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  26.8% n= 71 ROI   +3.1   without  73.9% n= 88 ROI   -5.6   lift  -47.1pt /   +8.8ROI  z -5.91   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  27.9% n=430 ROI  -11.8   without  73.4% n=533 ROI   -3.1   lift  -45.5pt /   -8.8ROI  z -14.05   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  27.2% n=323 ROI  -14.0   without  70.5% n=325 ROI   -3.5   lift  -43.2pt /  -10.6ROI  z -11.00   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  33.7% n=172 ROI   -7.0   without  63.8% n=254 ROI   -6.8   lift  -30.1pt /   -0.2ROI  z -6.09   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  31.6% n=133 ROI  -12.7   without  63.3% n=169 ROI   -6.8   lift  -31.7pt /   -5.9ROI  z -5.48   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  49.1% n=212 ROI   -6.3   without  50.3% n=1226 ROI   -3.6   lift   -1.3pt /   -2.7ROI  z -0.34
    spread    all    FWD  with  49.2% n=126 ROI   -5.9   without  51.4% n=796 ROI   -1.4   lift   -2.2pt /   -4.5ROI  z -0.45
    spread    1-3k        with  50.4% n=133 ROI   -3.8   without  52.0% n=767 ROI   -0.3   lift   -1.6pt /   -3.5ROI  z -0.35
    spread    1-3k   FWD  with  51.2% n= 80 ROI   -2.0   without  53.3% n=482 ROI   +2.4   lift   -2.1pt /   -4.4ROI  z -0.34
    spread    3k+         with  44.1% n= 59 ROI  -15.8   without  47.0% n=283 ROI  -10.2   lift   -2.9pt /   -5.6ROI  z -0.41
    spread    3k+    FWD  with  40.0% n= 35 ROI  -23.7   without  47.4% n=196 ROI   -9.1   lift   -7.4pt /  -14.5ROI  z -0.81
    total     all         with  53.1% n=603 ROI   +1.8   without  49.4% n=1130 ROI   -5.8   lift   +3.7pt /   +7.5ROI  z +1.46
    total     all    FWD  with  52.5% n=377 ROI   +0.8   without  50.5% n=750 ROI   -3.6   lift   +2.0pt /   +4.4ROI  z +0.63
    total     <1k         with  62.4% n= 85 ROI  +20.0   without  51.2% n=162 ROI   -2.3   lift  +11.1pt /  +22.3ROI  z +1.67
    total     <1k    FWD  with  63.2% n= 57 ROI  +21.4   without  56.9% n=109 ROI   +8.4   lift   +6.3pt /  +13.0ROI  z +0.78
    total     1-3k        with  52.7% n=376 ROI   +0.9   without  49.4% n=703 ROI   -5.8   lift   +3.3pt /   +6.8ROI  z +1.03
    total     1-3k   FWD  with  52.7% n=224 ROI   +1.1   without  50.0% n=468 ROI   -4.7   lift   +2.7pt /   +5.7ROI  z +0.66
    total     3k+         with  48.6% n=142 ROI   -6.9   without  48.3% n=265 ROI   -7.8   lift   +0.3pt /   +0.9ROI  z +0.06
    total     3k+    FWD  with  45.8% n= 96 ROI  -12.1   without  48.0% n=173 ROI   -8.3   lift   -2.1pt /   -3.7ROI  z -0.34
    moneyline all         with  29.2% n=462 ROI   -8.4   without  62.7% n=1173 ROI   -5.9   lift  -33.5pt /   -2.5ROI  z -12.23   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  28.0% n=343 ROI  -12.0   without  59.3% n=766 ROI   -6.1   lift  -31.3pt /   -5.9ROI  z -9.63   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  31.0% n= 58 ROI   +7.1   without  64.9% n=188 ROI   -8.2   lift  -33.9pt /  +15.3ROI  z -4.55   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  30.2% n= 43 ROI  +16.5   without  61.2% n=116 ROI   -8.5   lift  -31.0pt /  +25.0ROI  z -3.48   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  28.2% n=294 ROI  -10.5   without  64.0% n=669 ROI   -5.4   lift  -35.7pt /   -5.0ROI  z -10.24   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  28.4% n=215 ROI  -11.5   without  59.1% n=433 ROI   -7.3   lift  -30.8pt /   -4.2ROI  z -7.37   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  30.9% n=110 ROI  -11.0   without  58.9% n=316 ROI   -5.5   lift  -28.0pt /   -5.5ROI  z -5.05   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  25.9% n= 85 ROI  -27.4   without  58.5% n=217 ROI   -2.4   lift  -32.6pt /  -25.1ROI  z -5.10   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  55.1% n=138 ROI   +5.1   without  49.1% n=1016 ROI   -6.1   lift   +6.0pt /  +11.2ROI  z +1.31
    spread    all    FWD  with  57.3% n= 89 ROI   +9.2   without  50.3% n=654 ROI   -3.8   lift   +7.0pt /  +13.1ROI  z +1.24
    spread    1-3k        with  56.3% n= 87 ROI   +7.4   without  52.1% n=635 ROI   -0.3   lift   +4.2pt /   +7.8ROI  z +0.74
    spread    1-3k   FWD  with  58.9% n= 56 ROI  +12.3   without  54.5% n=404 ROI   +4.2   lift   +4.5pt /   +8.2ROI  z +0.63
    spread    3k+         with  48.8% n= 43 ROI   -6.4   without  43.0% n=242 ROI  -18.0   lift   +5.9pt /  +11.6ROI  z +0.71
    spread    3k+    FWD  with  48.1% n= 27 ROI   -8.0   without  41.4% n=162 ROI  -21.3   lift   +6.8pt /  +13.2ROI  z +0.66
    total     all         with  55.2% n=377 ROI   +5.8   without  50.2% n=793 ROI   -4.3   lift   +5.0pt /  +10.2ROI  z +1.59
    total     all    FWD  with  56.0% n=234 ROI   +7.5   without  50.6% n=539 ROI   -3.6   lift   +5.3pt /  +11.1ROI  z +1.36
    total     <1k         with  61.8% n= 55 ROI  +18.9   without  55.1% n= 98 ROI   +5.0   lift   +6.7pt /  +13.9ROI  z +0.81
    total     <1k    FWD  with  61.3% n= 31 ROI  +18.0   without  59.7% n= 67 ROI  +13.5   lift   +1.6pt /   +4.5ROI  z +0.15
    total     1-3k        with  55.6% n=225 ROI   +6.6   without  48.7% n=493 ROI   -7.3   lift   +6.9pt /  +13.8ROI  z +1.71
    total     1-3k   FWD  with  55.7% n=140 ROI   +7.0   without  48.6% n=325 ROI   -7.5   lift   +7.1pt /  +14.5ROI  z +1.40
    total     3k+         with  50.5% n= 97 ROI   -3.2   without  51.5% n=202 ROI   -1.8   lift   -1.0pt /   -1.4ROI  z -0.16
    total     3k+    FWD  with  54.0% n= 63 ROI   +3.3   without  51.0% n=147 ROI   -2.7   lift   +2.9pt /   +6.0ROI  z +0.39
    moneyline all         with  34.2% n=266 ROI  +14.9   without  57.2% n=446 ROI   -1.9   lift  -23.0pt /  +16.8ROI  z -5.93   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  33.3% n=189 ROI  +13.1   without  57.2% n=313 ROI   +0.9   lift  -23.9pt /  +12.2ROI  z -5.18   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  35.7% n= 28 ROI  +56.5   without  55.1% n= 49 ROI   -9.7   lift  -19.4pt /  +66.2ROI  z -1.64   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  35.8% n=165 ROI  +16.7   without  59.6% n=235 ROI   +2.6   lift  -23.8pt /  +14.1ROI  z -4.69   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  34.7% n=121 ROI  +10.7   without  60.8% n=166 ROI   +8.7   lift  -26.1pt /   +2.0ROI  z -4.37   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  30.1% n= 73 ROI   -5.0   without  54.3% n=162 ROI   -6.1   lift  -24.2pt /   +1.1ROI  z -3.44   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  28.0% n= 50 ROI   -8.9   without  52.9% n=119 ROI   -7.0   lift  -24.9pt /   -2.0ROI  z -2.97   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NFL

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  31.6% n= 38 ROI  -38.3   without  53.0% n= 66 ROI   +1.6   lift  -21.5pt /  -40.0ROI  z -2.12
    spread    all    FWD  with  39.3% n= 28 ROI  -23.0   without  51.3% n= 39 ROI   -1.9   lift  -12.0pt /  -21.1ROI  z -0.97
    spread    3k+         with  31.6% n= 38 ROI  -38.3   without  53.0% n= 66 ROI   +1.6   lift  -21.5pt /  -40.0ROI  z -2.12
    spread    3k+    FWD  with  39.3% n= 28 ROI  -23.0   without  51.3% n= 39 ROI   -1.9   lift  -12.0pt /  -21.1ROI  z -0.97
    total     all         with  62.2% n= 37 ROI  +18.1   without  63.0% n= 46 ROI  +20.6   lift   -0.9pt /   -2.4ROI  z -0.08
    total     all    FWD  with  66.7% n= 30 ROI  +26.9   without  64.7% n= 34 ROI  +23.4   lift   +2.0pt /   +3.5ROI  z +0.16
    total     3k+         with  62.2% n= 37 ROI  +18.1   without  63.0% n= 46 ROI  +20.6   lift   -0.9pt /   -2.4ROI  z -0.08
    total     3k+    FWD  with  66.7% n= 30 ROI  +26.9   without  64.7% n= 34 ROI  +23.4   lift   +2.0pt /   +3.5ROI  z +0.16
    moneyline all         with  24.5% n= 49 ROI  -31.3   without  70.0% n= 70 ROI   +1.9   lift  -45.5pt /  -33.2ROI  z -4.89   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  31.2% n= 32 ROI  -10.1   without  65.4% n= 52 ROI   -7.0   lift  -34.1pt /   -3.1ROI  z -3.04   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  24.5% n= 49 ROI  -31.3   without  70.0% n= 70 ROI   +1.9   lift  -45.5pt /  -33.2ROI  z -4.89   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  31.2% n= 32 ROI  -10.1   without  65.4% n= 52 ROI   -7.0   lift  -34.1pt /   -3.1ROI  z -3.04   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    moneyline all         with  27.6% n= 29 ROI  -30.9   without  58.9% n= 90 ROI   -5.6   lift  -31.3pt /  -25.4ROI  z -2.93   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  27.6% n= 29 ROI  -30.9   without  58.9% n= 90 ROI   -5.6   lift  -31.3pt /  -25.4ROI  z -2.93   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm improve on its parent follow_move?
    spread    all         with  29.3% n= 41 ROI  -42.9   without  55.6% n= 63 ROI   +6.5   lift  -26.3pt /  -49.3ROI  z -2.63
    spread    all    FWD  with  37.9% n= 29 ROI  -25.7   without  52.6% n= 38 ROI   +0.7   lift  -14.7pt /  -26.3ROI  z -1.20
    spread    3k+         with  29.3% n= 41 ROI  -42.9   without  55.6% n= 63 ROI   +6.5   lift  -26.3pt /  -49.3ROI  z -2.63
    spread    3k+    FWD  with  37.9% n= 29 ROI  -25.7   without  52.6% n= 38 ROI   +0.7   lift  -14.7pt /  -26.3ROI  z -1.20
    total     all         with  61.9% n= 42 ROI  +17.5   without  63.4% n= 41 ROI  +21.5   lift   -1.5pt /   -4.0ROI  z -0.14
    total     all    FWD  with  66.7% n= 33 ROI  +26.7   without  64.5% n= 31 ROI  +23.3   lift   +2.2pt /   +3.4ROI  z +0.18
    total     3k+         with  61.9% n= 42 ROI  +17.5   without  63.4% n= 41 ROI  +21.5   lift   -1.5pt /   -4.0ROI  z -0.14
    total     3k+    FWD  with  66.7% n= 33 ROI  +26.7   without  64.5% n= 31 ROI  +23.3   lift   +2.2pt /   +3.4ROI  z +0.18
    moneyline all         with  27.3% n= 55 ROI  -26.2   without  71.9% n= 64 ROI   +0.7   lift  -44.6pt /  -26.9ROI  z -4.85   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  31.4% n= 35 ROI  -12.0   without  67.3% n= 49 ROI   -5.4   lift  -35.9pt /   -6.6ROI  z -3.25   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  27.3% n= 55 ROI  -26.2   without  71.9% n= 64 ROI   +0.7   lift  -44.6pt /  -26.9ROI  z -4.85   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  31.4% n= 35 ROI  -12.0   without  67.3% n= 49 ROI   -5.4   lift  -35.9pt /   -6.6ROI  z -3.25   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    moneyline all         with  24.1% n= 29 ROI  -46.8   without  60.6% n= 66 ROI   +1.6   lift  -36.5pt /  -48.3ROI  z -3.27   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  24.1% n= 29 ROI  -46.8   without  60.6% n= 66 ROI   +1.6   lift  -36.5pt /  -48.3ROI  z -3.27   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NCAAF

  does rlm_quiet improve on its parent follow_move?
    total     all         with  48.1% n= 27 ROI   -7.4   without  41.5% n= 65 ROI  -20.6   lift   +6.6pt /  +13.2ROI  z +0.58
    total     all    FWD  with  48.1% n= 27 ROI   -7.4   without  41.5% n= 65 ROI  -20.6   lift   +6.6pt /  +13.2ROI  z +0.58
    total     3k+         with  46.2% n= 26 ROI  -11.3   without  41.3% n= 63 ROI  -21.2   lift   +4.9pt /   +9.8ROI  z +0.42
    total     3k+    FWD  with  46.2% n= 26 ROI  -11.3   without  41.3% n= 63 ROI  -21.2   lift   +4.9pt /   +9.8ROI  z +0.42

  does rlm_ratio improve on its parent follow_move?
    moneyline all         with  35.7% n= 28 ROI   -4.1   without  73.0% n= 74 ROI   -2.3   lift  -37.3pt /   -1.8ROI  z -3.47   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  35.7% n= 28 ROI   -4.1   without  73.0% n= 74 ROI   -2.3   lift  -37.3pt /   -1.8ROI  z -3.47   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  33.3% n= 27 ROI   -9.3   without  72.2% n= 72 ROI   -3.4   lift  -38.9pt /   -5.9ROI  z -3.54   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  33.3% n= 27 ROI   -9.3   without  72.2% n= 72 ROI   -3.4   lift  -38.9pt /   -5.9ROI  z -3.54   [ML: read ROI only, hit lift is a dog/fav artifact]

## 6. RECORDED FEATURES, SCORED AS CONDITIONERS

  Splitting calls already made. No call changes, so the holdout does NOT move.
  This is what 'RECORDED and consumed by nothing' was costing.

  75 comparisons made. Chance alone gives ~3.8 at |z|>=2.0 and
  ~7.5 at |z|>=1.65. Read every row below against those two numbers.

  sport per  feature        mkt                         WITH                WITHOUT      z
  nfl   fit  deep_series    spread         36.9% n=179 -30.0       73.5% n=34 +36.8  -3.96
  nfl   fwd  deep_series    moneyline       47.0% n=549 +3.2       27.3% n=99 -53.3   3.64
  cbb   fit  line_reversed  total          57.9% n=409 +10.8      49.1% n=3162 -6.3   3.39
  cbb   fit  lim_slashed    spread          72.9% n=48 +41.5      49.3% n=3058 -6.5   3.25
  cbb   fwd  mny_gave_back  moneyline      42.4% n=2243 -7.6      46.9% n=2806 -0.8  -3.19
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  cbb   fwd  lim_slashed    moneyline      54.4% n=215 +71.5      44.5% n=4834 -7.1   2.87
  cbb   fit  line_ineff     moneyline      42.9% n=1063 -2.5      48.7% n=1198 +0.4  -2.79
  cbb   fwd  mny_crossed    total          52.4% n=5856 -0.0       47.2% n=792 -9.9   2.72
  ncaaf fwd  mny_gave_back  total          35.5% n=256 -32.7      46.6% n=283 -10.3  -2.61
  nfl   fwd  deep_series    total           57.6% n=481 +9.7       73.3% n=75 +38.7  -2.59
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.8% n=3504 -4.9   2.58
  cbb   fwd  line_reversed  moneyline      47.1% n=1950 -1.7      43.5% n=3099 -5.1   2.53
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  cbb   fit  mny_crossed    total          49.1% n=2881 -6.3       54.2% n=690 +3.6  -2.42
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  nfl   fwd  mny_crossed    total           79.3% n=29 +49.6      58.6% n=527 +11.6   2.21
  cbb   fwd  line_reversed  spread          47.2% n=703 -9.9      51.6% n=4853 -1.9  -2.15
  ncaaf fwd  mny_gave_back  moneyline       43.7% n=371 -8.1       53.5% n=172 -7.5  -2.13
  ncaaf fwd  deep_series    total          39.5% n=458 -24.4        51.9% n=81 -1.4  -2.08
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  ncaaf fwd  key_crossed    spread          48.6% n=177 -8.6       57.5% n=351 +9.4  -1.95
  ncaaf fwd  line_ineff     moneyline      45.2% n=465 -10.5        56.4% n=78 +7.2  -1.84
  cbb   fit  mny_gave_back  spread         51.6% n=1173 -1.8      48.5% n=1933 -8.1   1.68
  nfl   fwd  mny_crossed    moneyline      51.5% n=101 +16.0       42.6% n=547 -9.4   1.65
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fwd  mny_gave_back  total          63.5% n=241 +20.9       56.8% n=315 +8.0   1.59
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  cbb   fwd  mny_gave_back  total          52.8% n=3103 +0.9      50.9% n=3545 -3.0   1.52
  nfl   fwd  mny_crossed    spread          49.5% n=188 -5.2      42.7% n=363 -18.1   1.51
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  cbb   fit  line_reversed  moneyline       47.7% n=953 +8.6      44.7% n=1308 -7.9   1.42
  cbb   fwd  mny_crossed    moneyline      44.3% n=3615 -3.3      46.4% n=1434 -4.9  -1.39
  cbb   fwd  lim_slashed    total           55.8% n=265 +6.6      51.6% n=6383 -1.5   1.36
  cbb   fit  line_ineff     total           52.3% n=700 -0.0      49.5% n=2871 -5.4   1.31
  nfl   fwd  line_ineff     moneyline       44.7% n=602 -3.1       34.8% n=46 -36.6   1.30
  cbb   fit  mny_gave_back  moneyline       44.4% n=937 -3.7      47.1% n=1324 +1.0  -1.28
  nfl   fwd  line_reversed  moneyline       45.4% n=496 +0.5      39.5% n=152 -24.7   1.28
  ncaaf fwd  deep_series    spread          51.5% n=231 -2.8       56.9% n=297 +8.2  -1.23
  cbb   fwd  mny_crossed    spread         51.6% n=3737 -2.1      49.9% n=1819 -4.7   1.19
  nfl   fwd  deep_series    spread         46.1% n=469 -11.8       39.0% n=82 -24.7   1.18
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  nfl   fwd  mny_gave_back  spread          47.3% n=262 -9.2      42.9% n=289 -17.9   1.04
  cbb   fit  mny_gave_back  total          49.3% n=2012 -5.7      51.1% n=1559 -2.6  -1.04
  ncaaf fwd  line_reversed  total          45.5% n=112 -12.7      40.3% n=427 -23.1   1.01
  ncaaf fwd  mny_crossed    moneyline      45.7% n=416 -20.3      50.4% n=127 +32.8  -0.93
  cbb   fwd  line_ineff     moneyline      45.6% n=2476 -3.7      44.3% n=2573 -3.9   0.92
  ncaaf fwd  mny_crossed    total          40.6% n=456 -22.4       45.8% n=83 -12.8  -0.89
  ncaaf fwd  mny_gave_back  spread          53.1% n=311 +0.3       56.7% n=217 +7.8  -0.82
  cbb   fit  mny_crossed    spread         49.2% n=2146 -6.9       50.7% n=960 -3.2  -0.81
  cbb   fit  line_ineff     spread          48.4% n=739 -8.2      50.0% n=2367 -5.0  -0.75
  ncaaf fwd  deep_series    moneyline       46.0% n=437 -8.9       50.0% n=106 -4.0  -0.74
  ncaaf fwd  line_reversed  spread           50.7% n=75 -3.7       55.2% n=453 +4.6  -0.73
  cbb   fwd  line_reversed  total           50.7% n=836 -3.3      51.9% n=5812 -0.9  -0.64
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  nfl   fwd  line_ineff     total           57.6% n=139 +9.6      60.4% n=417 +14.9  -0.60
  ncaaf fwd  line_ineff     total          40.0% n=245 -23.1      42.5% n=294 -19.1  -0.59
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2220 -0.8  -0.59
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  cbb   fwd  line_ineff     spread         50.5% n=1880 -3.9      51.3% n=3676 -2.5  -0.51
  nfl   fwd  mny_gave_back  moneyline      45.4% n=196 +14.1      43.4% n=452 -13.9   0.48
  cbb   fit  line_reversed  spread          51.0% n=241 -4.0      49.5% n=2865 -5.9   0.45
  ncaaf fwd  line_ineff     spread          55.7% n=230 +5.2       53.7% n=298 +2.0   0.45
  nfl   fwd  line_ineff     tt_home         46.6% n=58 -12.1        50.0% n=66 -6.8  -0.38
  ncaaf fwd  mny_crossed    spread          55.0% n=400 +4.6       53.1% n=128 -0.2   0.37
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  ncaaf fwd  line_reversed  moneyline      46.5% n=456 -10.1        48.3% n=87 +3.7  -0.31
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  nfl   fwd  key_crossed    spread         44.2% n=163 -15.5      45.4% n=388 -13.0  -0.26
  nfl   fwd  line_ineff     spread         45.9% n=135 -11.6      44.7% n=416 -14.4   0.25
  nfl   fwd  line_ineff     tt_away          53.4% n=58 +0.4        55.4% n=56 +4.0  -0.20
  cbb   fit  mny_crossed    moneyline      46.1% n=1493 -1.3       45.7% n=768 -0.4   0.20
  cbb   fwd  mny_gave_back  spread         51.1% n=1744 -2.8      50.9% n=3812 -3.0   0.14
  cbb   fwd  line_ineff     total          51.8% n=2159 -1.0      51.7% n=4489 -1.3   0.08
  cbb   fwd  lim_slashed    spread          50.8% n=240 -3.1      51.0% n=5316 -2.9  -0.06

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  21 at |z|>=2.0 against ~3.8 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (38d ago)
         699 fit games, 1326 forward games

  nfl: holdout from 2026-11-21 (38d ago)
         43 fit games, 89 forward games

  ncaaf: holdout from 2026-11-21 (38d ago)
         0 fit games, 106 forward games

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
