# Propwatch audit

Generated 2026-12-19 by `audit.py`. Nobody asked for it; that is the point.

```
==============================================================================
PROPWATCH AUDIT   2026-12-19
==============================================================================

Nobody asked for this. That is the point -- the knowledge base only gets read when
a session opens it, and the guards only fire once a measurement is already wrong.

## 0. IS THE DATA STILL ARRIVING?

  NFL collector    not in the last 1 commits (shallow clone — not a failure)
  CBB collector    not in the last 1 commits (shallow clone — not a failure)
  NCAAF collector  not in the last 1 commits (shallow clone — not a failure)
  NFL grader       not in the last 1 commits (shallow clone — not a failure)
  CBB grader       not in the last 1 commits (shallow clone — not a failure)

  data             all sources OK as of 2026-12-19T17:10:41Z
  cbb              all sources OK as of 2026-12-19T17:12:47Z
  ncaaf            all sources OK as of 2026-12-19T17:13:23Z

  all feeds current.

## 1. RECORDED AND CONSUMED BY NOTHING

  3 RECORDED (computed, graded by nothing) | 9 OPEN (not built)

  [RECORDED]      27d  signals that are strict SUBSETS of other signals are graded against the wrong thing  <-- STALE
             audit.py section 5 computes lift vs parent; the scorecard still grades vs base rate
             note: audit.py section 5 computes filter lift vs parent. Still RECORDED because the live SCORECARD continues to grade rlm_quiet/rlm_ratio/rlm/pin_rlm against a market base rate rather than their parent, so the board a person reads still shows the wrong comparison.

  [RECORDED]      27d  retracement off the Pinnacle extreme -- a number that bottomed and climbed back is not the same as one still falling  <-- STALE
             pin_bounce, retraced -- display only
             note: pin_bounce and pin_extreme are stored on every close row but are not yet in the audit's feature list -- the path-layer features were graded first. Next one to wire in.

  [RECORDED]      26d  the NFL collector dies silently and nothing notices  <-- STALE
             audit.py section 0 (heartbeat) now checks it; the workflow itself is NOT fixed
             note: DEFECT. `snap` ran every ~10 min then STOPPED 2026-11-23T01:12Z -- fifteen minutes before the MIN@SF kickoff -- so that game has no closing data. Came back 10:56Z, 9.7h gap. Died again, 3h gap. Last run 14:46Z and was 7.6h cold when Monday's card was being built. CBB and NCAAF ran clean every 30 min through all of it, which is exactly why nothing looked wrong. collect.yml is cron '7 * * * *' with timeout-minutes 350, so ~6 runs overlap by design, and `continue-on-error: true` means a failing step never surfaces. Suspected cause is Actions concurrency/queue pressure on NFL Sunday (6 overlapping 5h50m snap jobs plus cbb, ncaaf and the graders), but THIS IS UNVERIFIED -- the Actions API was not reachable from the session that found it. Justin needs to read the Actions tab. A stale feed is the worst failure this project has because downstream it does not look like an error, it looks like a quiet market.

  [OPEN    ]      27d  most-bet / most-watched games are where to fade the public -- NOT standalone, but combined with other signals  <-- stale
             volume slice runs on all 12 signals; audit.py section 5 now reports it per filter
             note: HIS CORRECTION, 2026-11-22, and it was right. The standalone form is measured and dead: fading the public INVERTS with volume, 52.1% under 1k bets -> 47.4% at 4k+, spreads 4k+ 43.0% / -17.9% on n=114. But I then closed the whole idea on 3 of 12 signals, which is not a test of it. His words: 'maybe it isn't that easy of just fading public but looking at most bet games and fading public w other signals involved as well -- we have many other different signals too.' Re-run across all 12: n-weighted aggregate is FLAT in every market (|z| all under 1.5), so volume is not a blanket conditioner. Per-cell, 9 of 26 signal x market cells rise monotonically with volume against 4.3 expected by chance, 4 fall -- a mild excess on correlated cells. Spread and total disagree in direction for the same signal (rlm_quiet spread lift +1.3 -> +11.8 with volume; total lift -9.0 -> -22.0). STAYS OPEN: the aggregate says no, the per-cell picture is not flat, NFL cannot check it (0 forward cells at n>=30), and everything above is FIT.

  [OPEN    ]      27d  CFB limits scale differently than NFL, so raw limit comparison is wrong across sports  <-- stale
             raw limits still compared

  [OPEN    ]      27d  steam = many books moving at once  <-- stale
             breadth (books-per-interval) only -- ordering is PERMANENTLY unmeasurable, all 7 books share our snapshot timestamp
             note: data is in hand; the breadth measurement has not been built

  [OPEN    ]      27d  our own closing-line model, to price independently of the books  <-- stale
             needs hoopR

  [OPEN    ]      27d  Circa as a second sharp reference alongside Pinnacle  <-- stale
             raw/vsin_circa collected, never parsed

  [OPEN    ]      27d  record each book's OWN observed change time, not our snapshot time  <-- stale
             collector change, not made -- this is the only thing that would make lead-lag measurable going forward

  [OPEN    ]      27d  the BOOK'S OWN EXPOSURE -- which side the house needs. Upstream of why a number moves.  <-- stale
             not collected anywhere
             note: Justin shared a Patrick Everson / Prime Sportsbook post 2026-11-22 listing 'Biggest House Needs' (Lions -3.5, Panthers -2.5, Bills -16.5, Raiders +10.5, Giants +5.5) alongside sharp action and public plays. We collect tickets and money -- what BETTORS did. We have never had what the BOOK is holding. A book moves a number to balance its own book, so its liability is upstream of the move we measure; every signal in this system reads the move and infers backwards. HONEST LIMIT: this is not published as a feed. It appears in weekly columns written by people (Everson/Prime, VSIN liability reports, SuperBook). Treat it as a manual cross-check when Justin shares one, not a signal input, unless a structured source turns up. Also unresolved: Everson listed Lions -3.5 under BOTH 'Top Public Plays' and 'Biggest House Needs', which is not consistent under either reading of the term -- do not build on it until the convention is confirmed.

  [OPEN    ]      27d  'the public' is one book's clientele, not a fact about the world  <-- stale
             every public/fade signal reads Action Network book 69 only
             note: MATERIAL LIMIT ON THE WHOLE FADE-THE-PUBLIC THESIS, found 2026-11-22 by cross-checking Justin's Everson post. Prime listed 'Dolphins +16.5' as a top public play while our Action Network data read 60% of tickets on BUFFALO -- the opposite side. Prime listed public on Ravens +2.5 where we read 49/50, no lean at all. rlm, rlm_quiet, rlm_ratio, sharp_gap and the volume slices all define 'the public' as FanDuel's ticket split via Action Network. If two books disagree about which side the public is on, then a fade signal is fading one book's customers, and its record is a statement about that book, not about public money. Nothing in the archive can currently test this because we have only ever had one source of splits.

  [OPEN    ]      25d  name Action Network books 15, 49, 68, 71, 75  <-- stale
             nowhere -- only 69 (FanDuel) and 30 (opener) are identified in the codebase
             note: BLOCKING. xbook.py found that book 75 leads the market at z=+3.67 and nobody knows what book 75 is. The AN payload carries no book metadata -- no names, no books array. Identify by cross-referencing a known line at a known time against a named sportsbook, or by finding AN's book-list endpoint. Until then the strongest cross-book result in the project points at an anonymous book.

  3 recorded item(s) past 14 days. Each is a feature being
  computed on every run and read by no grading code. Either grade it (which moves
  the holdout -- that cost is deliberate) or move it to TESTED with a result.

## 2. ANOMALY SCAN, WITH THE MULTIPLE-COMPARISONS DENOMINATOR

  excluded as non-independent or unscoreable:
      2154  period=all (fit+fwd re-counted)
      1294  signal pair (derived from singles)
      1192  market=both (pools base rates)

  independent-ish cells with >=30 decisions: 562
  z is hit rate against each cell's OWN base rate, not against break-even.
    |z| >= 1.65  observed 69    expected-by-chance   55.6   marginally above chance
    |z| >= 2.0   observed 39    expected-by-chance   25.6   marginally above chance
    |z| >= 2.5   observed 12    expected-by-chance    7.0   marginally above chance
    |z| >= 3.0   observed 8     expected-by-chance    1.5   ABOVE CHANCE -- worth a look

  The expected column is not a caveat. It is the comparison. A cell is only
  evidence if the observed count at its z exceeds the expected count, and then
  only the excess is evidence -- not that cell in particular.

  ### SIGN ASYMMETRY (direction, which the count test cannot see)

  FWD   306 cells   177 positive / 129 negative   mean z +0.27   sign test p=0.007
         pre_move           n=  2  mean z -0.51
         money_moving       n= 31  mean z -0.17
         sharp_gap          n= 39  mean z +0.03
         pin_rlm            n= 13  mean z +0.54
         rlm_ratio          n= 18  mean z +0.57
         follow_move        n= 43  mean z +0.62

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

  ### FORWARD (out of sample -- evidence)  (306 cells)

  sport signal                 cp     mkt       slice             W-L   hit%  base%   edge    ROI%      z
  nfl   pin_move               close  total     all             36-10   78.3   49.1   29.2    49.4   3.96
  nfl   pin_move               close  total     40k+ bets       36-10   78.3   49.1   29.2    49.4   3.96
  nfl   pin_move               close  total     pin $10-50k      30-9   76.9   49.1   27.8    46.9   3.48
  nfl   follow_move            close  total     all             32-12   72.7   48.7   24.0    39.1   3.19
  nfl   follow_move            close  total     40k+ bets       32-12   72.7   48.7   24.0    39.1   3.19
  nfl   follow_move            close  total     pin $10-50k     27-11   71.1   48.5   22.5    35.9   2.78
  cbb   rlm_quiet              close  moneyline pin $2k+       67-113   37.2   28.8    8.4     9.4   2.50
  cbb   consensus_gap          close  spread    1-3k bets       60-37   61.9   49.5   12.4    15.2   2.43
  cbb   pin_value              close  spread    1-3k bets     166-125   57.0   50.0    7.0     6.6   2.40
  cbb   follow_move            early  moneyline all           340-293   53.7   49.0    4.7    -2.3   2.37
  cbb   money_level            close  spread    1-3k bets     306-258   54.3   49.4    4.8     3.1   2.31
  cbb   pin_move               close  spread    3k+ bets        66-94   41.2   50.3   -9.0   -21.4  -2.29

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

  [   27d] Is the low-limit CBB totals cell real or is it where this dataset's noise concentrates?  <-- UNTOUCHED
           why: pin_value reads 60.4% there vs 47.7% at high limits (totals only, spreads flat), and pin_rlm and rlm_ratio are ALSO better under $1k. The same corner keeps reappearing across unrelated signals. Either thin markets where Pinnacle has not done the work and FanDuel copies a lazy number, or noise. They look identical and it has never survived forward.
           next: forward-only test; the plausibility guard already flags it  (owner: unassigned)

  [   27d] Does cross-book BREADTH (how many books move within an interval) predict anything, given ordering is unmeasurable?  <-- UNTOUCHED
           why: the only survivable form of the steam idea. Data is in hand.
           next: build the breadth measurement  (owner: unassigned)

  [   27d] Does the volume/attention thesis hold in NFL, where public bias is stronger?  <-- UNTOUCHED
           why: it inverted in CBB, but NFL's n=43 cannot answer it either way. If the thesis is right anywhere it is probably NFL.
           next: most of a season of forward data  (owner: unassigned)

  [   27d] Does rlm_ratio's lift over follow_move on totals (+8.1 pts, ROI -13.1 to +2.6, n=252, z=+2.03) survive forward?  <-- UNTOUCHED
           why: the best-posed result the project has produced, because it is measured against the right denominator -- the parent signal on the same games, not a market base rate. pin_rlm shows the same direction on totals (+5.3 pts, ROI -9.2 to +1.3), which is weak support and not independent of it. FORWARD, 2026-11-22, once the date-field bug was fixed: lift +12.5 pts, ROI -34.8 to -11.0, n=28, z=+1.10. Direction reproduces out of sample. n=28 and z=1.10 are not evidence, but this is the FIRST thing in this project whose direction has held fit-to-forward at all, and note the parent is badly negative forward (34.0%) so part of the lift is the parent being bad.
           next: forward only, let n grow. Do not re-cut it in-sample. Watch whether the lift survives the parent improving.  (owner: unassigned)

  [   27d] Why does rlm_ratio hold forward while rlm_quiet gets worse, when both are Justin's same reverse-movement idea?  <-- UNTOUCHED
           why: they are both filters on follow_move and they split cleanly. rlm_ratio (minority tickets + money share at >=1.2x the ticket share + line confirms) forward lift +12.5 on totals. rlm_quiet (minority tickets AND minority money + line confirms) forward lift -18.2 on the same market. The difference between them is the money ratio: rlm_ratio requires the money to be disproportionately heavy on that side, rlm_quiet requires it to be light. Same line confirmation, opposite money condition, opposite result.
           next: this is a mechanism question, not a data-cut question. What kind of account moves a number while leaving a light money share behind?  (owner: unassigned)

  [   27d] Should the scorecard's signal-PAIR rows be dropped for pairs that agree 100% of the time?  <-- UNTOUCHED
           why: the pair rows exist on the theory that evidence combines. For follow_move+rlm_quiet, which agree 523/523, nothing combines -- the pair row is the child row with a different name, and both appeared in the forward anomaly list as separate cells with identical 24-61 records.
           next: decide whether to drop them or label them nested; either way the anomaly scan already excludes pairs  (owner: unassigned)

  [   27d] For each of the 4 live signals: what mechanism does it trade against, documented OUTSIDE our archive?  <-- UNTOUCHED
           why: a correlation with no mechanism is a hypothesis. The Pinnacle limit/news research was 5 minutes of outside reading and produced two register items. Nothing has been read that way about the other signals.
           next: one signal per week of outside reading  (owner: unassigned)

  [   27d] Does an independent sharp source systematically disagree with follow_move after a number has already travelled?  <-- UNTOUCHED
           why: 2026-11-22, Everson/Prime named sharp action on Saints +11.5 and Raiders +10 -- both the OPPOSITE side from our lean, and in both cases our lean came from follow_move chasing a 1-2 point move that had already happened. follow_move is our worst forward signal, mean z -0.76, +0.22 fit to negative forward. The same source CONFIRMED us where the move was still live: sharps took Bucs at +6.5/+5.5 (Pinnacle has since gone to 3.5) and Eagles at +4.5 (now 3.5). Two confirmations where we were early, two contradictions where we were late. That is a mechanism for the follow_move forward number, not a coincidence.
           next: log Everson's weekly post against our follow_move calls for the rest of the season. n will be tiny; it is a mechanism check, not a signal test.  (owner: unassigned)

  [   26d] Why did price gating come back after being closed with evidence, and what stops the next recurrence?  <-- UNTOUCHED
           why: On 2026-11-22 the whole NFL card was ranked by FanDuel-vs-Pinnacle edge, two artifacts were built around it, and it was described as 'the only column that does not depend on a signal record'. Price gating is in the brain doc's CLOSED list -- the gap is non-monotonic, being a point WORSE than Pinnacle was the best bucket, and it had already been removed once for cutting plays with no support. Justin caught it the second time too, in nearly the same words. CLAUDE.md lists the closed items but a closed item is a fact to recall, not a check that fires. Day-one evidence was mixed: the four signal-only plays that price gating had excluded went 2-2, and the biggest price play (ARI +15.5, $100k limit) lost.
           next: consider making audit.py assert that the current ranking rule is not one of the closed ones -- a closed item that only lives in prose gets re-derived  (owner: unassigned)

  [   25d] Does line_reversed hold forward as n grows? It is the only path feature on both sides of the holdout in both sports.  <-- UNTOUCHED
           why: CBB fit totals 58.2% n=402 ROI +11.3 (z=+3.43); CBB FORWARD moneylines 55.2% n=192 ROI +17.0 (z=+1.85); NFL fit moneylines z=+2.05. A number that reverses at least once behaving differently from one that travels straight is also mechanically plausible -- a reversal means two opposing flows rather than one, so the close is a contested number rather than a settled one. 44 comparisons were made and ~2.2 were expected at |z|>=2, and the cells are not independent.
           next: forward only, let n grow. Do not promote to a SIGNAL yet -- that moves the holdout.  (owner: unassigned)

## 5. FILTER LIFT -- signals that are subsets of other signals

  rlm_quiet and rlm_ratio fire only where follow_move also fires, 100% of the
  time, by construction. pin_rlm sits 87% inside pin_move. They are filters, so
  the comparison that matters is against the PARENT on the same games, not
  against a market base rate. Scored against a base rate they look unremarkable.

  ### CBB

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  51.3% n=279 ROI   -1.2   without  49.7% n=977 ROI   -4.9   lift   +1.5pt /   +3.7ROI  z +0.45
    spread    all    FWD  with  51.9% n=185 ROI   +0.1   without  51.0% n=555 ROI   -2.3   lift   +0.9pt /   +2.4ROI  z +0.21
    spread    <1k         with  38.5% n= 26 ROI  -25.4   without  49.6% n=141 ROI   -4.9   lift  -11.2pt /  -20.5ROI  z -1.05
    spread    1-3k        with  54.0% n=163 ROI   +4.3   without  51.0% n=620 ROI   -2.6   lift   +3.0pt /   +6.9ROI  z +0.69
    spread    1-3k   FWD  with  55.3% n=103 ROI   +7.1   without  52.3% n=342 ROI   +0.3   lift   +3.0pt /   +6.9ROI  z +0.53
    spread    3k+         with  50.0% n= 90 ROI   -4.1   without  46.3% n=216 ROI  -11.7   lift   +3.7pt /   +7.6ROI  z +0.59
    spread    3k+    FWD  with  47.7% n= 65 ROI   -8.9   without  47.7% n=130 ROI   -8.7   lift   +0.0pt /   -0.2ROI  z +0.00
    total     all         with  48.3% n=594 ROI   -7.2   without  52.0% n=922 ROI   -1.0   lift   -3.6pt /   -6.2ROI  z -1.38
    total     all    FWD  with  50.0% n=398 ROI   -3.8   without  52.0% n=512 ROI   -1.1   lift   -2.0pt /   -2.7ROI  z -0.58
    total     <1k         with  61.3% n= 93 ROI  +17.9   without  48.2% n=112 ROI   -8.0   lift  +13.1pt /  +25.8ROI  z +1.87
    total     <1k    FWD  with  62.1% n= 66 ROI  +19.5   without  55.2% n= 58 ROI   +5.0   lift   +6.9pt /  +14.6ROI  z +0.78
    total     1-3k        with  46.5% n=368 ROI  -10.8   without  53.0% n=574 ROI   +0.9   lift   -6.5pt /  -11.7ROI  z -1.95
    total     1-3k   FWD  with  47.3% n=243 ROI   -9.0   without  53.5% n=312 ROI   +1.7   lift   -6.2pt /  -10.7ROI  z -1.45
    total     3k+         with  44.4% n=133 ROI  -14.7   without  51.3% n=236 ROI   -2.2   lift   -6.9pt /  -12.5ROI  z -1.28
    total     3k+    FWD  with  48.3% n= 89 ROI   -7.1   without  47.2% n=142 ROI   -9.9   lift   +1.1pt /   +2.8ROI  z +0.17
    moneyline all         with  29.4% n=591 ROI  -10.5   without  70.1% n=834 ROI   -5.2   lift  -40.7pt /   -5.3ROI  z -15.17   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  28.1% n=427 ROI  -14.0   without  67.4% n=472 ROI   -5.5   lift  -39.3pt /   -8.5ROI  z -11.76   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  23.6% n= 72 ROI  -16.8   without  71.9% n=139 ROI   -7.9   lift  -48.3pt /   -8.9ROI  z -6.70   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  20.4% n= 54 ROI  -19.3   without  71.4% n= 70 ROI   -5.8   lift  -51.1pt /  -13.5ROI  z -5.64   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  27.7% n=364 ROI  -13.9   without  72.5% n=466 ROI   -3.9   lift  -44.8pt /  -10.0ROI  z -12.83   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  26.8% n=257 ROI  -17.5   without  68.2% n=258 ROI   -5.1   lift  -41.4pt /  -12.4ROI  z -9.40   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  36.1% n=155 ROI   +0.2   without  64.2% n=229 ROI   -6.4   lift  -28.1pt /   +6.6ROI  z -5.41   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  34.5% n=116 ROI   -3.9   without  63.9% n=144 ROI   -6.1   lift  -29.4pt /   +2.2ROI  z -4.71   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    spread    all         with  51.6% n=182 ROI   -1.3   without  49.8% n=1074 ROI   -4.6   lift   +1.8pt /   +3.2ROI  z +0.46
    spread    all    FWD  with  54.2% n= 96 ROI   +3.6   without  50.8% n=644 ROI   -2.5   lift   +3.4pt /   +6.1ROI  z +0.62
    spread    1-3k        with  55.9% n=111 ROI   +6.8   without  50.9% n=672 ROI   -2.4   lift   +5.0pt /   +9.2ROI  z +0.97
    spread    1-3k   FWD  with  62.1% n= 58 ROI  +18.8   without  51.7% n=387 ROI   -0.7   lift  +10.4pt /  +19.5ROI  z +1.48
    spread    3k+         with  42.9% n= 56 ROI  -18.2   without  48.4% n=250 ROI   -7.5   lift   -5.5pt /  -10.7ROI  z -0.75
    spread    3k+    FWD  with  37.5% n= 32 ROI  -28.6   without  49.7% n=163 ROI   -4.8   lift  -12.2pt /  -23.7ROI  z -1.26
    total     all         with  53.7% n=542 ROI   +2.9   without  48.8% n=974 ROI   -6.9   lift   +4.9pt /   +9.8ROI  z +1.84
    total     all    FWD  with  53.5% n=316 ROI   +2.6   without  49.8% n=594 ROI   -4.9   lift   +3.6pt /   +7.5ROI  z +1.05
    total     <1k         with  62.2% n= 74 ROI  +19.6   without  49.6% n=131 ROI   -5.2   lift  +12.5pt /  +24.8ROI  z +1.73
    total     <1k    FWD  with  63.0% n= 46 ROI  +21.2   without  56.4% n= 78 ROI   +7.8   lift   +6.6pt /  +13.4ROI  z +0.73
    total     1-3k        with  53.4% n=343 ROI   +2.2   without  48.7% n=599 ROI   -7.0   lift   +4.6pt /   +9.2ROI  z +1.36
    total     1-3k   FWD  with  53.9% n=191 ROI   +3.4   without  49.2% n=364 ROI   -6.3   lift   +4.8pt /   +9.7ROI  z +1.06
    total     3k+         with  49.6% n=125 ROI   -5.0   without  48.4% n=244 ROI   -7.6   lift   +1.2pt /   +2.7ROI  z +0.23
    total     3k+    FWD  with  46.8% n= 79 ROI  -10.1   without  48.0% n=152 ROI   -8.2   lift   -1.2pt /   -2.0ROI  z -0.17
    moneyline all         with  29.7% n=397 ROI   -8.7   without  62.4% n=1028 ROI   -6.9   lift  -32.6pt /   -1.8ROI  z -11.07   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  28.4% n=278 ROI  -13.3   without  57.8% n=621 ROI   -7.9   lift  -29.4pt /   -5.4ROI  z -8.15   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  27.1% n= 48 ROI   +2.1   without  63.8% n=163 ROI  -14.7   lift  -36.7pt /  +16.8ROI  z -4.50   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k    FWD  with  24.2% n= 33 ROI  +12.1   without  58.2% n= 91 ROI  -20.3   lift  -34.0pt /  +32.4ROI  z -3.35   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  28.6% n=252 ROI  -13.6   without  63.5% n=578 ROI   -6.0   lift  -34.9pt /   -7.6ROI  z -9.27   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  28.9% n=173 ROI  -16.3   without  57.0% n=342 ROI   -8.7   lift  -28.1pt /   -7.5ROI  z -6.03   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  34.0% n= 97 ROI   -1.6   without  59.2% n=287 ROI   -4.4   lift  -25.2pt /   +2.8ROI  z -4.30   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  29.2% n= 72 ROI  -17.8   without  59.0% n=188 ROI   -0.3   lift  -29.9pt /  -17.5ROI  z -4.31   [ML: read ROI only, hit lift is a dog/fav artifact]

  does pin_rlm improve on its parent pin_move?
    spread    all         with  56.8% n=118 ROI   +8.4   without  48.7% n=890 ROI   -6.9   lift   +8.1pt /  +15.3ROI  z +1.66
    spread    all    FWD  with  60.9% n= 69 ROI  +16.1   without  49.8% n=528 ROI   -4.7   lift  +11.1pt /  +20.8ROI  z +1.73
    spread    1-3k        with  61.1% n= 72 ROI  +16.7   without  51.9% n=557 ROI   -0.8   lift   +9.2pt /  +17.5ROI  z +1.48
    spread    1-3k   FWD  with  68.3% n= 41 ROI  +30.4   without  54.6% n=326 ROI   +4.4   lift  +13.7pt /  +25.9ROI  z +1.67
    spread    3k+         with  47.5% n= 40 ROI   -9.0   without  42.6% n=216 ROI  -18.6   lift   +4.9pt /   +9.6ROI  z +0.58
    total     all         with  54.0% n=339 ROI   +3.6   without  48.5% n=684 ROI   -7.5   lift   +5.4pt /  +11.0ROI  z +1.64
    total     all    FWD  with  54.1% n=196 ROI   +3.8   without  48.1% n=430 ROI   -8.3   lift   +5.9pt /  +12.2ROI  z +1.38
    total     <1k         with  60.0% n= 50 ROI  +15.5   without  52.5% n= 80 ROI   +0.3   lift   +7.5pt /  +15.3ROI  z +0.84
    total     <1k    FWD  with  57.7% n= 26 ROI  +11.3   without  57.1% n= 49 ROI   +8.8   lift   +0.5pt /   +2.5ROI  z +0.05
    total     1-3k        with  54.2% n=203 ROI   +3.9   without  47.5% n=423 ROI   -9.5   lift   +6.7pt /  +13.3ROI  z +1.56
    total     1-3k   FWD  with  53.4% n=118 ROI   +2.5   without  46.7% n=255 ROI  -11.2   lift   +6.7pt /  +13.7ROI  z +1.21
    total     3k+         with  50.0% n= 86 ROI   -4.1   without  49.2% n=181 ROI   -6.2   lift   +0.8pt /   +2.0ROI  z +0.13
    total     3k+    FWD  with  53.8% n= 52 ROI   +3.2   without  47.6% n=126 ROI   -9.1   lift   +6.2pt /  +12.4ROI  z +0.76
    moneyline all         with  34.3% n=233 ROI   +9.5   without  58.3% n=391 ROI   +0.5   lift  -24.0pt /   +8.9ROI  z -5.79   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  33.3% n=156 ROI   +4.5   without  58.9% n=258 ROI   +5.2   lift  -25.6pt /   -0.6ROI  z -5.05   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline <1k         with  32.0% n= 25 ROI  +55.3   without  57.8% n= 45 ROI   -4.9   lift  -25.8pt /  +60.2ROI  z -2.07   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k        with  36.2% n=141 ROI   +6.0   without  60.3% n=199 ROI   +4.0   lift  -24.1pt /   +2.0ROI  z -4.38   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 1-3k   FWD  with  35.1% n= 97 ROI   -6.4   without  62.3% n=130 ROI  +12.5   lift  -27.3pt /  -18.9ROI  z -4.06   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  31.3% n= 67 ROI   -0.3   without  55.8% n=147 ROI   -2.5   lift  -24.4pt /   +2.3ROI  z -3.32   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  29.5% n= 44 ROI   -2.2   without  54.8% n=104 ROI   -2.0   lift  -25.3pt /   -0.2ROI  z -2.81   [ML: read ROI only, hit lift is a dog/fav artifact]

  ### NFL

  does rlm_quiet improve on its parent follow_move?
    spread    all         with  29.4% n= 34 ROI  -42.5   without  54.7% n= 53 ROI   +4.8   lift  -25.3pt /  -47.3ROI  z -2.32
    spread    3k+         with  29.4% n= 34 ROI  -42.5   without  54.7% n= 53 ROI   +4.8   lift  -25.3pt /  -47.3ROI  z -2.32
    total     all         with  57.1% n= 28 ROI   +9.1   without  74.3% n= 35 ROI  +42.3   lift  -17.1pt /  -33.2ROI  z -1.43
    total     3k+         with  57.1% n= 28 ROI   +9.1   without  74.3% n= 35 ROI  +42.3   lift  -17.1pt /  -33.2ROI  z -1.43
    moneyline all         with  25.6% n= 43 ROI  -29.7   without  68.1% n= 47 ROI   -1.5   lift  -42.5pt /  -28.2ROI  z -4.03   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  34.6% n= 26 ROI   -2.6   without  58.6% n= 29 ROI  -19.7   lift  -24.0pt /  +17.1ROI  z -1.78   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  25.6% n= 43 ROI  -29.7   without  68.1% n= 47 ROI   -1.5   lift  -42.5pt /  -28.2ROI  z -4.03   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  34.6% n= 26 ROI   -2.6   without  58.6% n= 29 ROI  -19.7   lift  -24.0pt /  +17.1ROI  z -1.78   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm_ratio improve on its parent follow_move?
    moneyline all         with  24.0% n= 25 ROI  -41.8   without  56.9% n= 65 ROI   -4.7   lift  -32.9pt /  -37.0ROI  z -2.80   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  24.0% n= 25 ROI  -41.8   without  56.9% n= 65 ROI   -4.7   lift  -32.9pt /  -37.0ROI  z -2.80   [ML: read ROI only, hit lift is a dog/fav artifact]

  does rlm improve on its parent follow_move?
    spread    all         with  27.8% n= 36 ROI  -45.7   without  56.9% n= 51 ROI   +8.9   lift  -29.1pt /  -54.7ROI  z -2.69
    spread    3k+         with  27.8% n= 36 ROI  -45.7   without  56.9% n= 51 ROI   +8.9   lift  -29.1pt /  -54.7ROI  z -2.69
    total     all         with  57.6% n= 33 ROI   +9.7   without  76.7% n= 30 ROI  +47.2   lift  -19.1pt /  -37.5ROI  z -1.61
    total     3k+         with  57.6% n= 33 ROI   +9.7   without  76.7% n= 30 ROI  +47.2   lift  -19.1pt /  -37.5ROI  z -1.61
    moneyline all         with  27.1% n= 48 ROI  -26.8   without  71.4% n= 42 ROI   -1.5   lift  -44.3pt /  -25.3ROI  z -4.20   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline all    FWD  with  32.1% n= 28 ROI   -9.6   without  63.0% n= 27 ROI  -13.7   lift  -30.8pt /   +4.1ROI  z -2.29   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+         with  27.1% n= 48 ROI  -26.8   without  71.4% n= 42 ROI   -1.5   lift  -44.3pt /  -25.3ROI  z -4.20   [ML: read ROI only, hit lift is a dog/fav artifact]
    moneyline 3k+    FWD  with  32.1% n= 28 ROI   -9.6   without  63.0% n= 27 ROI  -13.7   lift  -30.8pt /   +4.1ROI  z -2.29   [ML: read ROI only, hit lift is a dog/fav artifact]

## 6. RECORDED FEATURES, SCORED AS CONDITIONERS

  Splitting calls already made. No call changes, so the holdout does NOT move.
  This is what 'RECORDED and consumed by nothing' was costing.

  58 comparisons made. Chance alone gives ~2.9 at |z|>=2.0 and
  ~5.8 at |z|>=1.65. Read every row below against those two numbers.

  sport per  feature        mkt                         WITH                WITHOUT      z
  nfl   fit  deep_series    spread         36.9% n=179 -30.0       73.5% n=34 +36.8  -3.96
  cbb   fwd  line_reversed  moneyline      48.7% n=1564 +3.4      43.1% n=2547 -9.2   3.51
  cbb   fwd  mny_crossed    total          52.1% n=4822 -0.5      44.7% n=584 -14.7   3.40
  cbb   fit  line_reversed  total          57.9% n=409 +10.8      49.1% n=3162 -6.3   3.39
  cbb   fit  lim_slashed    spread          72.9% n=48 +41.5      49.3% n=3058 -6.5   3.25
  cbb   fwd  mny_gave_back  moneyline      42.5% n=1861 -7.9      47.5% n=2250 -1.4  -3.21
  nfl   fit  mny_crossed    moneyline       21.1% n=38 -55.8      48.4% n=223 -15.8  -3.14
  cbb   fit  line_ineff     moneyline      42.9% n=1063 -2.5      48.7% n=1198 +0.4  -2.79
  cbb   fit  lim_slashed    total           65.7% n=67 +25.6      49.8% n=3504 -4.9   2.58
  nfl   fit  line_ineff     moneyline      40.7% n=209 -30.9       59.6% n=52 +15.6  -2.46
  cbb   fit  mny_crossed    total          49.1% n=2881 -6.3       54.2% n=690 +3.6  -2.42
  nfl   fwd  deep_series    moneyline       42.6% n=359 -7.3       29.2% n=89 -49.6   2.31
  nfl   fit  mny_crossed    total           59.6% n=89 +13.4      43.4% n=113 -16.9   2.28
  nfl   fit  line_reversed  moneyline       50.4% n=139 -8.2      37.7% n=122 -37.0   2.05
  nfl   fwd  mny_crossed    spread          52.2% n=113 +1.2      41.0% n=268 -21.4   2.00
  cbb   fwd  line_ineff     total          53.2% n=1729 +1.5      50.5% n=3677 -3.7   1.84
  nfl   fwd  line_ineff     spread           52.3% n=86 +1.3      42.0% n=295 -19.3   1.69
  cbb   fit  mny_gave_back  spread         51.6% n=1173 -1.8      48.5% n=1933 -8.1   1.68
  nfl   fwd  deep_series    total          59.2% n=304 +13.0       70.3% n=64 +33.9  -1.66
  cbb   fwd  line_reversed  spread          48.0% n=548 -8.4      51.6% n=3882 -1.8  -1.59
  nfl   fit  key_crossed    spread          31.7% n=41 -38.9      45.3% n=172 -14.7  -1.59
  nfl   fit  mny_gave_back  moneyline        51.1% n=90 +7.8      40.9% n=171 -37.1   1.57
  cbb   fwd  mny_crossed    moneyline      44.5% n=2955 -5.9      47.1% n=1156 -0.6  -1.53
  nfl   fit  mny_gave_back  total           41.8% n=55 -20.1       53.7% n=147 +2.6  -1.51
  cbb   fit  line_reversed  moneyline       47.7% n=953 +8.6      44.7% n=1308 -7.9   1.42
  cbb   fwd  mny_gave_back  total          52.3% n=2609 +0.0      50.4% n=2797 -3.9   1.40
  nfl   fwd  deep_series    spread         46.1% n=306 -11.5       37.3% n=75 -27.8   1.37
  cbb   fit  line_ineff     total           52.3% n=700 -0.0      49.5% n=2871 -5.4   1.31
  cbb   fit  mny_gave_back  moneyline       44.4% n=937 -3.7      47.1% n=1324 +1.0  -1.28
  nfl   fit  mny_crossed    spread          33.3% n=27 -37.2      44.1% n=186 -16.8  -1.06
  cbb   fwd  lim_slashed    total           55.2% n=172 +5.5      51.2% n=5234 -2.2   1.04
  cbb   fit  mny_gave_back  total          49.3% n=2012 -5.7      51.1% n=1559 -2.6  -1.04
  cbb   fwd  line_reversed  total           49.5% n=689 -5.8      51.6% n=4717 -1.4  -1.03
  nfl   fwd  line_ineff     moneyline      40.7% n=408 -13.7       32.5% n=40 -35.9   1.01
  cbb   fwd  lim_slashed    moneyline      49.3% n=138 +18.9      45.1% n=3973 -5.2   0.97
  nfl   fwd  mny_gave_back  spread          47.1% n=170 -9.3      42.2% n=211 -19.0   0.95
  nfl   fwd  line_ineff     total            57.1% n=91 +8.7      62.5% n=277 +19.2  -0.90
  cbb   fwd  mny_crossed    spread         51.6% n=2919 -1.9      50.3% n=1511 -3.9   0.84
  cbb   fit  mny_crossed    spread         49.2% n=2146 -6.9       50.7% n=960 -3.2  -0.81
  cbb   fit  line_ineff     spread          48.4% n=739 -8.2      50.0% n=2367 -5.0  -0.75
  nfl   fwd  line_ineff     tt_away         44.1% n=34 -16.9        52.8% n=36 -0.6  -0.72
  nfl   fwd  mny_gave_back  total          63.1% n=160 +20.8      59.6% n=208 +13.5   0.68
  nfl   fit  deep_series    moneyline      43.6% n=218 -23.0       48.8% n=43 -14.7  -0.63
  nfl   fwd  line_reversed  moneyline      40.8% n=336 -12.1      37.5% n=112 -26.6   0.61
  cbb   fit  lim_slashed    moneyline        41.5% n=41 -8.5      46.1% n=2220 -0.8  -0.59
  cbb   fwd  line_ineff     spread         50.5% n=1411 -3.8      51.5% n=3019 -2.1  -0.58
  nfl   fwd  mny_gave_back  moneyline       41.7% n=156 -2.2      39.0% n=292 -22.9   0.54
  nfl   fit  line_ineff     total            53.4% n=58 +1.6       49.3% n=144 -5.7   0.53
  cbb   fit  line_reversed  spread          51.0% n=241 -4.0      49.5% n=2865 -5.9   0.45
  cbb   fwd  line_ineff     moneyline      45.6% n=2016 -4.1      44.9% n=2095 -4.6   0.43
  nfl   fwd  key_crossed    spread         43.0% n=135 -17.8      45.1% n=246 -12.9  -0.41
  cbb   fwd  lim_slashed    spread          49.6% n=139 -5.1      51.2% n=4291 -2.5  -0.37
  nfl   fit  mny_gave_back  spread          44.4% n=72 -15.4      41.8% n=141 -21.4   0.36
  cbb   fwd  mny_gave_back  spread         51.5% n=1326 -2.1      51.0% n=3104 -2.8   0.29
  nfl   fit  deep_series    total           50.8% n=177 -2.8        48.0% n=25 -8.8   0.27
  cbb   fit  mny_crossed    moneyline      46.1% n=1493 -1.3       45.7% n=768 -0.4   0.20
  nfl   fwd  line_ineff     tt_home          48.5% n=33 -8.3        50.0% n=46 -7.0  -0.13
  nfl   fwd  mny_crossed    moneyline        39.4% n=66 -1.5      40.1% n=382 -18.1  -0.10

  FIT is a hypothesis, FORWARD is evidence. A feature that only appears in FIT
  rows has not been tested; one that holds in both, and across sports, is the
  project's own standard for believing anything.

  15 at |z|>=2.0 against ~2.9 expected. Above chance — worth a look.
  ROI is the currency, not hit rate: money_level hit 73.4% and lost 14.87 units.

## 4. HOLDOUT AND FORWARD SAMPLE

  cbb: holdout from 2026-11-21 (28d ago)
         699 fit games, 1067 forward games

  nfl: holdout from 2026-11-21 (28d ago)
         43 fit games, 58 forward games
         forward sample is 58 games. Nothing measured forward can
         distinguish a 55% signal from a 50% one yet. Do not promote on it.

------------------------------------------------------------------------------
The standing rule: search the project docs before investigating anything here.
An hour went on a question already answered 0-for-17 in propwatch-line-value-state.
------------------------------------------------------------------------------
```
