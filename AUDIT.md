# Propwatch audit

Generated 2026-12-31 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-31
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    last    0.0h ago  (2026-12-31T20:28:24Z)
  CBB collector    not in the last 1 commits (shallow clone — not a failure)
  NCAAF collector  not in the last 1 commits (shallow clone — not a failure)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             all sources OK as of 2026-12-31T20:28:07Z
  cbb              all sources OK as of 2026-12-31T20:17:41Z
  ncaaf            all sources OK as of 2026-12-31T20:12:54Z

  all feeds current.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 8 OPEN (not built)

  [RECORDED]      39d  signals that are strict SUBSETS of other signals are graded against the wrong thing  <-- STALE
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      39d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling  <-- STALE
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      38d  the NFL collector dies silently and nothing notices  <-- STALE
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      39d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals  <-- stale
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      39d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports  <-- stale
             raw limits still compared

  [OPEN    ]      39d  steam = many books moving at once  <-- stale
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      39d  our own closing-line model, to price independently of the books  <-- stale
             needs hoopR

  [OPEN    ]      39d  Circa as a second sharp reference alongside Pinnacle  <-- stale
             raw/vsin_circa collected, never parsed

  [OPEN    ]      39d  record each book's OWN observed change time, not our snapshot time  <-- stale
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      39d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.  <-- stale
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      39d  'the public' is one book's clientele, not a fact about the world  <-- stale
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits. || 2026-12-18, THE PREMISE OF THIS ITEM IS WRONG IN A WAY THAT MATTERS, and the correction is bigger than the item. The splits in this archive are NOT FanDuel's. Action Network attaches ONE bet_info block to EVERY book row in a cell: over 3,240 snapshots the tickets/money percentages are identical to book 69's in 97.2-98.0% of cells for ids 15, 49, 68, 71 AND 75 alike, and bk30 carries none. Verified on individual cells too -- 23/36 on all six ids of the same game. An outside source reading this feed says the splits live on the consensus row (15). So every fade/RLM signal reads an ACTION NETWORK AGGREGATE of undisclosed composition, not one book's clientele. NOTHING NEEDS REGRADING -- the numbers are the same numbers and no record changes -- but the framing changes: the Everson/Prime disagreement is no longer 'two books' clienteles differ', it is 'we do not know what our splits aggregate'. Also closes the cheap hope that bk15's bet_info was a second source of splits: there is exactly one source, and there never was a per-book one.

  3 recorded item(s) past 14 days. Each is a feature being
  computed on every run and read by no grading code. Either grade it (which moves
  the holdout -- that cost is deliberate) or move it to TESTED with a result.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      2645  period=all (fit+fwd re-counted)
      1535  signal pair (derived from singles)
      1431  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 683
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 83    expected-by-chance   67.6   marginally above chance
    |z| >= 2.0   observed 46    expected-by-chance   31.1   marginally above chance
    |z| >= 2.5   observed 15    expected-by-chance    8.5   marginally above chance
    |z| >= 3.0   observed 3     expected-by-chance    1.8   marginally above chance

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   429 cells   260 positive / 169 negative   mean z +0.25   sign test p=0.000
         money_moving       n= 40  mean z -0.23
         pre_move           n=  2  mean z -0.07
         sharp_gap          n= 49  mean z +0.07
         rlm_ratio          n= 19  mean z +0.49
         rlm                n=  5  mean z +0.60
         pin_rlm            n= 15  mean z +0.71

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

  ### FORWARD (out of sample -- evidence)  (429 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  cbb   pin_value              close  spread    1-3k bets     224-164   57.7   50.0    7.7     7.8   3.05
  nfl   pin_move               close  total     all             48-23   67.6   50.0   17.6    28.6   2.97
  nfl   pin_move               close  total     40k+ bets       48-23   67.6   50.0   17.6    28.6   2.97
  cbb   follow_move            early  moneyline all           415-349   54.3   49.1    5.2    -2.0   2.89
  cbb   follow_move            close  total     <1k bets       103-67   60.6   49.9   10.7    15.8   2.79
  cbb   rlm_quiet              close  moneyline pin $2k+       84-153   35.4   27.9    7.5     1.0   2.59
  cbb   consensus_gap          early  moneyline all           250-244   50.6   56.3   -5.7   -13.5  -2.55
  nfl   follow_move            close  total     all             42-22   65.6   49.9   15.7    25.0   2.52
  nfl   follow_move            close  total     40k+ bets       42-22   65.6   49.9   15.7    25.0   2.52
  ncaaf sharp_gap              close  total     pin $2k+        35-53   39.8   52.9  -13.1   -24.1  -2.47
  ncaaf money_moving           close  total     pin $2k+        35-53   39.8   52.9  -13.1   -24.0  -2.47
  cbb   consensus_gap          close  total     3k+ bets        55-32   63.2   50.1   13.1    19.8   2.45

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

  [   39d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?  <-- UNTOUCHED
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it OUTSIDE RESEARCH 2026-11-27 (claude/propwatch-microstructure.md): the only peer-reviewed mechanism found (Krieger & Fodor 2013, CBB) points at game PROMINENCE, not the limit, and predicts the effect on SPREADS where we read nothing -- and the Pinnacle limit is substantially a clock. Pre-declared test there is a per-game power-conference prominence field, not another limit slice.  (owner: unassigned)

  [   39d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?  <-- UNTOUCHED
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   39d] Does the volume/attention thesis hold in NFL, where public bias is stronger?  <-- UNTOUCHED
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   39d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?  <-- UNTOUCHED
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   39d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?  <-- UNTOUCHED
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: OUTSIDE RESEARCH 2026-12-25 (claude/propwatch-microstructure.md): two documented mechanisms for a retail number that moves with little money behind it -- (1) COPYING: retail books source and move lines off market makers (Pinnacle/Circa), so the move was caused by money elsewhere, already priced when we see it; (2) HEAD FAKES: a small bet on the side a bettor does NOT want, placed at a book others copy, to drag the market before the real bet goes the other way (ESPN Chalk; WNBA All-Star total 248->252 at Circa, copied to ~250 elsewhere, closed 197). rlm_ratio requires money on the moved-to side and so screens out both. Pre-declared test frozen 2026-12-25 in hypotheses.py: rlmq_pin / rlmq_nopin / rlmr_pin / rlmr_nopin. Prediction: nopin < pin, gap LARGER for rlm_quiet than rlm_ratio. DISCOVERY (in-sample, CBB close) does NOT support the second half: Pinnacle agreement helps both filters in all 3 markets, but the gap is no larger for rlm_quiet (totals ROI -4.9 vs -6.7, against rlm_ratio +6.0 vs -3.1), and rlm_quiet stays below rlm_ratio even where Pinnacle agrees. Mechanism exists; it does not yet explain the split. FORWARD decides; NFL n is too small to read.  (owner: unassigned)

  [   39d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?  <-- UNTOUCHED
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   39d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?  <-- UNTOUCHED
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   39d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?  <-- UNTOUCHED
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   38d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?  <-- UNTOUCHED
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   37d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.  <-- UNTOUCHED
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

  [   20d] What is Action Network book 49, and is it a derived row like book 15 rather than a sportsbook?
           why: Outside research named 15/30/68/69/71/75 and no catalogue names 49.
           next: NAME ANSWERED 2026-12-22: Action Network's own book directory (https://api.actionnetwork.com/web/v1/books, HTTP 200, archived in data/_an_books.json by probe_an.yml since 2026-12-20) names 49 = 'Caesars NV', and agrees with the four outside catalogues on every other id (15 Consensus, 30 Open, 68 DK NJ, 69 FanDuel NJ, 71 BetRivers NJ, 75 BetMGM NJ, 123 Caesars NJ). 49 is a Nevada instance, so its prices are not available to Justin in Florida either. Closed. Earlier text: SUBSTANCE ANSWERED 2026-12-18. bookaudit.py: 49 sits strictly outside the field in 2.44% of cells against consensus(15) at 0.03%. 49 is a TRADED book with narrow coverage (69.4% of cells); it stays in xbook.py. Lead effect decayed to +1.3/z=+0.98. Do not spend another session on the name; if AN's directory ever becomes reachable (probe_an.yml writes data/_an_books.json daily), read it for free.  (owner: unassigned)

  [   20d] Does BetMGM moving first predict the CLOSE, or is leading only a property of how its prices are produced?
           why: xbook.py reads BetMGM(75) +8.2pp over null, z=+6.87, and FanDuel(69) -10.1pp, z=-5.05, on 3,240 snapshots with the derived rows removed. The measurement is WHO MOVES FIRST and there is no ROI figure attached. The documented mechanism is model pricing (Entain/Angstrom), not sharp money.
           next: score each lead event by whether the leader's direction matched the eventual CLOSE, split by market -- NEVER pooled. Secondary: split lead events into NEWS-driven and FLOW-driven.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  50.0% n=350 ROI   -3.5   without  50.1% n=1157 ROI   -4.2   lift   -0.1pt /   +0.6ROI  z -0.04
    spread    all    FWD  with  50.0% n=256 ROI   -3.5   without  51.3% n=735 ROI   -1.8   lift   -1.3pt /   -1.7ROI  z -0.36
    spread    <1k         with  39.5% n= 38 ROI  -23.2   without  52.1% n=163 ROI   -0.3   lift  -12.7pt /  -22.9ROI  z -1.41
    spread    <1k    FWD  with  44.8% n= 29 ROI  -12.4   without  54.3% n=105 ROI   +4.0   lift   -9.5pt /  -16.4ROI  z -0.90
    spread    1-3k        with  53.4% n=206 ROI   +3.1   without  50.9% n=750 ROI   -2.6   lift   +2.5pt /   +5.8ROI  z +0.63
    spread    1-3k   FWD  with  54.1% n=146 ROI   +4.7   without  51.9% n=472 ROI   -0.6   lift   +2.2pt /   +5.3ROI  z +0.47
    spread    3k+         with  47.2% n=106 ROI   -9.5   without  46.3% n=244 ROI  -11.6   lift   +0.9pt /   +2.1ROI  z +0.15
    spread    3k+    FWD  with  44.4% n= 81 ROI  -15.0   without  47.5% n=158 ROI   -9.1   lift   -3.0pt /   -5.9ROI  z -0.44
    total     all         with  49.1% n=702 ROI   -5.5   without  52.2% n=1113 ROI   -0.5   lift   -3.1pt /   -5.0ROI  z -1.27
    total     all    FWD  with  50.8% n=506 ROI   -2.3   without  52.3% n=703 ROI   -0.4   lift   -1.6pt /   -1.9ROI  z -0.53
    total     <1k         with  61.9% n=113 ROI  +19.1   without  51.1% n=139 ROI   -2.8   lift  +10.9pt /  +21.9ROI  z +1.73
    total     <1k    FWD  with  62.8% n= 86 ROI  +20.8   without  57.6% n= 85 ROI   +9.4   lift   +5.1pt /  +11.4ROI  z +0.69
    total     1-3k        with  47.3% n=431 ROI   -9.0   without  53.2% n=712 ROI   +1.4   lift   -5.9pt /  -10.5ROI  z -1.93
    total     1-3k   FWD  with  48.4% n=306 ROI   -6.9   without  53.8% n=450 ROI   +2.3   lift   -5.4pt /   -9.2ROI  z -1.46
    total     3k+         with  44.9% n=158 ROI  -13.7   without  50.0% n=262 ROI   -4.7   lift   -5.1pt /   -9.0ROI  z -1.01
    total     3k+    FWD  with  48.2% n=114 ROI   -7.3   without  45.8% n=168 ROI  -12.6   lift   +2.4pt /   +5.3ROI  z +0.40
    moneyline all         with  29.5% n=723 ROI   -9.5   without  70.7% n=990 ROI   -5.1   lift  -41.2pt /   -4.4ROI  z -16.90   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  28.4% n=559 ROI  -11.9   without  68.9% n=628 ROI   -5.2   lift  -40.5pt /   -6.7ROI  z -13.93   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  28.1% n= 89 ROI   +0.6   without  73.8% n=160 ROI   -6.9   lift  -45.7pt /   +7.5ROI  z -6.98   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  26.8% n= 71 ROI   +3.1   without  74.7% n= 91 ROI   -4.6   lift  -48.0pt /   +7.7ROI  z -6.07   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  28.0% n=454 ROI  -12.2   without  73.0% n=570 ROI   -3.8   lift  -45.0pt /   -8.5ROI  z -14.34   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  27.4% n=347 ROI  -14.4   without  70.2% n=362 ROI   -4.5   lift  -42.8pt /   -9.9ROI  z -11.39   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  33.9% n=180 ROI   -7.7   without  63.8% n=260 ROI   -6.8   lift  -30.0pt /   -0.8ROI  z -6.18   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  31.9% n=141 ROI  -13.2   without  63.4% n=175 ROI   -6.8   lift  -31.5pt /   -6.3ROI  z -5.57   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  50.2% n=227 ROI   -4.1   without  50.1% n=1280 ROI   -4.0   lift   +0.1pt /   -0.1ROI  z +0.04
    spread    all    FWD  with  51.1% n=141 ROI   -2.5   without  50.9% n=850 ROI   -2.2   lift   +0.1pt /   -0.4ROI  z +0.03
    spread    1-3k        with  50.7% n=144 ROI   -3.3   without  51.6% n=812 ROI   -1.1   lift   -0.9pt /   -2.2ROI  z -0.20
    spread    1-3k   FWD  with  51.6% n= 91 ROI   -1.4   without  52.6% n=527 ROI   +1.0   lift   -0.9pt /   -2.4ROI  z -0.16
    spread    3k+         with  45.9% n= 61 ROI  -12.3   without  46.7% n=289 ROI  -10.7   lift   -0.8pt /   -1.6ROI  z -0.12
    spread    3k+    FWD  with  43.2% n= 37 ROI  -17.5   without  47.0% n=202 ROI   -9.9   lift   -3.8pt /   -7.6ROI  z -0.42
    total     all         with  53.5% n=622 ROI   +2.6   without  49.7% n=1193 ROI   -5.1   lift   +3.8pt /   +7.8ROI  z +1.55
    total     all    FWD  with  53.3% n=396 ROI   +2.2   without  50.9% n=813 ROI   -2.9   lift   +2.4pt /   +5.1ROI  z +0.77
    total     <1k         with  62.4% n= 85 ROI  +20.0   without  52.7% n=167 ROI   +0.5   lift   +9.7pt /  +19.5ROI  z +1.46
    total     <1k    FWD  with  63.2% n= 57 ROI  +21.4   without  58.8% n=114 ROI  +12.0   lift   +4.4pt /   +9.4ROI  z +0.55
    total     1-3k        with  53.1% n=392 ROI   +1.7   without  49.9% n=751 ROI   -4.7   lift   +3.1pt /   +6.4ROI  z +1.00
    total     1-3k   FWD  with  53.3% n=240 ROI   +2.3   without  50.8% n=516 ROI   -3.2   lift   +2.6pt /   +5.5ROI  z +0.66
    total     3k+         with  49.7% n=145 ROI   -4.9   without  47.3% n=275 ROI   -9.7   lift   +2.4pt /   +4.8ROI  z +0.46
    total     3k+    FWD  with  47.5% n= 99 ROI   -9.0   without  46.4% n=183 ROI  -11.2   lift   +1.0pt /   +2.2ROI  z +0.16
    moneyline all         with  29.1% n=481 ROI   -9.4   without  62.7% n=1232 ROI   -6.0   lift  -33.6pt /   -3.4ROI  z -12.54   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  27.9% n=362 ROI  -13.1   without  59.5% n=825 ROI   -6.2   lift  -31.6pt /   -6.9ROI  z -10.03   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  31.0% n= 58 ROI   +7.1   without  65.4% n=191 ROI   -7.7   lift  -34.4pt /  +14.8ROI  z -4.64   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  30.2% n= 43 ROI  +16.5   without  62.2% n=119 ROI   -7.6   lift  -32.0pt /  +24.1ROI  z -3.60   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  28.4% n=310 ROI  -11.1   without  63.7% n=714 ROI   -6.0   lift  -35.3pt /   -5.1ROI  z -10.41   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  28.6% n=231 ROI  -12.3   without  59.2% n=478 ROI   -8.0   lift  -30.6pt /   -4.3ROI  z -7.65   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  30.1% n=113 ROI  -13.3   without  59.0% n=327 ROI   -5.0   lift  -28.9pt /   -8.3ROI  z -5.31   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  25.0% n= 88 ROI  -29.9   without  58.8% n=228 ROI   -1.9   lift  -33.8pt /  -28.0ROI  z -5.38   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  56.4% n=149 ROI   +7.5   without  49.0% n=1061 ROI   -6.3   lift   +7.4pt /  +13.8ROI  z +1.68
    spread    all    FWD  with  59.0% n=100 ROI  +12.4   without  50.1% n=699 ROI   -4.2   lift   +8.9pt /  +16.6ROI  z +1.67
    spread    1-3k        with  57.4% n= 94 ROI   +9.4   without  52.1% n=670 ROI   -0.4   lift   +5.4pt /   +9.8ROI  z +0.97
    spread    1-3k   FWD  with  60.3% n= 63 ROI  +14.8   without  54.2% n=439 ROI   +3.7   lift   +6.1pt /  +11.1ROI  z +0.91
    spread    3k+         with  50.0% n= 44 ROI   -4.1   without  42.2% n=251 ROI  -19.4   lift   +7.8pt /  +15.3ROI  z +0.96
    spread    3k+    FWD  with  50.0% n= 28 ROI   -4.4   without  40.4% n=171 ROI  -23.2   lift   +9.6pt /  +18.8ROI  z +0.96
    total     all         with  55.3% n=389 ROI   +6.0   without  49.9% n=841 ROI   -4.8   lift   +5.3pt /  +10.8ROI  z +1.74
    total     all    FWD  with  56.1% n=246 ROI   +7.7   without  50.3% n=587 ROI   -4.3   lift   +5.8pt /  +12.0ROI  z +1.54
    total     <1k         with  61.8% n= 55 ROI  +18.9   without  56.4% n=101 ROI   +7.5   lift   +5.4pt /  +11.4ROI  z +0.65
    total     <1k    FWD  with  61.3% n= 31 ROI  +18.0   without  61.4% n= 70 ROI  +16.7   lift   -0.1pt /   +1.3ROI  z -0.01
    total     1-3k        with  55.6% n=234 ROI   +6.6   without  48.6% n=529 ROI   -7.4   lift   +7.0pt /  +14.0ROI  z +1.78
    total     1-3k   FWD  with  55.7% n=149 ROI   +7.0   without  48.5% n=361 ROI   -7.7   lift   +7.2pt /  +14.7ROI  z +1.48
    total     3k+         with  51.0% n=100 ROI   -2.3   without  50.2% n=211 ROI   -4.1   lift   +0.8pt /   +1.8ROI  z +0.13
    total     3k+    FWD  with  54.5% n= 66 ROI   +4.4   without  49.4% n=156 ROI   -5.9   lift   +5.2pt /  +10.2ROI  z +0.71
    moneyline all         with  34.1% n=276 ROI  +14.7   without  57.4% n=467 ROI   -1.6   lift  -23.3pt /  +16.3ROI  z -6.15   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  33.2% n=199 ROI  +12.8   without  57.5% n=334 ROI   +1.1   lift  -24.3pt /  +11.7ROI  z -5.43   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  35.7% n= 28 ROI  +56.5   without  55.1% n= 49 ROI   -9.7   lift  -19.4pt /  +66.2ROI  z -1.64   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  35.6% n=174 ROI  +16.9   without  59.8% n=249 ROI   +2.9   lift  -24.2pt /  +14.0ROI  z -4.90   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  34.6% n=130 ROI  +11.3   without  61.1% n=180 ROI   +8.5   lift  -26.5pt /   +2.8ROI  z -4.60   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  29.7% n= 74 ROI   -6.3   without  54.4% n=169 ROI   -5.9   lift  -24.7pt /   -0.4ROI  z -3.55   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  27.5% n= 51 ROI  -10.7   without  53.2% n=126 ROI   -6.6   lift  -25.7pt /   -4.1ROI  z -3.11   [ML: read ROI only, hit lift is a dog/fav artifact]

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
    total     all         with  44.8% n= 29 ROI  -13.8   without  40.6% n= 69 ROI  -22.4   lift   +4.2pt /   +8.6ROI  z +0.39
    total     all    FWD  with  44.8% n= 29 ROI  -13.8   without  40.6% n= 69 ROI  -22.4   lift   +4.2pt /   +8.6ROI  z +0.39
    total     3k+         with  42.9% n= 28 ROI  -17.7   without  40.3% n= 67 ROI  -23.0   lift   +2.6pt /   +5.3ROI  z +0.23
    total     3k+    FWD  with  42.9% n= 28 ROI  -17.7   without  40.3% n= 67 ROI  -23.0   lift   +2.6pt /   +5.3ROI  z +0.23
    moneyline all         with  36.0% n= 25 ROI   +1.0   without  72.3% n= 83 ROI   -1.5   lift  -36.3pt /   +2.5ROI  z -3.31   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  36.0% n= 25 ROI   +1.0   without  72.3% n= 83 ROI   -1.5   lift  -36.3pt /   +2.5ROI  z -3.31   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    moneyline all         with  37.9% n= 29 ROI   +0.1   without  73.4% n= 79 ROI   -1.3   lift  -35.5pt /   +1.4ROI  z -3.40   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  37.9% n= 29 ROI   +0.1   without  73.4% n= 79 ROI   -1.3   lift  -35.5pt /   +1.4ROI  z -3.40   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  35.7% n= 28 ROI   -4.8   without  72.7% n= 77 ROI   -2.3   lift  -37.0pt /   -2.4ROI  z -3.47   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  35.7% n= 28 ROI   -4.8   without  72.7% n= 77 ROI   -2.3   lift  -37.0pt /   -2.4ROI  z -3.47   [ML: read ROI only, hit lift is a dog/fav artifact]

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
  cbb   fwd  mny_gave_back  moneyline      42.2% n=2358 -7.5      46.6% n=3010 -2.7  -3.24
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  cbb   fwd  lim_slashed    moneyline      54.4% n=215 +71.5      44.2% n=5153 -8.0   2.95
  cbb   fit  line_ineff     moneyline      42.9% n=1063 -2.5      48.7% n=1198 +0.4  -2.79
  cbb   fwd  mny_crossed    total          52.4% n=6296 +0.1       47.4% n=840 -9.5   2.75
  ncaaf fwd  mny_gave_back  total          34.9% n=278 -33.9      46.1% n=297 -11.3  -2.74
  nfl   fwd  deep_series    total           57.6% n=481 +9.7       73.3% n=75 +38.7  -2.59
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.8% n=3504 -4.9   2.58
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  cbb   fit  mny_crossed    total          49.1% n=2881 -6.3       54.2% n=690 +3.6  -2.42
  ncaaf fwd  key_crossed    spread          48.5% n=196 -8.7      58.8% n=364 +11.7  -2.34
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  nfl   fwd  mny_crossed    total           79.3% n=29 +49.6      58.6% n=527 +11.6   2.21
  ncaaf fwd  deep_series    total          38.9% n=494 -25.6        51.9% n=81 -1.4  -2.21
  cbb   fwd  mny_crossed    moneyline      43.7% n=3813 -4.7      46.9% n=1555 -5.0  -2.11
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  cbb   fwd  mny_gave_back  total          53.1% n=3404 +1.4      50.7% n=3732 -3.3   1.97
  cbb   fwd  line_reversed  spread          48.1% n=772 -8.4      51.7% n=5210 -1.6  -1.90
  ncaaf fwd  line_ineff     moneyline      45.7% n=497 -10.5        56.4% n=78 +7.2  -1.77
  cbb   fwd  line_reversed  moneyline      46.1% n=2107 -3.9      43.7% n=3261 -5.4   1.72
  cbb   fit  mny_gave_back  spread         51.6% n=1173 -1.8      48.5% n=1933 -8.1   1.68
  ncaaf fwd  mny_gave_back  moneyline       44.8% n=393 -7.1      52.2% n=182 -10.2  -1.66
  nfl   fwd  mny_crossed    moneyline      51.5% n=101 +16.0       42.6% n=547 -9.4   1.65
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fwd  mny_gave_back  total          63.5% n=241 +20.9       56.8% n=315 +8.0   1.59
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  ncaaf fwd  mny_crossed    moneyline      45.3% n=439 -22.0      52.9% n=136 +36.8  -1.55
  nfl   fwd  mny_crossed    spread          49.5% n=188 -5.2      42.7% n=363 -18.1   1.51
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  cbb   fit  line_reversed  moneyline       47.7% n=953 +8.6      44.7% n=1308 -7.9   1.42
  cbb   fwd  lim_slashed    total           55.8% n=265 +6.6      51.7% n=6871 -1.4   1.33
  cbb   fit  line_ineff     total           52.3% n=700 -0.0      49.5% n=2871 -5.4   1.31
  nfl   fwd  line_ineff     moneyline       44.7% n=602 -3.1       34.8% n=46 -36.6   1.30
  cbb   fit  mny_gave_back  moneyline       44.4% n=937 -3.7      47.1% n=1324 +1.0  -1.28
  nfl   fwd  line_reversed  moneyline       45.4% n=496 +0.5      39.5% n=152 -24.7   1.28
  ncaaf fwd  line_ineff     total          38.0% n=274 -27.1      43.2% n=301 -17.8  -1.28
  nfl   fwd  deep_series    spread         46.1% n=469 -11.8       39.0% n=82 -24.7   1.18
  ncaaf fwd  mny_crossed    spread          56.4% n=427 +7.3       51.1% n=133 -4.0   1.08
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  nfl   fwd  mny_gave_back  spread          47.3% n=262 -9.2      42.9% n=289 -17.9   1.04
  cbb   fit  mny_gave_back  total          49.3% n=2012 -5.7      51.1% n=1559 -2.6  -1.04
  ncaaf fwd  mny_crossed    total          39.8% n=492 -23.8       45.8% n=83 -12.8  -1.02
  cbb   fwd  line_reversed  total           50.4% n=893 -3.9      52.0% n=6243 -0.7  -0.92
  ncaaf fwd  deep_series    spread          53.2% n=263 +0.5       56.9% n=297 +8.2  -0.87
  cbb   fit  mny_crossed    spread         49.2% n=2146 -6.9       50.7% n=960 -3.2  -0.81
  cbb   fwd  mny_crossed    spread         51.6% n=4030 -2.0      50.5% n=1952 -3.5   0.80
  cbb   fit  line_ineff     spread          48.4% n=739 -8.2      50.0% n=2367 -5.0  -0.75
  ncaaf fwd  line_ineff     spread          56.7% n=254 +7.2       53.9% n=306 +2.4   0.66
  ncaaf fwd  deep_series    moneyline       46.5% n=469 -9.0       50.0% n=106 -4.0  -0.66
  cbb   fwd  line_ineff     spread         50.7% n=2050 -3.6      51.6% n=3932 -2.0  -0.64
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  ncaaf fwd  mny_gave_back  spread          54.1% n=331 +2.5       56.8% n=229 +7.6  -0.63
  nfl   fwd  line_ineff     total           57.6% n=139 +9.6      60.4% n=417 +14.9  -0.60
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2220 -0.8  -0.59
  ncaaf fwd  line_reversed  total          43.0% n=121 -17.7      40.1% n=454 -23.4   0.57
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  nfl   fwd  mny_gave_back  moneyline      45.4% n=196 +14.1      43.4% n=452 -13.9   0.48
  cbb   fwd  line_ineff     total          51.5% n=2371 -1.7      52.0% n=4765 -0.7  -0.45
  cbb   fit  line_reversed  spread          51.0% n=241 -4.0      49.5% n=2865 -5.9   0.45
  nfl   fwd  line_ineff     tt_home         46.6% n=58 -12.1        50.0% n=66 -6.8  -0.38
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  nfl   fwd  key_crossed    spread         44.2% n=163 -15.5      45.4% n=388 -13.0  -0.26
  nfl   fwd  line_ineff     spread         45.9% n=135 -11.6      44.7% n=416 -14.4   0.25
  ncaaf fwd  line_reversed  moneyline      46.9% n=488 -10.2        48.3% n=87 +3.7  -0.23
  nfl   fwd  line_ineff     tt_away          53.4% n=58 +0.4        55.4% n=56 +4.0  -0.20
  cbb   fit  mny_crossed    moneyline      46.1% n=1493 -1.3       45.7% n=768 -0.4   0.20
  cbb   fwd  lim_slashed    spread          50.8% n=240 -3.1      51.3% n=5742 -2.5  -0.13
  cbb   fwd  line_ineff     moneyline      44.7% n=2657 -5.8      44.6% n=2711 -3.8   0.11
  cbb   fwd  mny_gave_back  spread         51.2% n=1933 -2.8      51.3% n=4049 -2.4  -0.10
  ncaaf fwd  line_reversed  spread           54.9% n=82 +3.5       55.2% n=478 +4.8  -0.06

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  20 at |z|>=2.0 against ~3.8 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (40d ago)
         699 fit games, 1424 forward games

  nfl: holdout from 2026-11-21 (40d ago)
         43 fit games, 89 forward games

  ncaaf: holdout from 2026-11-21 (40d ago)
         0 fit games, 112 forward games

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
