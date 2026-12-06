# Propwatch audit

Generated 2026-12-06 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-06
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    last    0.0h ago  (2026-12-06T21:09:19Z)
  CBB collector    not in the last 1 commits (shallow clone — not a failure)
  NCAAF collector  not in the last 1 commits (shallow clone — not a failure)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             all sources OK as of 2026-12-06T21:09:15Z
  cbb              all sources OK as of 2026-12-06T20:55:36Z
  ncaaf            all sources OK as of 2026-12-06T20:45:42Z

  all feeds current.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 9 OPEN (not built)

  [RECORDED]      14d  signals that are strict SUBSETS of other signals are graded against the wrong thing  <-- STALE
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      14d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling  <-- STALE
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      13d  the NFL collector dies silently and nothing notices
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      14d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals  <-- stale
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      14d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports  <-- stale
             raw limits still compared

  [OPEN    ]      14d  steam = many books moving at once  <-- stale
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      14d  our own closing-line model, to price independently of the books  <-- stale
             needs hoopR

  [OPEN    ]      14d  Circa as a second sharp reference alongside Pinnacle  <-- stale
             raw/vsin_circa collected, never parsed

  [OPEN    ]      14d  record each book's OWN observed change time, not our snapshot time  <-- stale
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      14d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.  <-- stale
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      14d  'the public' is one book's clientele, not a fact about the world  <-- stale
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits.

  [OPEN    ]      12d  name Action Network books 15, 49, 68, 71, 75
             nowhere -- only 69 (FanDuel) and 30 (opener) are identified in the codebase
             note: BLOCKING. xbook.py found that book 75 leads the market at z=+3.67 and nobody knows what book 75 is. The AN payload carries no book metadata -- no names, no books array. Identify by cross-referencing a known line at a known time against a named sportsbook, or by finding AN's book-list endpoint. Until then the strongest cross-book result in the project points at an anonymous book.

  2 recorded item(s) past 14 days. Each is a feature being
  computed on every run and read by no grading code. Either grade it (which moves
  the holdout -- that cost is deliberate) or move it to TESTED with a result.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      1879  period=all (fit+fwd re-counted)
      1144  signal pair (derived from singles)
      1060  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 478
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 58    expected-by-chance   47.3   marginally above chance
    |z| >= 2.0   observed 24    expected-by-chance   21.7   nothing here
    |z| >= 2.5   observed 8     expected-by-chance    5.9   marginally above chance
    |z| >= 3.0   observed 3     expected-by-chance    1.3   ABOVE CHANCE -- worth a look

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   223 cells   123 positive / 100 negative   mean z +0.19   sign test p=0.141
         sharp_gap          n= 22  mean z -0.17
         money_moving       n= 22  mean z +0.07
         rlm_quiet          n= 18  mean z +0.10
         follow_move        n= 26  mean z +0.29
         money_delta        n= 17  mean z +0.45
         pin_value          n= 19  mean z +0.47

  FIT   255 cells   151 positive / 104 negative   mean z +0.07   sign test p=0.004
         consensus_gap      n= 27  mean z -0.43
         money_moving       n= 30  mean z -0.42
         money_delta        n= 17  mean z -0.12
         money_level        n= 38  mean z +0.45
         rlm_ratio          n= 12  mean z +0.48
         pin_rlm            n= 12  mean z +0.68

  Read the two mean-z lines together. Noise is 0 and 0. Overfit-then-failed is
  positive fit and 0 forward. Positive fit and NEGATIVE forward is a third thing,
  and the cells are not independent of each other (same games, nested slices), so
  the p-value above is optimistic. Treat it as a question, not a result.

  ### FORWARD (out of sample -- evidence)  (223 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  cbb   follow_move            early  moneyline all           254-211   54.6   48.2    6.4     3.8   2.77
  cbb   pin_value              close  spread    1-3k bets      117-81   59.1   50.0    9.0    10.4   2.56
  cbb   money_level            close  moneyline <1k bets        93-28   76.9   65.9   10.9     1.6   2.54
  cbb   consensus_gap          close  spread    1-3k bets       44-25   63.8   49.2   14.5    18.7   2.42
  cbb   money_level            close  total     pin $1-2k     144-185   43.8   50.3   -6.5   -16.9  -2.37
  cbb   follow_move            early  moneyline <1k bets      218-183   54.4   48.7    5.6     4.7   2.27
  cbb   consensus_gap          early  spread    all             79-57   58.1   48.7    9.4     8.1   2.19
  cbb   money_delta            close  total     pin $1-2k       77-54   58.8   49.7    9.1    13.0   2.08
  cbb   rlm_ratio              close  total     <1k bets        27-14   65.9   49.7   16.2    26.5   2.07
  cbb   money_moving           early  total     all             36-21   63.2   49.9   13.2    20.7   2.00
  cbb   consensus_gap          early  spread    <1k bets        67-49   57.8   48.7    9.0     7.5   1.95
  cbb   pin_move               close  moneyline 1-3k bets       89-83   51.7   44.5    7.3    11.7   1.91

  ### FIT (in sample -- hypotheses only)  (255 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  cbb   consensus_gap          close  moneyline all           140-272   34.0   44.9  -10.9   -18.8  -4.46
  cbb   consensus_gap          close  moneyline 1-3k bets      88-162   35.2   46.3  -11.1   -21.3  -3.52
  cbb   consensus_gap          early  moneyline all            89-164   35.2   44.7   -9.6   -20.0  -3.05
  cbb   consensus_gap          early  moneyline <1k bets       75-138   35.2   45.3  -10.1   -24.2  -2.96
  cbb   money_level            close  moneyline 1-3k bets      263-80   76.7   70.4    6.3     0.3   2.55
  cbb   rlm_quiet              close  total     pin $1-2k       24-44   35.3   50.1  -14.8   -32.4  -2.44
  cbb   pin_value              close  total     pin limit <$    85-58   59.4   49.9    9.5    12.9   2.28
  cbb   consensus_gap          close  moneyline pin $2k+        52-80   39.4   48.9   -9.5   -10.2  -2.18
  cbb   consensus_gap          close  moneyline <1k bets        21-54   28.0   40.3  -12.3   -38.4  -2.17
  cbb   money_level            close  moneyline pin $1-2k       80-52   60.6   69.1   -8.5   -14.4  -2.11
  cbb   pin_value              close  total     <1k bets        26-13   66.7   49.9   16.8    26.9   2.09
  cbb   sharp_gap              close  moneyline 1-3k bets     110-201   35.4   41.1   -5.7   -16.0  -2.05

## 3. OPEN QUESTIONS, AGED

  [   14d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it  (owner: unassigned)

  [   14d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   14d] Does the volume/attention thesis hold in NFL, where public bias is stronger?
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   14d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   14d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: this is a mechanism question, not a data-cut question. What kind of account moves a number while leaving a light money share behind?  (owner: unassigned)

  [   14d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   14d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   14d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   13d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   12d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  51.4% n=210 ROI   -0.8   without  49.0% n=811 ROI   -6.5   lift   +2.5pt /   +5.7ROI  z +0.64
    spread    all    FWD  with  52.1% n=121 ROI   +0.5   without  49.7% n=392 ROI   -4.7   lift   +2.3pt /   +5.2ROI  z +0.45
    spread    <1k         with  40.0% n= 25 ROI  -22.5   without  49.6% n=131 ROI   -5.0   lift   -9.6pt /  -17.5ROI  z -0.88
    spread    1-3k        with  56.0% n=116 ROI   +8.2   without  49.3% n=517 ROI   -5.8   lift   +6.7pt /  +14.0ROI  z +1.31
    spread    1-3k   FWD  with  59.3% n= 59 ROI  +14.8   without  49.6% n=240 ROI   -5.1   lift   +9.7pt /  +19.9ROI  z +1.34
    spread    3k+         with  47.8% n= 69 ROI   -8.1   without  47.2% n=163 ROI  -10.1   lift   +0.6pt /   +2.0ROI  z +0.08
    spread    3k+    FWD  with  43.5% n= 46 ROI  -16.9   without  50.0% n= 78 ROI   -4.5   lift   -6.5pt /  -12.4ROI  z -0.70
    total     all         with  47.3% n=490 ROI   -9.0   without  51.5% n=744 ROI   -1.8   lift   -4.1pt /   -7.3ROI  z -1.42
    total     all    FWD  with  48.5% n=303 ROI   -6.6   without  50.9% n=338 ROI   -3.1   lift   -2.4pt /   -3.6ROI  z -0.60
    total     <1k         with  61.7% n= 81 ROI  +18.7   without  47.2% n=108 ROI   -9.7   lift  +14.5pt /  +28.4ROI  z +1.98
    total     <1k    FWD  with  62.1% n= 58 ROI  +19.3   without  53.7% n= 54 ROI   +2.4   lift   +8.4pt /  +17.0ROI  z +0.90
    total     1-3k        with  44.4% n=297 ROI  -14.7   without  52.6% n=462 ROI   +0.3   lift   -8.2pt /  -15.0ROI  z -2.19
    total     1-3k   FWD  with  43.8% n=176 ROI  -15.8   without  52.7% n=203 ROI   +0.2   lift   -9.0pt /  -16.0ROI  z -1.74
    total     3k+         with  44.6% n=112 ROI  -14.1   without  51.1% n=174 ROI   -2.3   lift   -6.5pt /  -11.8ROI  z -1.07
    total     3k+    FWD  with  49.3% n= 69 ROI   -5.2   without  44.4% n= 81 ROI  -15.0   lift   +4.8pt /   +9.8ROI  z +0.59
    moneyline all         with  31.4% n=472 ROI   -6.8   without  68.9% n=685 ROI   -6.2   lift  -37.5pt /   -0.5ROI  z -12.59   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  31.0% n=310 ROI   -7.9   without  64.1% n=329 ROI   -7.4   lift  -33.2pt /   -0.5ROI  z -8.39   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  23.2% n= 69 ROI  -17.0   without  72.4% n=127 ROI   -5.7   lift  -49.3pt /  -11.3ROI  z -6.62   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  19.6% n= 51 ROI  -19.7   without  73.3% n= 60 ROI   -0.4   lift  -53.7pt /  -19.3ROI  z -5.64   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  30.4% n=286 ROI   -7.2   without  70.5% n=386 ROI   -5.4   lift  -40.0pt /   -1.8ROI  z -10.29   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  31.1% n=180 ROI   -7.4   without  62.6% n=182 ROI   -8.3   lift  -31.5pt /   +0.9ROI  z -6.01   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  38.5% n=117 ROI   +0.3   without  62.8% n=172 ROI   -8.6   lift  -24.3pt /   +9.0ROI  z -4.07   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  38.0% n= 79 ROI   -1.5   without  60.9% n= 87 ROI  -10.4   lift  -22.9pt /   +8.9ROI  z -2.95   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  49.7% n=143 ROI   -5.2   without  49.4% n=878 ROI   -5.4   lift   +0.2pt /   +0.2ROI  z +0.05
    spread    all    FWD  with  50.8% n= 59 ROI   -2.9   without  50.2% n=454 ROI   -3.6   lift   +0.6pt /   +0.7ROI  z +0.09
    spread    1-3k        with  52.4% n= 84 ROI   -0.1   without  50.3% n=549 ROI   -3.7   lift   +2.1pt /   +3.6ROI  z +0.36
    spread    1-3k   FWD  with  59.4% n= 32 ROI  +13.4   without  50.6% n=267 ROI   -2.9   lift   +8.8pt /  +16.2ROI  z +0.94
    spread    3k+         with  43.2% n= 44 ROI  -17.4   without  48.4% n=188 ROI   -7.7   lift   -5.2pt /   -9.7ROI  z -0.62
    total     all         with  54.0% n=452 ROI   +3.5   without  47.4% n=782 ROI   -9.4   lift   +6.5pt /  +12.8ROI  z +2.21
    total     all    FWD  with  53.5% n=228 ROI   +2.6   without  47.7% n=413 ROI   -8.8   lift   +5.8pt /  +11.5ROI  z +1.41
    total     <1k         with  63.8% n= 69 ROI  +22.7   without  47.5% n=120 ROI   -9.2   lift  +16.3pt /  +31.9ROI  z +2.16
    total     <1k    FWD  with  65.9% n= 41 ROI  +26.5   without  53.5% n= 71 ROI   +2.3   lift  +12.3pt /  +24.2ROI  z +1.27
    total     1-3k        with  51.8% n=282 ROI   -0.9   without  48.0% n=477 ROI   -8.3   lift   +3.8pt /   +7.5ROI  z +1.00
    total     1-3k   FWD  with  50.4% n=131 ROI   -3.4   without  47.6% n=248 ROI   -9.2   lift   +2.8pt /   +5.7ROI  z +0.52
    total     3k+         with  53.5% n=101 ROI   +2.5   without  45.9% n=185 ROI  -12.1   lift   +7.5pt /  +14.6ROI  z +1.22
    total     3k+    FWD  with  51.8% n= 56 ROI   -0.6   without  43.6% n= 94 ROI  -16.4   lift   +8.2pt /  +15.7ROI  z +0.97
    moneyline all         with  30.1% n=336 ROI   -8.1   without  63.2% n=821 ROI   -5.8   lift  -33.2pt /   -2.3ROI  z -10.27   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  29.2% n=219 ROI  -11.1   without  57.9% n=420 ROI   -5.8   lift  -28.6pt /   -5.3ROI  z -6.88   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  27.7% n= 47 ROI   +4.3   without  63.8% n=149 ROI  -14.1   lift  -36.1pt /  +18.3ROI  z -4.34   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  25.0% n= 32 ROI  +15.6   without  58.2% n= 79 ROI  -19.3   lift  -33.2pt /  +34.9ROI  z -3.17   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  29.3% n=215 ROI  -10.9   without  64.8% n=457 ROI   -3.9   lift  -35.5pt /   -6.9ROI  z -8.60   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  30.7% n=137 ROI  -11.3   without  56.9% n=225 ROI   -5.7   lift  -26.2pt /   -5.6ROI  z -4.85   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  33.8% n= 74 ROI   -7.8   without  59.5% n=215 ROI   -4.0   lift  -25.8pt /   -3.8ROI  z -3.83   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  28.0% n= 50 ROI  -27.6   without  59.5% n=116 ROI   +3.1   lift  -31.5pt /  -30.7ROI  z -3.72   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  55.7% n= 88 ROI   +6.3   without  49.2% n=724 ROI   -6.0   lift   +6.5pt /  +12.3ROI  z +1.15
    spread    all    FWD  with  60.0% n= 40 ROI  +14.4   without  50.5% n=370 ROI   -3.3   lift   +9.5pt /  +17.8ROI  z +1.14
    spread    1-3k        with  62.0% n= 50 ROI  +18.3   without  51.1% n=454 ROI   -2.3   lift  +10.9pt /  +20.6ROI  z +1.46
    spread    3k+         with  43.8% n= 32 ROI  -15.9   without  46.3% n=162 ROI  -11.6   lift   -2.5pt /   -4.3ROI  z -0.26
    total     all         with  54.4% n=281 ROI   +4.4   without  48.0% n=538 ROI   -8.4   lift   +6.5pt /  +12.8ROI  z +1.76
    total     all    FWD  with  54.3% n=140 ROI   +4.2   without  46.7% n=291 ROI  -10.8   lift   +7.6pt /  +15.0ROI  z +1.47
    total     <1k         with  60.9% n= 46 ROI  +17.2   without  52.6% n= 76 ROI   +0.6   lift   +8.2pt /  +16.6ROI  z +0.89
    total     1-3k        with  52.7% n=165 ROI   +1.0   without  47.2% n=337 ROI  -10.0   lift   +5.5pt /  +10.9ROI  z +1.17
    total     1-3k   FWD  with  50.0% n= 80 ROI   -4.1   without  45.4% n=174 ROI  -13.4   lift   +4.6pt /   +9.3ROI  z +0.68
    total     3k+         with  54.3% n= 70 ROI   +4.1   without  47.2% n=125 ROI   -9.8   lift   +7.1pt /  +13.9ROI  z +0.95
    total     3k+    FWD  with  62.2% n= 37 ROI  +19.2   without  43.7% n= 71 ROI  -16.6   lift  +18.5pt /  +35.8ROI  z +1.82
    moneyline all         with  36.6% n=191 ROI  +17.6   without  57.8% n=322 ROI   +0.7   lift  -21.1pt /  +16.8ROI  z -4.62   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  36.8% n=117 ROI  +15.7   without  57.9% n=190 ROI   +6.6   lift  -21.1pt /   +9.1ROI  z -3.60   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  39.1% n=115 ROI  +16.2   without  59.6% n=166 ROI   +5.4   lift  -20.5pt /  +10.8ROI  z -3.38   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  39.2% n= 74 ROI   +5.2   without  61.2% n= 98 ROI  +16.6   lift  -22.0pt /  -11.3ROI  z -2.86   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  32.7% n= 52 ROI   +0.2   without  55.3% n=114 ROI   -3.0   lift  -22.6pt /   +3.1ROI  z -2.70   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  31.0% n= 29 ROI   -2.5   without  53.5% n= 71 ROI   -2.5   lift  -22.5pt /   +0.0ROI  z -2.04   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NFL

  does rlm_quiet improve on its parent follow_move?
    moneyline all         with  10.7% n= 28 ROI  -72.8   without  64.7% n= 34 ROI   -3.1   lift  -54.0pt /  -69.6ROI  z -4.31   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  10.7% n= 28 ROI  -72.8   without  64.7% n= 34 ROI   -3.1   lift  -54.0pt /  -69.6ROI  z -4.31   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm improve on its parent follow_move?
    spread    all         with  14.8% n= 27 ROI  -71.1   without  54.1% n= 37 ROI   +3.9   lift  -39.2pt /  -75.0ROI  z -3.20
    spread    3k+         with  14.8% n= 27 ROI  -71.1   without  54.1% n= 37 ROI   +3.9   lift  -39.2pt /  -75.0ROI  z -3.20
    moneyline all         with  15.6% n= 32 ROI  -60.9   without  66.7% n= 30 ROI   -6.6   lift  -51.0pt /  -54.3ROI  z -4.09   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  15.6% n= 32 ROI  -60.9   without  66.7% n= 30 ROI   -6.6   lift  -51.0pt /  -54.3ROI  z -4.09   [ML: read ROI only, hit lift is a dog/fav artifact]

## 6. RECORDED FEATURES, SCORED AS CONDITIONERS

  Splitting calls already made. No call changes, so the holdout does NOT move.
  This is what 'RECORDED and consumed by nothing' was costing.

  56 comparisons made. Chance alone gives ~2.8 at |z|>=2.0 and
  ~5.6 at |z|>=1.65. Read every row below against those two numbers.

  sport per  feature        mkt                         WITH                WITHOUT      z
  nfl   fit  deep_series    spread         36.9% n=179 -30.0       73.5% n=34 +36.8  -3.96
  cbb   fwd  mny_gave_back  moneyline      42.1% n=1453 -8.7      48.5% n=1607 +3.8  -3.56
  cbb   fit  line_reversed  total          58.2% n=402 +11.3      49.1% n=3098 -6.2   3.43
  cbb   fit  lim_slashed    spread          72.9% n=48 +41.5      49.5% n=2990 -6.1   3.22
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  nfl   fwd  mny_crossed    spread           48.4% n=64 -6.8      28.3% n=127 -45.7   2.75
  cbb   fwd  line_reversed  moneyline      48.5% n=1162 +3.0      43.5% n=1898 -5.3   2.71
  cbb   fit  line_ineff     moneyline      43.0% n=1022 -1.7      48.7% n=1192 +0.4  -2.68
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.9% n=3433 -4.7   2.56
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  cbb   fwd  lim_slashed    moneyline       57.4% n=94 +52.6      45.0% n=2966 -3.9   2.38
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  cbb   fit  mny_crossed    total          49.3% n=2821 -5.9       53.9% n=679 +3.1  -2.17
  cbb   fwd  mny_crossed    total          51.8% n=3414 -1.0      46.2% n=409 -11.6   2.15
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  cbb   fit  mny_gave_back  spread         51.9% n=1157 -1.1      48.5% n=1881 -8.0   1.82
  cbb   fwd  mny_crossed    spread         51.4% n=1916 -2.5      48.3% n=1073 -7.9   1.62
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  cbb   fit  line_ineff     total           52.9% n=681 +1.1      49.5% n=2819 -5.4   1.57
  cbb   fit  line_reversed  moneyline       47.9% n=941 +9.4      44.6% n=1273 -7.9   1.54
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  cbb   fit  mny_gave_back  moneyline       44.3% n=902 -3.4      47.2% n=1312 +1.5  -1.31
  cbb   fit  mny_gave_back  total          49.3% n=1954 -5.8      51.3% n=1546 -2.1  -1.18
  cbb   fwd  line_reversed  spread          47.4% n=340 -9.5      50.6% n=2649 -3.8  -1.14
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  cbb   fwd  mny_crossed    moneyline      44.9% n=2182 -4.8       46.8% n=878 +4.3  -0.98
  cbb   fit  mny_crossed    spread         49.3% n=2111 -6.6       51.1% n=927 -2.5  -0.95
  nfl   fwd  deep_series    total          61.9% n=134 +18.3       69.1% n=55 +31.5  -0.93
  nfl   fwd  mny_gave_back  moneyline        39.6% n=53 -6.2      33.1% n=169 -34.6   0.87
  cbb   fit  line_ineff     spread          48.5% n=715 -8.0      50.2% n=2323 -4.6  -0.80
  cbb   fwd  line_ineff     spread          51.2% n=947 -2.6      49.8% n=2042 -5.3   0.72
  cbb   fwd  line_reversed  total           49.8% n=512 -5.1      51.5% n=3311 -1.6  -0.70
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2173 -0.4  -0.59
  nfl   fwd  line_reversed  moneyline      35.7% n=171 -25.0       31.4% n=51 -37.0   0.57
  nfl   fwd  mny_gave_back  spread          37.2% n=86 -28.2      33.3% n=105 -36.3   0.56
  cbb   fwd  lim_slashed    total           48.8% n=123 -6.9      51.3% n=3700 -1.9  -0.56
  nfl   fwd  mny_gave_back  total           61.3% n=62 +17.9      65.4% n=127 +24.2  -0.55
  cbb   fwd  mny_gave_back  total          51.7% n=1863 -1.2      50.8% n=1960 -3.0   0.54
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  cbb   fwd  line_ineff     total          51.8% n=1254 -1.1      51.0% n=2569 -2.6   0.44
  cbb   fwd  mny_gave_back  spread          49.6% n=770 -5.6      50.5% n=2219 -4.0  -0.41
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  nfl   fwd  deep_series    spread         34.3% n=134 -34.1       36.8% n=57 -29.2  -0.33
  nfl   fwd  line_ineff     moneyline      35.2% n=182 -26.0       32.5% n=40 -35.9   0.32
  nfl   fwd  deep_series    moneyline      35.3% n=153 -21.9       33.3% n=69 -40.7   0.28
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  cbb   fit  mny_crossed    moneyline      46.2% n=1458 -0.9       45.6% n=756 +0.2   0.27
  cbb   fwd  line_ineff     moneyline      45.3% n=1475 -4.8      45.6% n=1585 +0.3  -0.15
  nfl   fwd  mny_crossed    moneyline        35.6% n=45 -8.4      34.5% n=177 -32.7   0.14
  cbb   fit  line_reversed  spread          50.2% n=233 -5.4      49.8% n=2805 -5.4   0.12
  nfl   fwd  line_ineff     spread          34.5% n=29 -33.8      35.2% n=162 -32.4  -0.07
  nfl   fwd  line_ineff     total           63.6% n=44 +21.4      64.1% n=145 +22.3  -0.06
  nfl   fwd  key_crossed    spread          35.3% n=85 -32.9      34.9% n=106 -32.5   0.06
  cbb   fwd  lim_slashed    spread           50.0% n=88 -4.1      50.3% n=2901 -4.4  -0.05

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  15 at |z|>=2.0 against ~2.8 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (15d ago)
         684 fit games, 734 forward games

  nfl: holdout from 2026-11-21 (15d ago)
         43 fit games, 30 forward games
         forward sample is 30 games. Nothing measured forward can
         distinguish a 55% signal from a 50% one yet. Do not promote on it.

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
