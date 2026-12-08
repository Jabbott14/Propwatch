# Propwatch audit

Generated 2026-12-08 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-08
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    not in the last 1 commits (shallow clone — not a failure)
  CBB collector    not in the last 1 commits (shallow clone — not a failure)
  NCAAF collector  last    0.1h ago  (2026-12-08T02:50:03Z)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             all sources OK as of 2026-12-08T01:13:56Z
  cbb              all sources OK as of 2026-12-08T02:28:46Z
  ncaaf            all sources OK as of 2026-12-08T02:50:01Z

  all feeds current.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 9 OPEN (not built)

  [RECORDED]      16d  signals that are strict SUBSETS of other signals are graded against the wrong thing  <-- STALE
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      16d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling  <-- STALE
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      15d  the NFL collector dies silently and nothing notices  <-- STALE
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      16d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals  <-- stale
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      16d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports  <-- stale
             raw limits still compared

  [OPEN    ]      16d  steam = many books moving at once  <-- stale
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      16d  our own closing-line model, to price independently of the books  <-- stale
             needs hoopR

  [OPEN    ]      16d  Circa as a second sharp reference alongside Pinnacle  <-- stale
             raw/vsin_circa collected, never parsed

  [OPEN    ]      16d  record each book's OWN observed change time, not our snapshot time  <-- stale
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      16d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.  <-- stale
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      16d  'the public' is one book's clientele, not a fact about the world  <-- stale
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits.

  [OPEN    ]      14d  name Action Network books 15, 49, 68, 71, 75  <-- stale
             nowhere -- only 69 (FanDuel) and 30 (opener) are identified in the codebase
             note: BLOCKING. xbook.py found that book 75 leads the market at z=+3.67 and nobody knows what book 75 is. The AN payload carries no book metadata -- no names, no books array. Identify by cross-referencing a known line at a known time against a named sportsbook, or by finding AN's book-list endpoint. Until then the strongest cross-book result in the project points at an anonymous book.

  3 recorded item(s) past 14 days. Each is a feature being
  computed on every run and read by no grading code. Either grade it (which moves
  the holdout -- that cost is deliberate) or move it to TESTED with a result.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      1976  period=all (fit+fwd re-counted)
      1172  signal pair (derived from singles)
      1095  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 535
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 68    expected-by-chance   52.9   marginally above chance
    |z| >= 2.0   observed 36    expected-by-chance   24.3   marginally above chance
    |z| >= 2.5   observed 11    expected-by-chance    6.6   marginally above chance
    |z| >= 3.0   observed 7     expected-by-chance    1.4   ABOVE CHANCE -- worth a look

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   279 cells   159 positive / 120 negative   mean z +0.16   sign test p=0.023
         sharp_gap          n= 37  mean z -0.25
         money_moving       n= 31  mean z -0.11
         money_level        n= 38  mean z +0.14
         follow_move        n= 37  mean z +0.34
         rlm_ratio          n= 15  mean z +0.45
         money_delta        n= 17  mean z +0.49

  FIT   256 cells   151 positive / 105 negative   mean z +0.06   sign test p=0.005
         money_moving       n= 30  mean z -0.44
         consensus_gap      n= 27  mean z -0.41
         pin_move           n= 18  mean z -0.17
         money_level        n= 38  mean z +0.41
         rlm_ratio          n= 12  mean z +0.49
         pin_rlm            n= 12  mean z +0.61

  Read the two mean-z lines together. Noise is 0 and 0. Overfit-then-failed is
  positive fit and 0 forward. Positive fit and NEGATIVE forward is a third thing,
  and the cells are not independent of each other (same games, nested slices), so
  the p-value above is optimistic. Treat it as a question, not a result.

  ### FORWARD (out of sample -- evidence)  (279 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  nfl   pin_move               close  total     all              28-7   80.0   49.5   30.5    52.4   3.61
  nfl   pin_move               close  total     40k+ bets        28-7   80.0   49.5   30.5    52.4   3.61
  nfl   follow_move            close  total     all              25-7   78.1   49.3   28.8    49.2   3.26
  nfl   follow_move            close  total     40k+ bets        25-7   78.1   49.3   28.8    49.2   3.26
  cbb   follow_move            early  moneyline all           276-225   55.1   48.7    6.4     3.5   2.86
  cbb   pin_value              close  spread    1-3k bets      126-89   58.6   50.1    8.5     9.4   2.49
  cbb   money_level            close  moneyline <1k bets       100-31   76.3   66.2   10.1     0.0   2.45
  cbb   follow_move            early  moneyline <1k bets      240-196   55.0   49.2    5.9     4.5   2.44
  cbb   consensus_gap          early  spread    all             82-59   58.2   48.8    9.3     8.2   2.22
  cbb   money_level            close  total     pin $1-2k     160-198   44.7   50.5   -5.8   -15.1  -2.20
  cbb   rlm_ratio              close  total     <1k bets        29-15   65.9   49.4   16.5    26.7   2.19
  cbb   consensus_gap          close  spread    1-3k bets       45-28   61.6   49.2   12.5    14.7   2.13

  ### FIT (in sample -- hypotheses only)  (256 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  cbb   consensus_gap          close  moneyline all           141-279   33.6   44.9  -11.3   -20.0  -4.67
  cbb   consensus_gap          close  moneyline 1-3k bets      89-167   34.8   46.1  -11.4   -22.6  -3.64
  cbb   consensus_gap          early  moneyline all            91-167   35.3   44.7   -9.5   -20.6  -3.05
  cbb   consensus_gap          early  moneyline <1k bets       77-140   35.5   45.3   -9.9   -24.5  -2.90
  cbb   rlm_quiet              close  total     pin $1-2k       25-47   34.7   50.2  -15.5   -33.4  -2.63
  cbb   money_level            close  moneyline 1-3k bets      268-82   76.6   70.4    6.2    -0.0   2.53
  cbb   consensus_gap          close  moneyline pin $2k+        53-84   38.7   48.8  -10.1   -12.5  -2.37
  cbb   pin_value              close  total     pin limit <$    86-59   59.3   49.8    9.5    12.6   2.29
  cbb   rlm_quiet              close  moneyline pin $2k+        26-40   39.4   27.2   12.2    -4.6   2.23
  cbb   consensus_gap          close  moneyline <1k bets        21-55   27.6   40.1  -12.5   -39.2  -2.22
  cbb   money_level            close  total     3k+ bets        89-63   58.6   49.8    8.7    11.4   2.16
  cbb   money_delta            close  moneyline 1-3k bets       24-98   19.7   28.4   -8.8   -28.6  -2.14

## 3. OPEN QUESTIONS, AGED

  [   16d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it  (owner: unassigned)

  [   16d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   16d] Does the volume/attention thesis hold in NFL, where public bias is stronger?
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   16d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   16d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: this is a mechanism question, not a data-cut question. What kind of account moves a number while leaving a light money share behind?  (owner: unassigned)

  [   16d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   16d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   16d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   15d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   14d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  51.4% n=220 ROI   -0.9   without  49.5% n=843 ROI   -5.5   lift   +1.9pt /   +4.6ROI  z +0.50
    spread    all    FWD  with  52.4% n=126 ROI   +1.1   without  50.8% n=421 ROI   -2.6   lift   +1.5pt /   +3.7ROI  z +0.31
    spread    <1k         with  38.5% n= 26 ROI  -25.4   without  49.6% n=137 ROI   -5.0   lift  -11.2pt /  -20.5ROI  z -1.05
    spread    1-3k        with  55.7% n=122 ROI   +7.6   without  50.5% n=539 ROI   -3.5   lift   +5.3pt /  +11.1ROI  z +1.05
    spread    1-3k   FWD  with  59.7% n= 62 ROI  +15.5   without  51.7% n=261 ROI   -0.9   lift   +8.0pt /  +16.4ROI  z +1.13
    spread    3k+         with  48.6% n= 72 ROI   -6.5   without  46.1% n=167 ROI  -12.3   lift   +2.5pt /   +5.8ROI  z +0.36
    spread    3k+    FWD  with  44.7% n= 47 ROI  -14.4   without  48.1% n= 81 ROI   -8.0   lift   -3.5pt /   -6.4ROI  z -0.38
    total     all         with  47.3% n=518 ROI   -9.1   without  51.4% n=770 ROI   -1.9   lift   -4.1pt /   -7.2ROI  z -1.45
    total     all    FWD  with  48.8% n=322 ROI   -6.2   without  50.8% n=360 ROI   -3.2   lift   -2.1pt /   -3.0ROI  z -0.54
    total     <1k         with  61.8% n= 89 ROI  +18.8   without  47.7% n=111 ROI   -8.8   lift  +14.1pt /  +27.6ROI  z +1.98
    total     <1k    FWD  with  62.9% n= 62 ROI  +21.0   without  54.4% n= 57 ROI   +3.5   lift   +8.5pt /  +17.5ROI  z +0.94
    total     1-3k        with  44.4% n=315 ROI  -14.7   without  52.2% n=481 ROI   -0.5   lift   -7.7pt /  -14.1ROI  z -2.14
    total     1-3k   FWD  with  44.2% n=190 ROI  -14.9   without  52.1% n=219 ROI   -1.1   lift   -7.8pt /  -13.8ROI  z -1.58
    total     3k+         with  43.9% n=114 ROI  -15.6   without  51.7% n=178 ROI   -1.3   lift   -7.8pt /  -14.3ROI  z -1.31
    total     3k+    FWD  with  48.6% n= 70 ROI   -6.6   without  45.2% n= 84 ROI  -13.4   lift   +3.3pt /   +6.8ROI  z +0.41
    moneyline all         with  31.6% n=493 ROI   -5.3   without  69.2% n=714 ROI   -6.1   lift  -37.5pt /   +0.8ROI  z -12.86   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  31.0% n=329 ROI   -7.2   without  64.5% n=352 ROI   -7.3   lift  -33.5pt /   +0.1ROI  z -8.74   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  22.9% n= 70 ROI  -18.2   without  71.6% n=134 ROI   -7.5   lift  -48.8pt /  -10.7ROI  z -6.65   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  19.2% n= 52 ROI  -21.2   without  70.8% n= 65 ROI   -4.9   lift  -51.5pt /  -16.3ROI  z -5.55   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  30.8% n=302 ROI   -5.8   without  71.4% n=406 ROI   -4.1   lift  -40.6pt /   -1.7ROI  z -10.73   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  31.3% n=195 ROI   -6.1   without  64.6% n=198 ROI   -5.8   lift  -33.4pt /   -0.3ROI  z -6.62   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  38.8% n=121 ROI   +3.4   without  62.1% n=174 ROI   -9.7   lift  -23.2pt /  +13.1ROI  z -3.93   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  37.8% n= 82 ROI   -0.8   without  59.6% n= 89 ROI  -12.4   lift  -21.7pt /  +11.6ROI  z -2.84   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  50.7% n=150 ROI   -3.3   without  49.7% n=913 ROI   -4.8   lift   +0.9pt /   +1.5ROI  z +0.21
    spread    all    FWD  with  53.1% n= 64 ROI   +1.5   without  50.9% n=483 ROI   -2.2   lift   +2.2pt /   +3.7ROI  z +0.33
    spread    1-3k        with  54.4% n= 90 ROI   +3.9   without  51.0% n=571 ROI   -2.3   lift   +3.5pt /   +6.2ROI  z +0.61
    spread    1-3k   FWD  with  62.2% n= 37 ROI  +18.7   without  52.1% n=286 ROI   +0.1   lift  +10.1pt /  +18.6ROI  z +1.15
    spread    3k+         with  42.2% n= 45 ROI  -19.2   without  47.9% n=194 ROI   -8.5   lift   -5.7pt /  -10.7ROI  z -0.69
    total     all         with  53.9% n=469 ROI   +3.4   without  47.4% n=819 ROI   -9.5   lift   +6.6pt /  +12.9ROI  z +2.27
    total     all    FWD  with  53.9% n=243 ROI   +3.4   without  47.6% n=439 ROI   -9.0   lift   +6.3pt /  +12.5ROI  z +1.58
    total     <1k         with  63.9% n= 72 ROI  +22.9   without  48.4% n=128 ROI   -7.5   lift  +15.5pt /  +30.4ROI  z +2.10
    total     <1k    FWD  with  65.9% n= 44 ROI  +26.7   without  54.7% n= 75 ROI   +4.4   lift  +11.2pt /  +22.2ROI  z +1.20
    total     1-3k        with  52.0% n=294 ROI   -0.3   without  47.4% n=502 ROI   -9.5   lift   +4.6pt /   +9.2ROI  z +1.26
    total     1-3k   FWD  with  51.4% n=142 ROI   -1.5   without  46.8% n=267 ROI  -10.7   lift   +4.6pt /   +9.2ROI  z +0.88
    total     3k+         with  52.4% n=103 ROI   +0.5   without  46.6% n=189 ROI  -10.9   lift   +5.9pt /  +11.4ROI  z +0.96
    total     3k+    FWD  with  50.9% n= 57 ROI   -2.4   without  44.3% n= 97 ROI  -14.9   lift   +6.5pt /  +12.6ROI  z +0.79
    moneyline all         with  30.9% n=350 ROI   -4.7   without  63.2% n=857 ROI   -6.2   lift  -32.4pt /   +1.5ROI  z -10.24   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  29.9% n=231 ROI   -8.0   without  57.8% n=450 ROI   -6.8   lift  -27.9pt /   -1.2ROI  z -6.90   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  27.1% n= 48 ROI   +2.1   without  63.5% n=156 ROI  -15.2   lift  -36.4pt /  +17.4ROI  z -4.43   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  24.2% n= 33 ROI  +12.1   without  57.1% n= 84 ROI  -21.7   lift  -32.9pt /  +33.8ROI  z -3.21   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  30.4% n=224 ROI   -6.8   without  65.1% n=484 ROI   -3.8   lift  -34.7pt /   -3.0ROI  z -8.62   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  31.7% n=145 ROI   -6.4   without  57.7% n=248 ROI   -5.6   lift  -25.9pt /   -0.8ROI  z -4.97   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  34.6% n= 78 ROI   -2.6   without  59.0% n=217 ROI   -4.9   lift  -24.4pt /   +2.3ROI  z -3.70   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  28.3% n= 53 ROI  -25.0   without  58.5% n=118 ROI   +1.3   lift  -30.2pt /  -26.4ROI  z -3.65   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  54.7% n= 95 ROI   +4.5   without  49.1% n=756 ROI   -6.2   lift   +5.7pt /  +10.6ROI  z +1.04
    spread    all    FWD  with  58.7% n= 46 ROI  +11.9   without  51.0% n=394 ROI   -2.4   lift   +7.7pt /  +14.3ROI  z +0.99
    spread    1-3k        with  60.7% n= 56 ROI  +15.8   without  51.8% n=477 ROI   -1.0   lift   +8.9pt /  +16.8ROI  z +1.27
    spread    1-3k   FWD  with  72.0% n= 25 ROI  +37.2   without  55.3% n=246 ROI   +5.8   lift  +16.7pt /  +31.4ROI  z +1.61
    spread    3k+         with  42.4% n= 33 ROI  -18.5   without  45.2% n=166 ROI  -13.8   lift   -2.8pt /   -4.7ROI  z -0.29
    total     all         with  54.3% n=291 ROI   +4.1   without  47.9% n=568 ROI   -8.6   lift   +6.4pt /  +12.7ROI  z +1.78
    total     all    FWD  with  54.7% n=148 ROI   +5.1   without  46.8% n=314 ROI  -10.7   lift   +7.9pt /  +15.8ROI  z +1.59
    total     <1k         with  59.2% n= 49 ROI  +14.0   without  51.9% n= 79 ROI   -0.8   lift   +7.3pt /  +14.8ROI  z +0.80
    total     <1k    FWD  with  56.0% n= 25 ROI   +8.1   without  56.2% n= 48 ROI   +7.2   lift   -0.2pt /   +0.9ROI  z -0.02
    total     1-3k        with  53.5% n=170 ROI   +2.5   without  46.9% n=358 ROI  -10.5   lift   +6.6pt /  +13.0ROI  z +1.42
    total     1-3k   FWD  with  51.8% n= 85 ROI   -0.7   without  45.3% n=190 ROI  -13.7   lift   +6.5pt /  +13.0ROI  z +1.00
    total     3k+         with  52.8% n= 72 ROI   +1.2   without  48.1% n=131 ROI   -8.1   lift   +4.7pt /   +9.3ROI  z +0.64
    total     3k+    FWD  with  60.5% n= 38 ROI  +16.1   without  44.7% n= 76 ROI  -14.4   lift  +15.8pt /  +30.5ROI  z +1.59
    moneyline all         with  35.6% n=205 ROI  +13.9   without  58.0% n=336 ROI   +0.4   lift  -22.4pt /  +13.5ROI  z -5.06   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  35.2% n=128 ROI  +10.5   without  58.6% n=203 ROI   +6.2   lift  -23.5pt /   +4.3ROI  z -4.16   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  32.0% n= 25 ROI  +55.3   without  56.8% n= 44 ROI   -8.7   lift  -24.8pt /  +64.1ROI  z -1.98   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  38.4% n=125 ROI  +14.1   without  60.5% n=177 ROI   +5.5   lift  -22.1pt /   +8.6ROI  z -3.78   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  38.3% n= 81 ROI   +3.7   without  63.0% n=108 ROI  +16.6   lift  -24.7pt /  -12.9ROI  z -3.36   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  30.9% n= 55 ROI   -5.3   without  54.8% n=115 ROI   -3.8   lift  -23.9pt /   -1.5ROI  z -2.92   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  28.1% n= 32 ROI  -11.6   without  52.8% n= 72 ROI   -3.8   lift  -24.7pt /   -7.8ROI  z -2.33   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NFL

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  23.1% n= 26 ROI  -55.1   without  54.2% n= 48 ROI   +3.9   lift  -31.1pt /  -59.0ROI  z -2.58
    spread    3k+         with  23.1% n= 26 ROI  -55.1   without  54.2% n= 48 ROI   +3.9   lift  -31.1pt /  -59.0ROI  z -2.58
    moneyline all         with  22.9% n= 35 ROI  -33.0   without  68.4% n= 38 ROI   -0.3   lift  -45.6pt /  -32.7ROI  z -3.90   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  22.9% n= 35 ROI  -33.0   without  68.4% n= 38 ROI   -0.3   lift  -45.6pt /  -32.7ROI  z -3.90   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm improve on its parent follow_move?
    spread    all         with  20.7% n= 29 ROI  -59.7   without  57.8% n= 45 ROI  +10.8   lift  -37.1pt /  -70.6ROI  z -3.14
    spread    3k+         with  20.7% n= 29 ROI  -59.7   without  57.8% n= 45 ROI  +10.8   lift  -37.1pt /  -70.6ROI  z -3.14
    total     all         with  65.4% n= 26 ROI  +24.7   without  72.0% n= 25 ROI  +37.9   lift   -6.6pt /  -13.2ROI  z -0.51
    total     3k+         with  65.4% n= 26 ROI  +24.7   without  72.0% n= 25 ROI  +37.9   lift   -6.6pt /  -13.2ROI  z -0.51
    moneyline all         with  25.6% n= 39 ROI  -27.3   without  70.6% n= 34 ROI   -3.0   lift  -44.9pt /  -24.4ROI  z -3.84   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  25.6% n= 39 ROI  -27.3   without  70.6% n= 34 ROI   -3.0   lift  -44.9pt /  -24.4ROI  z -3.84   [ML: read ROI only, hit lift is a dog/fav artifact]

## 6. RECORDED FEATURES, SCORED AS CONDITIONERS

  Splitting calls already made. No call changes, so the holdout does NOT move.
  This is what 'RECORDED and consumed by nothing' was costing.

  57 comparisons made. Chance alone gives ~2.9 at |z|>=2.0 and
  ~5.7 at |z|>=1.65. Read every row below against those two numbers.

  sport per  feature        mkt                         WITH                WITHOUT      z
  cbb   fwd  mny_gave_back  moneyline     41.2% n=1540 -10.7      48.7% n=1753 +5.1  -4.27
  nfl   fit  deep_series    spread         36.9% n=179 -30.0       73.5% n=34 +36.8  -3.96
  cbb   fit  line_reversed  total          57.9% n=409 +10.8      49.1% n=3162 -6.3   3.39
  cbb   fit  lim_slashed    spread          72.9% n=48 +41.5      49.3% n=3058 -6.5   3.25
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  cbb   fit  line_ineff     moneyline      42.9% n=1063 -2.5      48.7% n=1198 +0.4  -2.79
  cbb   fwd  line_reversed  moneyline      48.2% n=1228 +2.5      43.4% n=2065 -5.1   2.69
  nfl   fwd  mny_crossed    spread           53.2% n=94 +3.0      36.6% n=172 -30.1   2.61
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.8% n=3504 -4.9   2.58
  cbb   fwd  lim_slashed    moneyline      57.1% n=105 +43.6      44.8% n=3188 -3.8   2.50
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  cbb   fit  mny_crossed    total          49.1% n=2881 -6.3       54.2% n=690 +3.6  -2.42
  cbb   fwd  mny_crossed    total          52.0% n=3646 -0.7      45.8% n=421 -12.3   2.39
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  cbb   fit  mny_gave_back  spread         51.6% n=1173 -1.8      48.5% n=1933 -8.1   1.68
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  nfl   fwd  deep_series    moneyline       43.3% n=238 +0.2       33.3% n=69 -40.7   1.48
  cbb   fit  line_reversed  moneyline       47.7% n=953 +8.6      44.7% n=1308 -7.9   1.42
  nfl   fwd  mny_gave_back  total          67.8% n=115 +29.8      59.6% n=151 +13.3   1.38
  cbb   fwd  line_reversed  spread          47.2% n=362 -9.8      51.0% n=2858 -3.0  -1.35
  cbb   fit  line_ineff     total           52.3% n=700 -0.0      49.5% n=2871 -5.4   1.31
  nfl   fwd  mny_gave_back  spread          46.7% n=122 -9.8      38.9% n=144 -25.7   1.29
  cbb   fit  mny_gave_back  moneyline       44.4% n=937 -3.7      47.1% n=1324 +1.0  -1.28
  nfl   fwd  line_ineff     moneyline       42.3% n=267 -4.9       32.5% n=40 -35.9   1.18
  cbb   fwd  mny_crossed    spread         51.4% n=2064 -2.5      49.2% n=1156 -6.0   1.16
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  cbb   fit  mny_gave_back  total          49.3% n=2012 -5.7      51.1% n=1559 -2.6  -1.04
  nfl   fwd  deep_series    total          61.6% n=211 +17.6       69.1% n=55 +31.5  -1.02
  nfl   fwd  deep_series    spread         44.0% n=209 -15.5       36.8% n=57 -29.2   0.97
  nfl   fwd  line_reversed  moneyline       42.2% n=251 -3.6       35.7% n=56 -33.2   0.90
  cbb   fwd  lim_slashed    total           47.8% n=134 -8.8      51.5% n=3933 -1.6  -0.85
  nfl   fwd  mny_crossed    moneyline        35.6% n=45 -8.4       42.0% n=262 -9.1  -0.81
  cbb   fit  mny_crossed    spread         49.2% n=2146 -6.9       50.7% n=960 -3.2  -0.81
  cbb   fwd  mny_crossed    moneyline      44.7% n=2329 -3.6       46.3% n=964 +0.9  -0.80
  cbb   fit  line_ineff     spread          48.4% n=739 -8.2      50.0% n=2367 -5.0  -0.75
  cbb   fwd  line_ineff     spread         51.5% n=1022 -2.1      50.2% n=2198 -4.5   0.68
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2220 -0.8  -0.59
  cbb   fwd  mny_gave_back  spread          49.8% n=832 -5.3      50.9% n=2388 -3.2  -0.56
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  cbb   fwd  line_reversed  total           50.3% n=521 -4.2      51.5% n=3546 -1.5  -0.53
  cbb   fit  line_reversed  spread          51.0% n=241 -4.0      49.5% n=2865 -5.9   0.45
  cbb   fwd  line_ineff     total          51.8% n=1318 -0.9      51.1% n=2749 -2.3   0.40
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  cbb   fwd  lim_slashed    spread          49.0% n=100 -5.7      50.6% n=3120 -3.7  -0.32
  nfl   fwd  line_ineff     spread          44.2% n=52 -14.6      42.1% n=214 -19.4   0.28
  cbb   fwd  mny_gave_back  total          51.6% n=1952 -1.4      51.2% n=2115 -2.3   0.27
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  nfl   fwd  line_ineff     tt_home          48.0% n=25 -9.7        51.4% n=35 -4.8  -0.26
  nfl   fwd  key_crossed    spread         43.4% n=106 -17.0      41.9% n=160 -19.4   0.25
  cbb   fwd  line_ineff     moneyline      45.4% n=1579 -2.5      45.0% n=1714 -2.1   0.25
  nfl   fwd  line_ineff     total           64.3% n=70 +22.0      62.8% n=196 +19.9   0.23
  cbb   fit  mny_crossed    moneyline      46.1% n=1493 -1.3       45.7% n=768 -0.4   0.20
  nfl   fwd  mny_gave_back  moneyline        41.9% n=86 +8.5      40.7% n=221 -15.8   0.18

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  15 at |z|>=2.0 against ~2.9 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (17d ago)
         699 fit games, 787 forward games

  nfl: holdout from 2026-11-21 (17d ago)
         43 fit games, 41 forward games
         forward sample is 41 games. Nothing measured forward can
         distinguish a 55% signal from a 50% one yet. Do not promote on it.

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
