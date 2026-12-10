# Propwatch audit

Generated 2026-12-10 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-10
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    not in the last 1 commits (shallow clone — not a failure)
  CBB collector    not in the last 1 commits (shallow clone — not a failure)
  NCAAF collector  last    0.1h ago  (2026-12-10T03:55:33Z)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             SOURCES FAILING as of 2026-12-10T02:38:15Z:
      vsin           HTTPError: HTTP Error 403: Forbidden
      vsin_circa     HTTPError: HTTP Error 403: Forbidden
      (that run reported pulls_fail=0 — the counter
       covers prop requests only, not these)
  cbb              all sources OK as of 2026-12-10T03:34:17Z
  ncaaf            all sources OK as of 2026-12-10T03:55:32Z

  1 feed/source problem(s). EVERY NUMBER BELOW THAT DEPENDS ON THEM IS SUSPECT --
  a dead feed does not look like an error downstream, it looks like a quiet
  market. Check the Actions tab before trusting anything in sections 2-5.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 9 OPEN (not built)

  [RECORDED]      18d  signals that are strict SUBSETS of other signals are graded against the wrong thing  <-- STALE
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      18d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling  <-- STALE
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      17d  the NFL collector dies silently and nothing notices  <-- STALE
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      18d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals  <-- stale
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      18d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports  <-- stale
             raw limits still compared

  [OPEN    ]      18d  steam = many books moving at once  <-- stale
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      18d  our own closing-line model, to price independently of the books  <-- stale
             needs hoopR

  [OPEN    ]      18d  Circa as a second sharp reference alongside Pinnacle  <-- stale
             raw/vsin_circa collected, never parsed

  [OPEN    ]      18d  record each book's OWN observed change time, not our snapshot time  <-- stale
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      18d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.  <-- stale
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      18d  'the public' is one book's clientele, not a fact about the world  <-- stale
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits.

  [OPEN    ]      16d  name Action Network books 15, 49, 68, 71, 75  <-- stale
             nowhere -- only 69 (FanDuel) and 30 (opener) are identified in the codebase
             note: BLOCKING. xbook.py found that book 75 leads the market at z=+3.67 and nobody knows what book 75 is. The AN payload carries no book metadata -- no names, no books array. Identify by cross-referencing a known line at a known time against a named sportsbook, or by finding AN's book-list endpoint. Until then the strongest cross-book result in the project points at an anonymous book.

  3 recorded item(s) past 14 days. Each is a feature being
  computed on every run and read by no grading code. Either grade it (which moves
  the holdout -- that cost is deliberate) or move it to TESTED with a result.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      1997  period=all (fit+fwd re-counted)
      1201  signal pair (derived from singles)
      1103  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 540
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 62    expected-by-chance   53.4   nothing here
    |z| >= 2.0   observed 39    expected-by-chance   24.6   marginally above chance
    |z| >= 2.5   observed 11    expected-by-chance    6.7   marginally above chance
    |z| >= 3.0   observed 7     expected-by-chance    1.5   ABOVE CHANCE -- worth a look

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   284 cells   148 positive / 136 negative   mean z +0.13   sign test p=0.514
         sharp_gap          n= 38  mean z -0.20
         money_moving       n= 31  mean z -0.11
         pin_move           n= 26  mean z +0.05
         rlm_ratio          n= 15  mean z +0.40
         pin_rlm            n= 13  mean z +0.41
         money_delta        n= 17  mean z +0.44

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

  ### FORWARD (out of sample -- evidence)  (284 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  nfl   pin_move               close  total     all              28-7   80.0   49.7   30.3    52.4   3.59
  nfl   pin_move               close  total     40k+ bets        28-7   80.0   49.7   30.3    52.4   3.59
  nfl   follow_move            close  total     all              25-7   78.1   49.6   28.6    49.2   3.23
  nfl   follow_move            close  total     40k+ bets        25-7   78.1   49.6   28.6    49.2   3.23
  cbb   consensus_gap          early  spread    all             92-62   59.7   49.1   10.6    11.1   2.64
  cbb   follow_move            early  moneyline all           294-247   54.3   49.1    5.3     0.5   2.44
  cbb   money_level            close  moneyline <1k bets       101-31   76.5   67.1    9.5     0.0   2.30
  cbb   pin_value              close  spread    1-3k bets     136-101   57.4   50.1    7.3     7.2   2.24
  cbb   rlm_quiet              close  moneyline pin $2k+        60-97   38.2   30.1    8.2    10.6   2.22
  cbb   rlm_ratio              close  total     <1k bets        29-15   65.9   49.7   16.2    26.7   2.15
  cbb   money_level            close  moneyline pin $2k+      220-142   60.8   66.1   -5.3   -11.0  -2.14
  cbb   consensus_gap          early  spread    <1k bets        75-53   58.6   49.2    9.4     9.0   2.13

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

  [   18d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it  (owner: unassigned)

  [   18d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   18d] Does the volume/attention thesis hold in NFL, where public bias is stronger?
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   18d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   18d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: this is a mechanism question, not a data-cut question. What kind of account moves a number while leaving a light money share behind?  (owner: unassigned)

  [   18d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   18d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   18d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   17d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   16d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  51.1% n=237 ROI   -1.5   without  49.3% n=887 ROI   -5.9   lift   +1.8pt /   +4.4ROI  z +0.49
    spread    all    FWD  with  51.7% n=143 ROI   -0.1   without  50.3% n=465 ROI   -3.6   lift   +1.4pt /   +3.6ROI  z +0.30
    spread    <1k         with  38.5% n= 26 ROI  -25.4   without  49.6% n=137 ROI   -5.0   lift  -11.2pt /  -20.5ROI  z -1.05
    spread    1-3k        with  54.5% n=134 ROI   +5.2   without  50.4% n=563 ROI   -3.6   lift   +4.0pt /   +8.8ROI  z +0.84
    spread    1-3k   FWD  with  56.8% n= 74 ROI   +9.8   without  51.6% n=285 ROI   -1.2   lift   +5.2pt /  +11.1ROI  z +0.79
    spread    3k+         with  49.4% n= 77 ROI   -5.0   without  45.5% n=187 ROI  -13.5   lift   +3.9pt /   +8.4ROI  z +0.58
    spread    3k+    FWD  with  46.2% n= 52 ROI  -11.5   without  46.5% n=101 ROI  -11.1   lift   -0.4pt /   -0.4ROI  z -0.04
    total     all         with  47.7% n=541 ROI   -8.4   without  51.3% n=813 ROI   -2.2   lift   -3.6pt /   -6.2ROI  z -1.30
    total     all    FWD  with  49.3% n=345 ROI   -5.2   without  50.6% n=403 ROI   -3.6   lift   -1.3pt /   -1.5ROI  z -0.37
    total     <1k         with  61.8% n= 89 ROI  +18.8   without  47.7% n=111 ROI   -8.8   lift  +14.1pt /  +27.6ROI  z +1.98
    total     <1k    FWD  with  62.9% n= 62 ROI  +21.0   without  54.4% n= 57 ROI   +3.5   lift   +8.5pt /  +17.5ROI  z +0.94
    total     1-3k        with  45.0% n=333 ROI  -13.5   without  52.2% n=502 ROI   -0.5   lift   -7.1pt /  -12.9ROI  z -2.02
    total     1-3k   FWD  with  45.2% n=208 ROI  -13.0   without  52.1% n=240 ROI   -1.0   lift   -6.9pt /  -12.0ROI  z -1.46
    total     3k+         with  44.5% n=119 ROI  -14.3   without  51.0% n=200 ROI   -2.7   lift   -6.5pt /  -11.7ROI  z -1.12
    total     3k+    FWD  with  49.3% n= 75 ROI   -5.1   without  45.3% n=106 ROI  -13.4   lift   +4.1pt /   +8.3ROI  z +0.54
    moneyline all         with  30.3% n=524 ROI   -9.3   without  69.3% n=752 ROI   -5.9   lift  -38.9pt /   -3.5ROI  z -13.72   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  29.2% n=360 ROI  -12.9   without  65.1% n=390 ROI   -6.8   lift  -36.0pt /   -6.1ROI  z -9.85   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  22.9% n= 70 ROI  -18.2   without  71.9% n=135 ROI   -7.4   lift  -49.0pt /  -10.7ROI  z -6.69   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  19.2% n= 52 ROI  -21.2   without  71.2% n= 66 ROI   -4.8   lift  -52.0pt /  -16.4ROI  z -5.61   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  29.1% n=323 ROI  -11.1   without  71.7% n=420 ROI   -4.1   lift  -42.6pt /   -7.1ROI  z -11.53   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  28.7% n=216 ROI  -14.1   without  65.6% n=212 ROI   -5.7   lift  -36.9pt /   -8.5ROI  z -7.64   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  37.4% n=131 ROI   -0.2   without  62.4% n=197 ROI   -8.7   lift  -25.0pt /   +8.5ROI  z -4.45   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  35.9% n= 92 ROI   -5.4   without  60.7% n=112 ROI  -10.2   lift  -24.8pt /   +4.7ROI  z -3.53   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  50.6% n=162 ROI   -3.3   without  49.5% n=962 ROI   -5.2   lift   +1.1pt /   +2.0ROI  z +0.27
    spread    all    FWD  with  52.6% n= 76 ROI   +0.7   without  50.4% n=532 ROI   -3.3   lift   +2.3pt /   +4.0ROI  z +0.37
    spread    1-3k        with  54.6% n= 97 ROI   +4.4   without  50.7% n=600 ROI   -2.9   lift   +4.0pt /   +7.3ROI  z +0.73
    spread    1-3k   FWD  with  61.4% n= 44 ROI  +17.4   without  51.4% n=315 ROI   -1.2   lift   +9.9pt /  +18.6ROI  z +1.24
    spread    3k+         with  42.0% n= 50 ROI  -19.6   without  47.7% n=214 ROI   -9.0   lift   -5.7pt /  -10.6ROI  z -0.72
    spread    3k+    FWD  with  34.6% n= 26 ROI  -33.7   without  48.8% n=127 ROI   -6.6   lift  -14.2pt /  -27.1ROI  z -1.32
    total     all         with  53.8% n=491 ROI   +3.1   without  47.6% n=863 ROI   -9.1   lift   +6.1pt /  +12.2ROI  z +2.17
    total     all    FWD  with  53.6% n=265 ROI   +2.8   without  48.0% n=483 ROI   -8.3   lift   +5.6pt /  +11.1ROI  z +1.45
    total     <1k         with  63.9% n= 72 ROI  +22.9   without  48.4% n=128 ROI   -7.5   lift  +15.5pt /  +30.4ROI  z +2.10
    total     <1k    FWD  with  65.9% n= 44 ROI  +26.7   without  54.7% n= 75 ROI   +4.4   lift  +11.2pt /  +22.2ROI  z +1.20
    total     1-3k        with  52.3% n=308 ROI   +0.1   without  47.6% n=527 ROI   -9.1   lift   +4.6pt /   +9.2ROI  z +1.30
    total     1-3k   FWD  with  51.9% n=156 ROI   -0.4   without  47.3% n=292 ROI   -9.9   lift   +4.7pt /   +9.5ROI  z +0.94
    total     3k+         with  51.4% n=111 ROI   -1.6   without  47.1% n=208 ROI   -9.9   lift   +4.2pt /   +8.4ROI  z +0.72
    total     3k+    FWD  with  49.2% n= 65 ROI   -5.5   without  45.7% n=116 ROI  -12.5   lift   +3.5pt /   +7.0ROI  z +0.46
    moneyline all         with  30.1% n=365 ROI   -7.2   without  62.6% n=911 ROI   -7.3   lift  -32.4pt /   +0.1ROI  z -10.49   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  28.9% n=246 ROI  -11.7   without  57.1% n=504 ROI   -8.8   lift  -28.3pt /   -2.9ROI  z -7.28   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  27.1% n= 48 ROI   +2.1   without  63.7% n=157 ROI  -15.1   lift  -36.6pt /  +17.3ROI  z -4.46   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  24.2% n= 33 ROI  +12.1   without  57.6% n= 85 ROI  -21.4   lift  -33.4pt /  +33.6ROI  z -3.26   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  29.4% n=231 ROI   -9.7   without  63.9% n=512 ROI   -6.0   lift  -34.4pt /   -3.6ROI  z -8.71   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  30.3% n=152 ROI  -10.7   without  56.2% n=276 ROI   -9.5   lift  -25.9pt /   -1.2ROI  z -5.14   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  33.7% n= 86 ROI   -6.0   without  59.1% n=242 ROI   -5.0   lift  -25.4pt /   -1.0ROI  z -4.05   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  27.9% n= 61 ROI  -26.9   without  58.7% n=143 ROI   +0.0   lift  -30.9pt /  -27.0ROI  z -4.04   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  54.3% n=105 ROI   +3.7   without  48.7% n=792 ROI   -6.8   lift   +5.5pt /  +10.4ROI  z +1.07
    spread    all    FWD  with  57.1% n= 56 ROI   +9.0   without  50.2% n=430 ROI   -3.9   lift   +6.9pt /  +12.9ROI  z +0.97
    spread    1-3k        with  59.7% n= 62 ROI  +13.8   without  51.5% n=495 ROI   -1.5   lift   +8.2pt /  +15.4ROI  z +1.21
    spread    1-3k   FWD  with  67.7% n= 31 ROI  +29.2   without  54.5% n=264 ROI   +4.4   lift  +13.2pt /  +24.8ROI  z +1.40
    spread    3k+         with  43.2% n= 37 ROI  -16.9   without  44.6% n=184 ROI  -14.9   lift   -1.3pt /   -2.0ROI  z -0.15
    total     all         with  53.9% n=304 ROI   +3.5   without  47.7% n=602 ROI   -9.0   lift   +6.3pt /  +12.5ROI  z +1.78
    total     all    FWD  with  54.0% n=161 ROI   +3.8   without  46.6% n=348 ROI  -11.2   lift   +7.5pt /  +15.0ROI  z +1.57
    total     <1k         with  59.2% n= 49 ROI  +14.0   without  51.9% n= 79 ROI   -0.8   lift   +7.3pt /  +14.8ROI  z +0.80
    total     <1k    FWD  with  56.0% n= 25 ROI   +8.1   without  56.2% n= 48 ROI   +7.2   lift   -0.2pt /   +0.9ROI  z -0.02
    total     1-3k        with  53.4% n=178 ROI   +2.3   without  46.5% n=372 ROI  -11.3   lift   +6.9pt /  +13.6ROI  z +1.51
    total     1-3k   FWD  with  51.6% n= 93 ROI   -0.9   without  44.6% n=204 ROI  -15.0   lift   +7.0pt /  +14.1ROI  z +1.12
    total     3k+         with  51.9% n= 77 ROI   -0.4   without  48.3% n=151 ROI   -7.7   lift   +3.6pt /   +7.3ROI  z +0.51
    total     3k+    FWD  with  58.1% n= 43 ROI  +11.5   without  45.8% n= 96 ROI  -12.4   lift  +12.3pt /  +23.9ROI  z +1.34
    moneyline all         with  35.7% n=210 ROI  +13.5   without  57.8% n=353 ROI   +0.2   lift  -22.1pt /  +13.3ROI  z -5.07   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  35.3% n=133 ROI  +10.0   without  58.2% n=220 ROI   +5.5   lift  -22.8pt /   +4.6ROI  z -4.16   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  32.0% n= 25 ROI  +55.3   without  56.8% n= 44 ROI   -8.7   lift  -24.8pt /  +64.1ROI  z -1.98   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  38.1% n=126 ROI  +13.2   without  59.9% n=182 ROI   +4.4   lift  -21.8pt /   +8.8ROI  z -3.76   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  37.8% n= 82 ROI   +2.4   without  61.9% n=113 ROI  +14.3   lift  -24.1pt /  -11.9ROI  z -3.33   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  32.2% n= 59 ROI   -3.5   without  55.1% n=127 ROI   -2.6   lift  -22.9pt /   -0.9ROI  z -2.91   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  30.6% n= 36 ROI   -8.0   without  53.6% n= 84 ROI   -2.0   lift  -23.0pt /   -6.0ROI  z -2.32   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NFL

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  23.1% n= 26 ROI  -55.1   without  54.2% n= 48 ROI   +3.9   lift  -31.1pt /  -59.0ROI  z -2.58
    spread    3k+         with  23.1% n= 26 ROI  -55.1   without  54.2% n= 48 ROI   +3.9   lift  -31.1pt /  -59.0ROI  z -2.58
    moneyline all         with  22.9% n= 35 ROI  -33.0   without  66.7% n= 39 ROI   -2.8   lift  -43.8pt /  -30.2ROI  z -3.78   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  22.9% n= 35 ROI  -33.0   without  66.7% n= 39 ROI   -2.8   lift  -43.8pt /  -30.2ROI  z -3.78   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm improve on its parent follow_move?
    spread    all         with  20.7% n= 29 ROI  -59.7   without  57.8% n= 45 ROI  +10.8   lift  -37.1pt /  -70.6ROI  z -3.14
    spread    3k+         with  20.7% n= 29 ROI  -59.7   without  57.8% n= 45 ROI  +10.8   lift  -37.1pt /  -70.6ROI  z -3.14
    total     all         with  65.4% n= 26 ROI  +24.7   without  72.0% n= 25 ROI  +37.9   lift   -6.6pt /  -13.2ROI  z -0.51
    total     3k+         with  65.4% n= 26 ROI  +24.7   without  72.0% n= 25 ROI  +37.9   lift   -6.6pt /  -13.2ROI  z -0.51
    moneyline all         with  25.0% n= 40 ROI  -29.1   without  70.6% n= 34 ROI   -3.0   lift  -45.6pt /  -26.2ROI  z -3.92   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  25.0% n= 40 ROI  -29.1   without  70.6% n= 34 ROI   -3.0   lift  -45.6pt /  -26.2ROI  z -3.92   [ML: read ROI only, hit lift is a dog/fav artifact]

## 6. RECORDED FEATURES, SCORED AS CONDITIONERS

  Splitting calls already made. No call changes, so the holdout does NOT move.
  This is what 'RECORDED and consumed by nothing' was costing.

  57 comparisons made. Chance alone gives ~2.9 at |z|>=2.0 and
  ~5.7 at |z|>=1.65. Read every row below against those two numbers.

  sport per  feature        mkt                         WITH                WITHOUT      z
  cbb   fwd  mny_gave_back  moneyline     41.6% n=1632 -11.1      48.6% n=1892 +4.5  -4.17
  nfl   fit  deep_series    spread         36.9% n=179 -30.0       73.5% n=34 +36.8  -3.96
  cbb   fit  line_reversed  total          57.9% n=409 +10.8      49.1% n=3162 -6.3   3.39
  cbb   fwd  line_reversed  moneyline      48.9% n=1342 +2.6      43.2% n=2182 -6.0   3.28
  cbb   fit  lim_slashed    spread          72.9% n=48 +41.5      49.3% n=3058 -6.5   3.25
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  cbb   fit  line_ineff     moneyline      42.9% n=1063 -2.5      48.7% n=1198 +0.4  -2.79
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.8% n=3504 -4.9   2.58
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  cbb   fwd  lim_slashed    moneyline      56.8% n=111 +42.2      45.0% n=3413 -4.2   2.45
  cbb   fit  mny_crossed    total          49.1% n=2881 -6.3       54.2% n=690 +3.6  -2.42
  nfl   fwd  mny_crossed    spread          51.0% n=100 -1.2      36.6% n=172 -30.1   2.32
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  cbb   fwd  mny_crossed    total          51.4% n=4015 -1.8      45.8% n=437 -12.5   2.24
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  nfl   fwd  mny_crossed    moneyline       29.1% n=55 -25.1       42.0% n=262 -9.1  -1.78
  nfl   fwd  line_reversed  moneyline       42.2% n=251 -3.6       30.3% n=66 -43.3   1.76
  cbb   fit  mny_gave_back  spread         51.6% n=1173 -1.8      48.5% n=1933 -8.1   1.68
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fwd  mny_gave_back  total          67.8% n=115 +29.8      58.4% n=154 +11.1   1.57
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  cbb   fwd  line_reversed  spread          47.2% n=407 -9.8      51.2% n=3190 -2.6  -1.54
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  cbb   fwd  mny_crossed    moneyline      44.6% n=2476 -4.6      47.2% n=1048 +1.8  -1.44
  cbb   fit  line_reversed  moneyline       47.7% n=953 +8.6      44.7% n=1308 -7.9   1.42
  cbb   fwd  mny_crossed    spread         51.6% n=2311 -2.1      49.3% n=1286 -5.7   1.31
  cbb   fit  line_ineff     total           52.3% n=700 -0.0      49.5% n=2871 -5.4   1.31
  cbb   fit  mny_gave_back  moneyline       44.4% n=937 -3.7      47.1% n=1324 +1.0  -1.28
  nfl   fwd  deep_series    moneyline       41.5% n=248 -3.8       33.3% n=69 -40.7   1.23
  nfl   fwd  deep_series    total          60.7% n=214 +15.9       69.1% n=55 +31.5  -1.14
  cbb   fwd  line_ineff     total          52.1% n=1433 -0.5      50.3% n=3019 -4.0   1.11
  nfl   fwd  mny_gave_back  spread         45.3% n=128 -12.5      38.9% n=144 -25.7   1.07
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  cbb   fit  mny_gave_back  total          49.3% n=2012 -5.7      51.1% n=1559 -2.6  -1.04
  nfl   fwd  line_ineff     moneyline       40.8% n=277 -8.4       32.5% n=40 -35.9   1.00
  nfl   fwd  deep_series    spread         43.3% n=215 -16.9       36.8% n=57 -29.2   0.87
  cbb   fit  mny_crossed    spread         49.2% n=2146 -6.9       50.7% n=960 -3.2  -0.81
  cbb   fit  line_ineff     spread          48.4% n=739 -8.2      50.0% n=2367 -5.0  -0.75
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  cbb   fwd  lim_slashed    total           48.2% n=141 -7.9      50.9% n=4311 -2.7  -0.63
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2220 -0.8  -0.59
  cbb   fwd  mny_gave_back  total          51.3% n=2154 -1.9      50.4% n=2298 -3.7   0.58
  cbb   fwd  line_ineff     spread         50.1% n=1166 -4.6      51.1% n=2431 -2.8  -0.56
  cbb   fwd  line_ineff     moneyline      45.9% n=1723 -3.7      44.9% n=1801 -1.8   0.55
  nfl   fwd  mny_gave_back  moneyline        37.5% n=96 -2.8      40.7% n=221 -15.8  -0.54
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  cbb   fit  line_reversed  spread          51.0% n=241 -4.0      49.5% n=2865 -5.9   0.45
  cbb   fwd  line_reversed  total           50.1% n=599 -4.7      51.0% n=3853 -2.6  -0.41
  nfl   fwd  key_crossed    spread         43.4% n=106 -17.0      41.0% n=166 -21.1   0.40
  nfl   fwd  line_ineff     spread          44.2% n=52 -14.6      41.4% n=220 -20.6   0.38
  nfl   fwd  line_ineff     total           64.3% n=70 +22.0      61.8% n=199 +18.1   0.37
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  nfl   fwd  line_ineff     tt_home          48.0% n=25 -9.7        51.4% n=37 -4.9  -0.26
  cbb   fwd  lim_slashed    spread          49.5% n=107 -4.9      50.8% n=3490 -3.3  -0.26
  cbb   fwd  mny_gave_back  spread          51.1% n=993 -2.9      50.7% n=2604 -3.6   0.22
  cbb   fit  mny_crossed    moneyline      46.1% n=1493 -1.3       45.7% n=768 -0.4   0.20

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  15 at |z|>=2.0 against ~2.9 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (19d ago)
         699 fit games, 872 forward games

  nfl: holdout from 2026-11-21 (19d ago)
         43 fit games, 42 forward games
         forward sample is 42 games. Nothing measured forward can
         distinguish a 55% signal from a 50% one yet. Do not promote on it.

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
