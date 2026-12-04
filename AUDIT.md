# Propwatch audit

Generated 2026-12-04 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-04
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    not in the last 1 commits (shallow clone — not a failure)
  CBB collector    last    0.1h ago  (2026-12-04T21:21:47Z)
  NCAAF collector  not in the last 1 commits (shallow clone — not a failure)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             SOURCES FAILING as of 2026-12-04T20:33:27Z:
      vsin           HTTPError: HTTP Error 403: Forbidden
      vsin_circa     HTTPError: HTTP Error 403: Forbidden
      (that run reported pulls_fail=0 — the counter
       covers prop requests only, not these)
  cbb              all sources OK as of 2026-12-04T21:11:46Z
  ncaaf            all sources OK as of 2026-12-04T21:01:49Z

  1 feed/source problem(s). EVERY NUMBER BELOW THAT DEPENDS ON THEM IS SUSPECT --
  a dead feed does not look like an error downstream, it looks like a quiet
  market. Check the Actions tab before trusting anything in sections 2-5.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 9 OPEN (not built)

  [RECORDED]      12d  signals that are strict SUBSETS of other signals are graded against the wrong thing
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      12d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      11d  the NFL collector dies silently and nothing notices
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      12d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      12d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports
             raw limits still compared

  [OPEN    ]      12d  steam = many books moving at once
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      12d  our own closing-line model, to price independently of the books
             needs hoopR

  [OPEN    ]      12d  Circa as a second sharp reference alongside Pinnacle
             raw/vsin_circa collected, never parsed

  [OPEN    ]      12d  record each book's OWN observed change time, not our snapshot time
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      12d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      12d  'the public' is one book's clientele, not a fact about the world
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits.

  [OPEN    ]      10d  name Action Network books 15, 49, 68, 71, 75
             nowhere -- only 69 (FanDuel) and 30 (opener) are identified in the codebase
             note: BLOCKING. xbook.py found that book 75 leads the market at z=+3.67 and nobody knows what book 75 is. The AN payload carries no book metadata -- no names, no books array. Identify by cross-referencing a known line at a known time against a named sportsbook, or by finding AN's book-list endpoint. Until then the strongest cross-book result in the project points at an anonymous book.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      1831  period=all (fit+fwd re-counted)
      1090  signal pair (derived from singles)
      1038  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 451
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 52    expected-by-chance   44.6   nothing here
    |z| >= 2.0   observed 23    expected-by-chance   20.5   nothing here
    |z| >= 2.5   observed 6     expected-by-chance    5.6   nothing here
    |z| >= 3.0   observed 3     expected-by-chance    1.2   ABOVE CHANCE -- worth a look

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   196 cells   110 positive / 86 negative   mean z +0.16   sign test p=0.100
         sharp_gap          n= 22  mean z -0.07
         rlm_quiet          n= 18  mean z +0.05
         follow_move        n= 24  mean z +0.11
         rlm_ratio          n= 12  mean z +0.26
         consensus_gap      n= 20  mean z +0.28
         pin_value          n= 13  mean z +0.36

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

  ### FORWARD (out of sample -- evidence)  (196 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  cbb   money_level            close  moneyline <1k bets        67-16   80.7   65.9   14.8     3.1   2.85
  cbb   follow_move            early  moneyline all           205-177   53.7   47.7    6.0     2.9   2.33
  cbb   money_level            close  total     pin $1-2k     120-149   44.6   51.6   -7.0   -15.3  -2.29
  cbb   consensus_gap          close  moneyline 3k+ bets        41-44   48.2   60.3  -12.1   -26.1  -2.27
  cbb   rlm_quiet              close  moneyline <1k bets         5-31   13.9   31.4  -17.5   -47.0  -2.26
  cbb   follow_move            early  moneyline <1k bets      175-151   53.7   47.9    5.7     4.9   2.09
  cbb   money_delta            close  total     3k+ bets        36-22   62.1   48.4   13.7    19.0   2.08
  cbb   money_delta            close  total     pin $1-2k       62-45   57.9   48.0   10.0    11.3   2.06
  cbb   money_level            close  total     3k+ bets        67-87   43.5   51.7   -8.2   -17.2  -2.03
  cbb   consensus_gap          early  moneyline all           127-133   48.8   54.9   -6.0   -15.3  -1.96
  cbb   rlm_ratio              close  total     <1k bets        22-12   64.7   48.0   16.7    24.4   1.95
  cbb   pin_value              close  spread    1-3k bets       97-72   57.4   49.9    7.5     7.1   1.95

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

  [   12d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it  (owner: unassigned)

  [   12d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   12d] Does the volume/attention thesis hold in NFL, where public bias is stronger?
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   12d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   12d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: this is a mechanism question, not a data-cut question. What kind of account moves a number while leaving a light money share behind?  (owner: unassigned)

  [   12d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   12d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   12d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   11d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   10d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  51.8% n=199 ROI   -0.2   without  49.0% n=739 ROI   -6.6   lift   +2.8pt /   +6.4ROI  z +0.69
    spread    all    FWD  with  52.7% n=110 ROI   +1.8   without  50.0% n=320 ROI   -4.5   lift   +2.7pt /   +6.3ROI  z +0.49
    spread    1-3k        with  55.5% n=110 ROI   +7.1   without  49.0% n=478 ROI   -6.6   lift   +6.5pt /  +13.8ROI  z +1.23
    spread    1-3k   FWD  with  58.5% n= 53 ROI  +13.3   without  48.8% n=201 ROI   -7.0   lift   +9.7pt /  +20.3ROI  z +1.26
    spread    3k+         with  50.0% n= 66 ROI   -4.0   without  47.7% n=151 ROI   -9.4   lift   +2.3pt /   +5.4ROI  z +0.31
    spread    3k+    FWD  with  46.5% n= 43 ROI  -11.1   without  51.5% n= 66 ROI   -1.7   lift   -5.0pt /   -9.3ROI  z -0.51
    total     all         with  46.1% n=456 ROI  -11.5   without  51.9% n=675 ROI   -1.0   lift   -5.8pt /  -10.5ROI  z -1.91
    total     all    FWD  with  46.5% n=269 ROI  -10.6   without  51.7% n=269 ROI   -1.5   lift   -5.2pt /   -9.0ROI  z -1.21
    total     <1k         with  59.2% n= 71 ROI  +13.7   without  45.5% n= 88 ROI  -13.1   lift  +13.7pt /  +26.8ROI  z +1.72
    total     <1k    FWD  with  58.3% n= 48 ROI  +12.2   without  52.9% n= 34 ROI   +0.8   lift   +5.4pt /  +11.4ROI  z +0.48
    total     1-3k        with  43.3% n=277 ROI  -16.8   without  53.3% n=422 ROI   +1.7   lift  -10.0pt /  -18.5ROI  z -2.59
    total     1-3k   FWD  with  41.7% n=156 ROI  -19.8   without  54.6% n=163 ROI   +3.9   lift  -12.9pt /  -23.6ROI  z -2.31
    total     3k+         with  44.4% n=108 ROI  -14.6   without  51.5% n=165 ROI   -1.6   lift   -7.1pt /  -12.9ROI  z -1.14
    total     3k+    FWD  with  49.2% n= 65 ROI   -5.4   without  44.4% n= 72 ROI  -15.0   lift   +4.8pt /   +9.6ROI  z +0.56
    moneyline all         with  31.1% n=421 ROI   -8.2   without  68.6% n=622 ROI   -7.3   lift  -37.5pt /   -0.9ROI  z -11.92   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  30.5% n=259 ROI  -10.4   without  62.4% n=266 ROI  -10.1   lift  -31.9pt /   -0.4ROI  z -7.33   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  20.4% n= 54 ROI  -34.4   without  71.7% n=106 ROI   -8.8   lift  -51.3pt /  -25.7ROI  z -6.16   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  13.9% n= 36 ROI  -47.0   without  71.8% n= 39 ROI   -5.9   lift  -57.9pt /  -41.1ROI  z -5.05   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  30.2% n=255 ROI   -6.5   without  70.1% n=354 ROI   -6.7   lift  -39.9pt /   +0.2ROI  z -9.73   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  30.9% n=149 ROI   -6.2   without  60.0% n=150 ROI  -12.0   lift  -29.1pt /   +5.8ROI  z -5.06   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  38.4% n=112 ROI   +0.6   without  63.6% n=162 ROI   -7.6   lift  -25.2pt /   +8.2ROI  z -4.11   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  37.8% n= 74 ROI   -1.2   without  62.3% n= 77 ROI   -8.5   lift  -24.5pt /   +7.2ROI  z -3.01   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  50.7% n=134 ROI   -3.3   without  49.4% n=804 ROI   -5.6   lift   +1.4pt /   +2.3ROI  z +0.29
    spread    all    FWD  with  54.0% n= 50 ROI   +2.8   without  50.3% n=380 ROI   -3.6   lift   +3.7pt /   +6.4ROI  z +0.50
    spread    1-3k        with  53.8% n= 78 ROI   +2.5   without  49.6% n=510 ROI   -5.1   lift   +4.2pt /   +7.6ROI  z +0.70
    spread    1-3k   FWD  with  65.4% n= 26 ROI  +24.3   without  49.1% n=228 ROI   -5.8   lift  +16.3pt /  +30.1ROI  z +1.57
    spread    3k+         with  45.2% n= 42 ROI  -13.5   without  49.1% n=175 ROI   -6.3   lift   -3.9pt /   -7.1ROI  z -0.45
    total     all         with  52.8% n=424 ROI   +1.2   without  47.5% n=707 ROI   -9.2   lift   +5.3pt /  +10.4ROI  z +1.73
    total     all    FWD  with  51.0% n=200 ROI   -2.2   without  47.9% n=338 ROI   -8.3   lift   +3.1pt /   +6.1ROI  z +0.69
    total     <1k         with  62.9% n= 62 ROI  +21.1   without  44.3% n= 97 ROI  -15.3   lift  +18.6pt /  +36.4ROI  z +2.29
    total     <1k    FWD  with  64.7% n= 34 ROI  +24.4   without  50.0% n= 48 ROI   -4.5   lift  +14.7pt /  +28.9ROI  z +1.32
    total     1-3k        with  50.4% n=266 ROI   -3.5   without  48.7% n=433 ROI   -6.9   lift   +1.6pt /   +3.4ROI  z +0.42
    total     1-3k   FWD  with  47.0% n=115 ROI  -10.0   without  49.0% n=204 ROI   -6.4   lift   -2.1pt /   -3.7ROI  z -0.35
    total     3k+         with  53.1% n= 96 ROI   +1.7   without  46.3% n=177 ROI  -11.3   lift   +6.8pt /  +13.0ROI  z +1.07
    total     3k+    FWD  with  51.0% n= 51 ROI   -2.3   without  44.2% n= 86 ROI  -15.2   lift   +6.8pt /  +12.8ROI  z +0.77
    moneyline all         with  30.1% n=302 ROI  -10.0   without  63.0% n=741 ROI   -6.7   lift  -32.9pt /   -3.3ROI  z -9.66   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  29.2% n=185 ROI  -14.7   without  56.2% n=340 ROI   -7.8   lift  -27.0pt /   -6.9ROI  z -5.92   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  25.0% n= 36 ROI  -19.4   without  62.9% n=124 ROI  -16.9   lift  -37.9pt /   -2.5ROI  z -4.02   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  29.1% n=196 ROI  -10.9   without  64.9% n=413 ROI   -4.6   lift  -35.8pt /   -6.3ROI  z -8.28   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  30.5% n=118 ROI  -11.4   without  55.2% n=181 ROI   -7.6   lift  -24.7pt /   -3.9ROI  z -4.20   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  35.7% n= 70 ROI   -2.5   without  59.3% n=204 ROI   -4.8   lift  -23.6pt /   +2.3ROI  z -3.41   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  30.4% n= 46 ROI  -21.3   without  59.0% n=105 ROI   +2.3   lift  -28.6pt /  -23.6ROI  z -3.24   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  55.6% n= 81 ROI   +6.0   without  49.1% n=666 ROI   -6.2   lift   +6.5pt /  +12.2ROI  z +1.10
    spread    all    FWD  with  60.6% n= 33 ROI  +15.5   without  50.6% n=312 ROI   -3.3   lift  +10.0pt /  +18.8ROI  z +1.09
    spread    1-3k        with  61.7% n= 47 ROI  +17.7   without  50.6% n=417 ROI   -3.4   lift  +11.1pt /  +21.1ROI  z +1.44
    spread    3k+         with  44.8% n= 29 ROI  -13.8   without  46.5% n=155 ROI  -11.3   lift   -1.6pt /   -2.5ROI  z -0.16
    total     all         with  53.5% n=260 ROI   +2.5   without  48.2% n=485 ROI   -7.9   lift   +5.2pt /  +10.3ROI  z +1.36
    total     all    FWD  with  52.1% n=119 ROI   -0.1   without  47.1% n=238 ROI  -10.2   lift   +5.0pt /  +10.1ROI  z +0.90
    total     <1k         with  63.4% n= 41 ROI  +22.0   without  50.0% n= 62 ROI   -4.4   lift  +13.4pt /  +26.4ROI  z +1.34
    total     1-3k        with  50.6% n=154 ROI   -3.0   without  48.0% n=306 ROI   -8.3   lift   +2.6pt /   +5.3ROI  z +0.53
    total     1-3k   FWD  with  44.9% n= 69 ROI  -13.9   without  46.9% n=143 ROI  -10.6   lift   -1.9pt /   -3.3ROI  z -0.26
    total     3k+         with  53.8% n= 65 ROI   +3.1   without  47.9% n=117 ROI   -8.5   lift   +6.0pt /  +11.6ROI  z +0.77
    total     3k+    FWD  with  62.5% n= 32 ROI  +19.5   without  44.4% n= 63 ROI  -15.0   lift  +18.1pt /  +34.5ROI  z +1.66
    moneyline all         with  36.2% n=174 ROI  +14.2   without  58.8% n=294 ROI   +2.3   lift  -22.6pt /  +11.9ROI  z -4.73   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  36.0% n=100 ROI   +9.5   without  59.9% n=162 ROI  +10.5   lift  -23.9pt /   -1.0ROI  z -3.76   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  38.1% n=105 ROI  +16.3   without  60.5% n=152 ROI   +6.4   lift  -22.4pt /   +9.9ROI  z -3.54   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  37.5% n= 64 ROI   +3.6   without  63.1% n= 84 ROI  +20.2   lift  -25.6pt /  -16.6ROI  z -3.09   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  34.7% n= 49 ROI   +6.3   without  54.6% n=108 ROI   -4.7   lift  -19.9pt /  +11.0ROI  z -2.32   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  34.6% n= 26 ROI   +8.8   without  52.3% n= 65 ROI   -5.2   lift  -17.7pt /  +14.0ROI  z -1.53   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NFL

  does rlm_quiet improve on its parent follow_move?
    moneyline all         with  11.1% n= 27 ROI  -71.8   without  64.7% n= 34 ROI   -3.1   lift  -53.6pt /  -68.6ROI  z -4.23   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  11.1% n= 27 ROI  -71.8   without  64.7% n= 34 ROI   -3.1   lift  -53.6pt /  -68.6ROI  z -4.23   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm improve on its parent follow_move?
    spread    all         with  15.4% n= 26 ROI  -69.9   without  54.1% n= 37 ROI   +3.9   lift  -38.7pt /  -73.9ROI  z -3.11
    spread    3k+         with  15.4% n= 26 ROI  -69.9   without  54.1% n= 37 ROI   +3.9   lift  -38.7pt /  -73.9ROI  z -3.11
    moneyline all         with  16.1% n= 31 ROI  -59.6   without  66.7% n= 30 ROI   -6.6   lift  -50.5pt /  -53.0ROI  z -4.01   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  16.1% n= 31 ROI  -59.6   without  66.7% n= 30 ROI   -6.6   lift  -50.5pt /  -53.0ROI  z -4.01   [ML: read ROI only, hit lift is a dog/fav artifact]

## 6. RECORDED FEATURES, SCORED AS CONDITIONERS

  Splitting calls already made. No call changes, so the holdout does NOT move.
  This is what 'RECORDED and consumed by nothing' was costing.

  56 comparisons made. Chance alone gives ~2.8 at |z|>=2.0 and
  ~5.6 at |z|>=1.65. Read every row below against those two numbers.

  sport per  feature        mkt                         WITH                WITHOUT      z
  nfl   fit  deep_series    spread         36.9% n=179 -30.0       73.5% n=34 +36.8  -3.96
  cbb   fwd  mny_gave_back  moneyline     41.4% n=1285 -15.5      49.2% n=1260 +6.8  -3.96
  cbb   fit  line_reversed  total          58.2% n=402 +11.3      49.1% n=3098 -6.2   3.43
  cbb   fit  lim_slashed    spread          72.9% n=48 +41.5      49.5% n=2990 -6.1   3.22
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  cbb   fit  line_ineff     moneyline      43.0% n=1022 -1.7      48.7% n=1192 +0.4  -2.68
  nfl   fwd  mny_crossed    spread           48.4% n=64 -6.8      28.7% n=115 -44.8   2.64
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.9% n=3433 -4.7   2.56
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  cbb   fwd  mny_crossed    total          51.5% n=2839 -1.7      45.2% n=354 -13.7   2.22
  cbb   fit  mny_crossed    total          49.3% n=2821 -5.9       53.9% n=679 +3.1  -2.17
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  cbb   fit  mny_gave_back  spread         51.9% n=1157 -1.1      48.5% n=1881 -8.0   1.82
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  cbb   fwd  line_reversed  moneyline       47.3% n=952 +3.9      44.1% n=1593 -9.5   1.57
  cbb   fit  line_ineff     total           52.9% n=681 +1.1      49.5% n=2819 -5.4   1.57
  cbb   fit  line_reversed  moneyline       47.9% n=941 +9.4      44.6% n=1273 -7.9   1.54
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  cbb   fwd  mny_crossed    moneyline      44.3% n=1813 -6.1       47.5% n=732 -0.6  -1.47
  cbb   fit  mny_gave_back  moneyline       44.3% n=902 -3.4      47.2% n=1312 +1.5  -1.31
  cbb   fit  mny_gave_back  total          49.3% n=1954 -5.8      51.3% n=1546 -2.1  -1.18
  cbb   fwd  line_reversed  spread          47.6% n=267 -9.1      51.2% n=2237 -2.7  -1.13
  cbb   fwd  line_ineff     moneyline      44.2% n=1223 -6.0      46.3% n=1322 -3.1  -1.08
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  cbb   fwd  lim_slashed    spread          43.5% n=46 -16.3      51.0% n=2458 -3.2  -1.01
  cbb   fwd  line_ineff     spread          52.3% n=817 -0.5      50.1% n=1687 -4.8   0.99
  cbb   fit  mny_crossed    spread         49.3% n=2111 -6.6       51.1% n=927 -2.5  -0.95
  nfl   fwd  mny_gave_back  total           61.3% n=62 +17.9      68.0% n=122 +29.2  -0.91
  nfl   fwd  line_ineff     total           71.8% n=39 +36.9      64.1% n=145 +22.3   0.89
  cbb   fwd  mny_gave_back  total          51.5% n=1589 -1.6      50.0% n=1604 -4.5   0.87
  nfl   fwd  mny_gave_back  spread          39.2% n=74 -23.9      33.3% n=105 -36.3   0.80
  cbb   fit  line_ineff     spread          48.5% n=715 -8.0      50.2% n=2323 -4.6  -0.80
  cbb   fwd  line_ineff     total          49.8% n=1031 -5.0      51.2% n=2162 -2.1  -0.79
  nfl   fwd  mny_gave_back  moneyline        39.6% n=53 -6.2      34.2% n=161 -32.1   0.72
  nfl   fwd  line_reversed  moneyline      36.8% n=163 -22.2       31.4% n=51 -37.0   0.71
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  nfl   fwd  deep_series    total          64.3% n=129 +22.8       69.1% n=55 +31.5  -0.62
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2173 -0.4  -0.59
  cbb   fwd  lim_slashed    total           46.8% n=47 -11.6      50.8% n=3146 -2.9  -0.55
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  cbb   fwd  mny_crossed    spread         51.2% n=1655 -3.0       50.2% n=849 -4.2   0.47
  nfl   fwd  deep_series    moneyline      36.6% n=145 -18.6       33.3% n=69 -40.7   0.46
  nfl   fwd  line_ineff     moneyline      36.2% n=174 -23.4       32.5% n=40 -35.9   0.44
  cbb   fwd  lim_slashed    moneyline       42.2% n=45 -26.1      45.3% n=2500 -4.1  -0.41
  cbb   fwd  line_reversed  total           49.9% n=421 -5.0      50.9% n=2772 -2.8  -0.39
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  nfl   fwd  key_crossed    spread          37.0% n=73 -29.3      34.9% n=106 -32.5   0.29
  cbb   fwd  mny_gave_back  spread          50.4% n=653 -4.5      51.0% n=1851 -3.0  -0.27
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  cbb   fit  mny_crossed    moneyline      46.2% n=1458 -0.9       45.6% n=756 +0.2   0.27
  nfl   fwd  deep_series    spread         35.2% n=122 -32.1       36.8% n=57 -29.2  -0.21
  nfl   fwd  line_ineff     spread          34.5% n=29 -33.8      36.0% n=150 -30.7  -0.16
  cbb   fit  line_reversed  spread          50.2% n=233 -5.4      49.8% n=2805 -5.4   0.12
  nfl   fwd  mny_crossed    moneyline        35.6% n=45 -8.4      35.5% n=169 -30.3   0.01

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  13 at |z|>=2.0 against ~2.8 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (13d ago)
         684 fit games, 607 forward games

  nfl: holdout from 2026-11-21 (13d ago)
         43 fit games, 29 forward games
         forward sample is 29 games. Nothing measured forward can
         distinguish a 55% signal from a 50% one yet. Do not promote on it.

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
