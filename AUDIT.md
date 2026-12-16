# Propwatch audit

Generated 2026-12-16 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-16
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    not in the last 1 commits (shallow clone — not a failure)
  CBB collector    not in the last 1 commits (shallow clone — not a failure)
  NCAAF collector  not in the last 1 commits (shallow clone — not a failure)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             SOURCES FAILING as of 2026-12-16T20:38:35Z:
      sbr            HTTPError: HTTP Error 500: Internal Server Error
      vsin           HTTPError: HTTP Error 403: Forbidden
      vsin_circa     HTTPError: HTTP Error 403: Forbidden
      (that run reported pulls_fail=0 — the counter
       covers prop requests only, not these)
  cbb              all sources OK as of 2026-12-16T21:35:01Z
  ncaaf            all sources OK as of 2026-12-16T21:13:51Z

  1 feed/source problem(s). EVERY NUMBER BELOW THAT DEPENDS ON THEM IS SUSPECT --
  a dead feed does not look like an error downstream, it looks like a quiet
  market. Check the Actions tab before trusting anything in sections 2-5.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 9 OPEN (not built)

  [RECORDED]      24d  signals that are strict SUBSETS of other signals are graded against the wrong thing  <-- STALE
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      24d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling  <-- STALE
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      23d  the NFL collector dies silently and nothing notices  <-- STALE
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      24d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals  <-- stale
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      24d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports  <-- stale
             raw limits still compared

  [OPEN    ]      24d  steam = many books moving at once  <-- stale
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      24d  our own closing-line model, to price independently of the books  <-- stale
             needs hoopR

  [OPEN    ]      24d  Circa as a second sharp reference alongside Pinnacle  <-- stale
             raw/vsin_circa collected, never parsed

  [OPEN    ]      24d  record each book's OWN observed change time, not our snapshot time  <-- stale
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      24d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.  <-- stale
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      24d  'the public' is one book's clientele, not a fact about the world  <-- stale
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits.

  [OPEN    ]      22d  name Action Network books 15, 49, 68, 71, 75  <-- stale
             nowhere -- only 69 (FanDuel) and 30 (opener) are identified in the codebase
             note: BLOCKING. xbook.py found that book 75 leads the market at z=+3.67 and nobody knows what book 75 is. The AN payload carries no book metadata -- no names, no books array. Identify by cross-referencing a known line at a known time against a named sportsbook, or by finding AN's book-list endpoint. Until then the strongest cross-book result in the project points at an anonymous book.

  3 recorded item(s) past 14 days. Each is a feature being
  computed on every run and read by no grading code. Either grade it (which moves
  the holdout -- that cost is deliberate) or move it to TESTED with a result.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      2126  period=all (fit+fwd re-counted)
      1271  signal pair (derived from singles)
      1159  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 560
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 64    expected-by-chance   55.4   nothing here
    |z| >= 2.0   observed 36    expected-by-chance   25.5   marginally above chance
    |z| >= 2.5   observed 14    expected-by-chance    7.0   ABOVE CHANCE -- worth a look
    |z| >= 3.0   observed 8     expected-by-chance    1.5   ABOVE CHANCE -- worth a look

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   304 cells   173 positive / 131 negative   mean z +0.24   sign test p=0.019
         pre_move           n=  2  mean z -0.46
         money_moving       n= 31  mean z -0.15
         sharp_gap          n= 39  mean z +0.07
         rlm_ratio          n= 17  mean z +0.53
         pin_rlm            n= 13  mean z +0.56
         follow_move        n= 43  mean z +0.56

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

  ### FORWARD (out of sample -- evidence)  (304 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  nfl   pin_move               close  total     all             35-10   77.8   49.0   28.7    48.5   3.86
  nfl   pin_move               close  total     40k+ bets       35-10   77.8   49.0   28.7    48.5   3.86
  nfl   pin_move               close  total     pin $10-50k      29-9   76.3   49.0   27.3    45.8   3.37
  nfl   follow_move            close  total     all             31-12   72.1   48.7   23.4    37.9   3.07
  nfl   follow_move            close  total     40k+ bets       31-12   72.1   48.7   23.4    37.9   3.07
  cbb   pin_value              close  spread    1-3k bets     154-110   58.3   50.1    8.3     9.1   2.68
  cbb   follow_move            early  moneyline all           325-273   54.3   48.9    5.4    -0.3   2.67
  nfl   follow_move            close  total     pin $10-50k     26-11   70.3   48.5   21.8    34.4   2.65
  cbb   consensus_gap          close  spread    1-3k bets       57-34   62.6   49.6   13.0    16.7   2.49
  cbb   rlm_quiet              close  moneyline pin $2k+       64-103   38.3   29.7    8.6    12.5   2.44
  cbb   consensus_gap          early  spread    all             97-70   58.1   49.3    8.8     8.0   2.27
  cbb   follow_move            early  moneyline <1k bets      274-232   54.2   49.4    4.7     0.6   2.14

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

  [   24d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?  <-- UNTOUCHED
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it  (owner: unassigned)

  [   24d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?  <-- UNTOUCHED
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   24d] Does the volume/attention thesis hold in NFL, where public bias is stronger?  <-- UNTOUCHED
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   24d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?  <-- UNTOUCHED
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   24d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?  <-- UNTOUCHED
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: this is a mechanism question, not a data-cut question. What kind of account moves a number while leaving a light money share behind?  (owner: unassigned)

  [   24d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?  <-- UNTOUCHED
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   24d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?  <-- UNTOUCHED
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   24d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?  <-- UNTOUCHED
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   23d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?  <-- UNTOUCHED
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   22d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.  <-- UNTOUCHED
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  50.4% n=258 ROI   -2.9   without  49.7% n=942 ROI   -5.0   lift   +0.7pt /   +2.2ROI  z +0.20
    spread    all    FWD  with  50.6% n=164 ROI   -2.4   without  51.0% n=520 ROI   -2.3   lift   -0.4pt /   -0.1ROI  z -0.08
    spread    <1k         with  38.5% n= 26 ROI  -25.4   without  49.6% n=141 ROI   -4.9   lift  -11.2pt /  -20.5ROI  z -1.05
    spread    1-3k        with  52.3% n=149 ROI   +1.0   without  50.6% n=595 ROI   -3.3   lift   +1.8pt /   +4.3ROI  z +0.38
    spread    1-3k   FWD  with  52.8% n= 89 ROI   +2.1   without  51.7% n=317 ROI   -0.9   lift   +1.1pt /   +3.0ROI  z +0.18
    spread    3k+         with  50.6% n= 83 ROI   -2.8   without  47.1% n=206 ROI  -10.2   lift   +3.5pt /   +7.4ROI  z +0.54
    spread    3k+    FWD  with  48.3% n= 58 ROI   -7.6   without  49.2% n=120 ROI   -5.9   lift   -0.9pt /   -1.7ROI  z -0.11
    total     all         with  48.2% n=568 ROI   -7.3   without  51.7% n=871 ROI   -1.5   lift   -3.4pt /   -5.8ROI  z -1.27
    total     all    FWD  with  50.0% n=372 ROI   -3.8   without  51.4% n=461 ROI   -2.1   lift   -1.4pt /   -1.7ROI  z -0.40
    total     <1k         with  61.3% n= 93 ROI  +17.9   without  48.2% n=112 ROI   -8.0   lift  +13.1pt /  +25.8ROI  z +1.87
    total     <1k    FWD  with  62.1% n= 66 ROI  +19.5   without  55.2% n= 58 ROI   +5.0   lift   +6.9pt /  +14.6ROI  z +0.78
    total     1-3k        with  45.8% n=349 ROI  -12.0   without  52.7% n=535 ROI   +0.5   lift   -6.9pt /  -12.4ROI  z -2.00
    total     1-3k   FWD  with  46.4% n=224 ROI  -10.7   without  53.1% n=273 ROI   +1.0   lift   -6.7pt /  -11.6ROI  z -1.48
    total     3k+         with  45.2% n=126 ROI  -13.0   without  50.9% n=224 ROI   -2.9   lift   -5.7pt /  -10.1ROI  z -1.02
    total     3k+    FWD  with  50.0% n= 82 ROI   -3.9   without  46.2% n=130 ROI  -11.9   lift   +3.8pt /   +8.0ROI  z +0.55
    moneyline all         with  30.2% n=557 ROI   -9.7   without  69.8% n=799 ROI   -5.5   lift  -39.7pt /   -4.1ROI  z -14.41   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  29.0% n=393 ROI  -13.1   without  66.6% n=437 ROI   -6.1   lift  -37.6pt /   -7.0ROI  z -10.82   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  23.6% n= 72 ROI  -16.8   without  71.7% n=138 ROI   -8.0   lift  -48.1pt /   -8.8ROI  z -6.66   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  20.4% n= 54 ROI  -19.3   without  71.0% n= 69 ROI   -6.0   lift  -50.6pt /  -13.2ROI  z -5.58   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  28.0% n=343 ROI  -15.0   without  72.6% n=442 ROI   -3.6   lift  -44.6pt /  -11.4ROI  z -12.43   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  27.1% n=236 ROI  -19.4   without  67.9% n=234 ROI   -4.6   lift  -40.8pt /  -14.8ROI  z -8.86   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  38.7% n=142 ROI   +6.6   without  63.0% n=219 ROI   -8.0   lift  -24.3pt /  +14.6ROI  z -4.52   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  37.9% n=103 ROI   +4.5   without  61.9% n=134 ROI   -8.7   lift  -24.1pt /  +13.2ROI  z -3.68   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  51.4% n=175 ROI   -1.8   without  49.6% n=1025 ROI   -5.1   lift   +1.9pt /   +3.3ROI  z +0.46
    spread    all    FWD  with  53.9% n= 89 ROI   +3.1   without  50.4% n=595 ROI   -3.1   lift   +3.5pt /   +6.2ROI  z +0.62
    spread    1-3k        with  54.7% n=106 ROI   +4.5   without  50.3% n=638 ROI   -3.6   lift   +4.4pt /   +8.1ROI  z +0.84
    spread    1-3k   FWD  with  60.4% n= 53 ROI  +15.5   without  50.7% n=353 ROI   -2.6   lift   +9.7pt /  +18.1ROI  z +1.31
    spread    3k+         with  44.4% n= 54 ROI  -15.1   without  48.9% n=235 ROI   -6.5   lift   -4.5pt /   -8.6ROI  z -0.60
    spread    3k+    FWD  with  40.0% n= 30 ROI  -23.8   without  50.7% n=148 ROI   -3.0   lift  -10.7pt /  -20.8ROI  z -1.07
    total     all         with  54.3% n=516 ROI   +4.0   without  48.1% n=923 ROI   -8.2   lift   +6.2pt /  +12.2ROI  z +2.24
    total     all    FWD  with  54.5% n=290 ROI   +4.5   without  48.8% n=543 ROI   -6.8   lift   +5.7pt /  +11.4ROI  z +1.56
    total     <1k         with  62.2% n= 74 ROI  +19.6   without  49.6% n=131 ROI   -5.2   lift  +12.5pt /  +24.8ROI  z +1.73
    total     <1k    FWD  with  63.0% n= 46 ROI  +21.2   without  56.4% n= 78 ROI   +7.8   lift   +6.6pt /  +13.4ROI  z +0.73
    total     1-3k        with  53.5% n=325 ROI   +2.6   without  47.9% n=559 ROI   -8.5   lift   +5.6pt /  +11.1ROI  z +1.60
    total     1-3k   FWD  with  54.3% n=173 ROI   +4.2   without  47.8% n=324 ROI   -8.8   lift   +6.5pt /  +13.0ROI  z +1.38
    total     3k+         with  51.3% n=117 ROI   -1.8   without  47.6% n=233 ROI   -9.0   lift   +3.6pt /   +7.2ROI  z +0.64
    total     3k+    FWD  with  49.3% n= 71 ROI   -5.5   without  46.8% n=141 ROI  -10.4   lift   +2.5pt /   +5.0ROI  z +0.34
    moneyline all         with  29.9% n=381 ROI   -7.3   without  62.8% n=975 ROI   -7.2   lift  -32.8pt /   -0.0ROI  z -10.90   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  28.6% n=262 ROI  -11.4   without  58.1% n=568 ROI   -8.5   lift  -29.5pt /   -2.9ROI  z -7.90   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  27.1% n= 48 ROI   +2.1   without  63.6% n=162 ROI  -14.9   lift  -36.5pt /  +17.0ROI  z -4.47   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  24.2% n= 33 ROI  +12.1   without  57.8% n= 90 ROI  -20.6   lift  -33.5pt /  +32.7ROI  z -3.30   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  28.6% n=241 ROI  -12.4   without  64.0% n=544 ROI   -6.8   lift  -35.3pt /   -5.6ROI  z -9.15   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  29.0% n=162 ROI  -14.8   without  57.1% n=308 ROI  -10.6   lift  -28.1pt /   -4.2ROI  z -5.80   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  34.8% n= 92 ROI   +1.4   without  59.9% n=269 ROI   -3.5   lift  -25.1pt /   +4.9ROI  z -4.16   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  29.9% n= 67 ROI  -14.9   without  60.0% n=170 ROI   +1.7   lift  -30.1pt /  -16.6ROI  z -4.18   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  55.8% n=113 ROI   +6.3   without  48.5% n=841 ROI   -7.2   lift   +7.2pt /  +13.5ROI  z +1.45
    spread    all    FWD  with  59.4% n= 64 ROI  +13.1   without  49.7% n=479 ROI   -4.9   lift   +9.7pt /  +18.0ROI  z +1.46
    spread    1-3k        with  59.7% n= 67 ROI  +13.8   without  51.5% n=526 ROI   -1.5   lift   +8.2pt /  +15.3ROI  z +1.26
    spread    1-3k   FWD  with  66.7% n= 36 ROI  +27.0   without  54.2% n=295 ROI   +3.8   lift  +12.4pt /  +23.3ROI  z +1.42
    spread    3k+         with  47.5% n= 40 ROI   -9.0   without  43.2% n=199 ROI  -17.4   lift   +4.3pt /   +8.4ROI  z +0.50
    total     all         with  54.5% n=319 ROI   +4.7   without  47.7% n=642 ROI   -9.1   lift   +6.9pt /  +13.7ROI  z +2.01
    total     all    FWD  with  55.1% n=176 ROI   +5.9   without  46.6% n=388 ROI  -11.1   lift   +8.5pt /  +17.0ROI  z +1.86
    total     <1k         with  59.2% n= 49 ROI  +14.0   without  52.5% n= 80 ROI   +0.3   lift   +6.7pt /  +13.7ROI  z +0.74
    total     <1k    FWD  with  56.0% n= 25 ROI   +8.1   without  57.1% n= 49 ROI   +8.8   lift   -1.1pt /   -0.7ROI  z -0.09
    total     1-3k        with  54.7% n=190 ROI   +4.9   without  46.6% n=393 ROI  -11.2   lift   +8.2pt /  +16.2ROI  z +1.85
    total     1-3k   FWD  with  54.3% n=105 ROI   +4.3   without  44.9% n=225 ROI  -14.5   lift   +9.4pt /  +18.8ROI  z +1.59
    total     3k+         with  51.2% n= 80 ROI   -1.8   without  47.9% n=169 ROI   -8.5   lift   +3.3pt /   +6.7ROI  z +0.49
    total     3k+    FWD  with  56.5% n= 46 ROI   +8.3   without  45.6% n=114 ROI  -12.9   lift  +10.9pt /  +21.1ROI  z +1.25
    moneyline all         with  35.5% n=220 ROI  +14.0   without  57.9% n=375 ROI   -0.3   lift  -22.4pt /  +14.3ROI  z -5.28   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  35.0% n=143 ROI  +11.1   without  58.3% n=242 ROI   +4.2   lift  -23.3pt /   +6.9ROI  z -4.42   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  32.0% n= 25 ROI  +55.3   without  57.8% n= 45 ROI   -4.9   lift  -25.8pt /  +60.2ROI  z -2.07   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  37.4% n=131 ROI  +10.9   without  59.9% n=192 ROI   +3.4   lift  -22.5pt /   +7.4ROI  z -3.97   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  36.8% n= 87 ROI   -0.5   without  61.8% n=123 ROI  +12.0   lift  -25.0pt /  -12.5ROI  z -3.57   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  32.8% n= 64 ROI   +4.4   without  55.1% n=138 ROI   -3.9   lift  -22.3pt /   +8.3ROI  z -2.95   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  31.7% n= 41 ROI   +4.9   without  53.7% n= 95 ROI   -3.9   lift  -22.0pt /   +8.8ROI  z -2.36   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NFL

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  30.3% n= 33 ROI  -40.8   without  54.7% n= 53 ROI   +4.8   lift  -24.4pt /  -45.6ROI  z -2.21
    spread    3k+         with  30.3% n= 33 ROI  -40.8   without  54.7% n= 53 ROI   +4.8   lift  -24.4pt /  -45.6ROI  z -2.21
    total     all         with  57.1% n= 28 ROI   +9.1   without  73.5% n= 34 ROI  +40.9   lift  -16.4pt /  -31.7ROI  z -1.36
    total     3k+         with  57.1% n= 28 ROI   +9.1   without  73.5% n= 34 ROI  +40.9   lift  -16.4pt /  -31.7ROI  z -1.36
    moneyline all         with  26.2% n= 42 ROI  -28.0   without  68.1% n= 47 ROI   -1.5   lift  -41.9pt /  -26.5ROI  z -3.95   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  36.0% n= 25 ROI   +1.3   without  58.6% n= 29 ROI  -19.7   lift  -22.6pt /  +20.9ROI  z -1.66   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  26.2% n= 42 ROI  -28.0   without  68.1% n= 47 ROI   -1.5   lift  -41.9pt /  -26.5ROI  z -3.95   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  36.0% n= 25 ROI   +1.3   without  58.6% n= 29 ROI  -19.7   lift  -22.6pt /  +20.9ROI  z -1.66   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm improve on its parent follow_move?
    spread    all         with  28.6% n= 35 ROI  -44.2   without  56.9% n= 51 ROI   +8.9   lift  -28.3pt /  -53.1ROI  z -2.59
    spread    3k+         with  28.6% n= 35 ROI  -44.2   without  56.9% n= 51 ROI   +8.9   lift  -28.3pt /  -53.1ROI  z -2.59
    total     all         with  57.6% n= 33 ROI   +9.7   without  75.9% n= 29 ROI  +45.7   lift  -18.3pt /  -36.0ROI  z -1.52
    total     3k+         with  57.6% n= 33 ROI   +9.7   without  75.9% n= 29 ROI  +45.7   lift  -18.3pt /  -36.0ROI  z -1.52
    moneyline all         with  27.7% n= 47 ROI  -25.3   without  71.4% n= 42 ROI   -1.5   lift  -43.8pt /  -23.8ROI  z -4.12   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  33.3% n= 27 ROI   -6.2   without  63.0% n= 27 ROI  -13.7   lift  -29.6pt /   +7.5ROI  z -2.18   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  27.7% n= 47 ROI  -25.3   without  71.4% n= 42 ROI   -1.5   lift  -43.8pt /  -23.8ROI  z -4.12   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  33.3% n= 27 ROI   -6.2   without  63.0% n= 27 ROI  -13.7   lift  -29.6pt /   +7.5ROI  z -2.18   [ML: read ROI only, hit lift is a dog/fav artifact]

## 6. RECORDED FEATURES, SCORED AS CONDITIONERS

  Splitting calls already made. No call changes, so the holdout does NOT move.
  This is what 'RECORDED and consumed by nothing' was costing.

  58 comparisons made. Chance alone gives ~2.9 at |z|>=2.0 and
  ~5.8 at |z|>=1.65. Read every row below against those two numbers.

  sport per  feature        mkt                         WITH                WITHOUT      z
  nfl   fit  deep_series    spread         36.9% n=179 -30.0       73.5% n=34 +36.8  -3.96
  cbb   fwd  mny_gave_back  moneyline      42.1% n=1744 -7.7      48.2% n=2080 +2.0  -3.79
  cbb   fwd  line_reversed  moneyline      49.2% n=1442 +5.6      43.1% n=2382 -7.3   3.69
  cbb   fit  line_reversed  total          57.9% n=409 +10.8      49.1% n=3162 -6.3   3.39
  cbb   fit  lim_slashed    spread          72.9% n=48 +41.5      49.3% n=3058 -6.5   3.25
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  cbb   fit  line_ineff     moneyline      42.9% n=1063 -2.5      48.7% n=1198 +0.4  -2.79
  cbb   fwd  mny_crossed    total          52.0% n=4433 -0.6      45.4% n=491 -13.2   2.78
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.8% n=3504 -4.9   2.58
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  cbb   fit  mny_crossed    total          49.1% n=2881 -6.3       54.2% n=690 +3.6  -2.42
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  nfl   fwd  mny_crossed    spread          52.2% n=113 +1.2      42.0% n=257 -19.5   1.81
  cbb   fit  mny_gave_back  spread         51.6% n=1173 -1.8      48.5% n=1933 -8.1   1.68
  nfl   fwd  deep_series    moneyline       42.6% n=359 -7.3       32.5% n=77 -43.3   1.64
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  nfl   fwd  line_ineff     spread           52.3% n=86 +1.3      43.0% n=284 -17.6   1.53
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  nfl   fwd  deep_series    total          59.2% n=304 +13.0       69.5% n=59 +32.3  -1.48
  cbb   fwd  mny_crossed    moneyline      44.7% n=2724 -3.9      47.3% n=1100 +1.1  -1.46
  cbb   fwd  line_ineff     total          52.9% n=1537 +1.1      50.7% n=3387 -3.3   1.45
  cbb   fit  line_reversed  moneyline       47.7% n=953 +8.6      44.7% n=1308 -7.9   1.42
  cbb   fit  line_ineff     total           52.3% n=700 -0.0      49.5% n=2871 -5.4   1.31
  cbb   fit  mny_gave_back  moneyline       44.4% n=937 -3.7      47.1% n=1324 +1.0  -1.28
  cbb   fwd  mny_gave_back  total          52.3% n=2354 +0.0      50.5% n=2570 -3.6   1.25
  cbb   fwd  mny_crossed    spread         51.6% n=2645 -2.0      49.7% n=1381 -5.1   1.16
  nfl   fwd  line_ineff     moneyline      41.7% n=396 -11.4       32.5% n=40 -35.9   1.12
  cbb   fwd  line_reversed  spread          48.5% n=474 -7.4      51.3% n=3552 -2.5  -1.12
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  cbb   fit  mny_gave_back  total          49.3% n=2012 -5.7      51.1% n=1559 -2.6  -1.04
  cbb   fwd  lim_slashed    total           55.2% n=172 +5.5      51.2% n=4752 -2.2   1.03
  cbb   fwd  lim_slashed    moneyline      49.3% n=138 +18.9      45.3% n=3686 -3.2   0.93
  nfl   fwd  line_ineff     total            57.1% n=91 +8.7      62.1% n=272 +18.6  -0.84
  nfl   fwd  line_reversed  moneyline       42.0% n=324 -9.2      37.5% n=112 -26.6   0.83
  cbb   fit  mny_crossed    spread         49.2% n=2146 -6.9       50.7% n=960 -3.2  -0.81
  nfl   fwd  deep_series    spread         46.1% n=306 -11.5       40.6% n=64 -21.3   0.80
  cbb   fwd  line_reversed  total           49.9% n=641 -4.9      51.6% n=4283 -1.4  -0.78
  nfl   fwd  mny_gave_back  total          63.1% n=160 +20.8      59.1% n=203 +12.5   0.78
  cbb   fit  line_ineff     spread          48.4% n=739 -8.2      50.0% n=2367 -5.0  -0.75
  nfl   fwd  line_ineff     tt_away         44.1% n=34 -16.9        52.8% n=36 -0.6  -0.72
  nfl   fwd  mny_gave_back  spread          47.1% n=170 -9.3      43.5% n=200 -16.4   0.69
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2220 -0.8  -0.59
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  cbb   fit  line_reversed  spread          51.0% n=241 -4.0      49.5% n=2865 -5.9   0.45
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  cbb   fwd  lim_slashed    spread          49.6% n=139 -5.1      51.0% n=3887 -3.0  -0.31
  cbb   fwd  line_ineff     spread         50.6% n=1259 -3.7      51.1% n=2767 -2.8  -0.30
  nfl   fwd  mny_gave_back  moneyline       41.7% n=156 -2.2      40.4% n=280 -20.0   0.27
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  nfl   fwd  mny_crossed    moneyline        39.4% n=66 -1.5      41.1% n=370 -15.8  -0.26
  cbb   fwd  line_ineff     moneyline      45.6% n=1856 -2.5      45.2% n=1968 -2.4   0.26
  cbb   fit  mny_crossed    moneyline      46.1% n=1493 -1.3       45.7% n=768 -0.4   0.20
  nfl   fwd  line_ineff     tt_home          48.4% n=31 -8.9        50.0% n=46 -7.0  -0.14
  cbb   fwd  mny_gave_back  spread         51.0% n=1169 -3.1      50.9% n=2857 -3.1   0.03
  nfl   fwd  key_crossed    spread         45.2% n=124 -13.6      45.1% n=246 -12.9   0.01

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  13 at |z|>=2.0 against ~2.9 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (25d ago)
         699 fit games, 977 forward games

  nfl: holdout from 2026-11-21 (25d ago)
         43 fit games, 57 forward games
         forward sample is 57 games. Nothing measured forward can
         distinguish a 55% signal from a 50% one yet. Do not promote on it.

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
