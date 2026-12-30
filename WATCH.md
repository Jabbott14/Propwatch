# Propwatch watch

Generated 2026-12-30T06:25Z by `watch.py`.

```
====================================================================================
PROPWATCH WATCH   2026-12-30T06:25Z
====================================================================================

## BROKEN — the number moved AGAINST heavy public money  (2)
   the setup. Only visible because the prior state was recorded.

   DET@CHI    spread  DET    public  79%/ 80% (entry 75%/85%)  3.5 (-104) -> 4.5 (+100) [held 10/15s, line 13/15s]  =  -3.7pp (line -2.8 price -1.0)  Pin 4.5 $20,000  books 5.5  4,387 bets  2027-01-03 21:25Z   <-- FanDuel alone at its number
   PHI@SF     total   under  public  61%/ 66% (entry 67%/69%)  39.5 (-105) -> 40.5 (-110) [held 9/15s, line 9/15s]  =  -1.6pp (line -2.8 price +1.2)  Pin 41 $3,000  books 39.5/40.5  2,711 bets  2027-01-03 21:25Z

## LOADED — one-way money, number still on its opener  (7)
   nothing has happened yet. Where to look, not what to bet.

   KC@LAC     spread  KC     public  80%/ 83% (entry 78%/82%)  -7 (-112) -> -7.5 (-105) [held 13/15s, line 13/15s]  =  -0.2pp (line +1.4 price -1.6)  Pin -7 $20,000  books -7.5  6,724 bets  2027-01-03 01:00Z
   LV@ARI     total   under  public  78%/ 72% (entry 78%/74%)  46.5 (-112) -> 46.5 (-112) [held 15/15s, line 15/15s]  =  +0.0pp (line +0.0 price +0.0)  Pin 46.5 $3,000  books 46.5  2,241 bets  2027-01-03 21:05Z
   IND@CLE    spread  CLE    public  72%/ 73% (entry 69%/70%)  -4.5 (-116) -> -4.5 (-116) [held 15/15s, line 15/15s]  =  +0.0pp (line +0.0 price +0.0)  Pin -4.5 $20,000  books -5.5/-4.5  4,543 bets  2027-01-03 18:00Z
   LA@TB      spread  LA     public  72%/ 78% (entry 71%/75%)  -3.5 (-115) -> -3.5 (-115) [held 15/15s, line 15/15s]  =  +0.0pp (line +0.0 price +0.0)  Pin -3.5 $20,000  books -4.5/-4/-3.5  2,211 bets  2027-01-03 18:00Z
   BUF@MIA    spread  BUF    public  70%/ 77% (entry 72%/82%)  -17.5 (+100) -> -17.5 (+100) [held 15/15s, line 15/15s]  =  +0.0pp (line +0.0 price +0.0)  Pin -17 $10,000  books -17.5/-17  3,296 bets  2027-01-03 18:00Z
   DEN@NE     total   under  public  68%/ 75% (entry 72%/75%)  38.5 (-105) -> 38.5 (-105) [held 15/15s, line 15/15s]  =  +0.0pp (line +0.0 price +0.0)  Pin 38.5 $3,000  books 38.5  6,649 bets  2027-01-04 01:20Z
   HOU@GB     total   under  public  64%/ 71% (entry 67%/70%)  42.5 (-115) -> 42.5 (-115) [held 15/15s, line 15/15s]  =  +0.0pp (line +0.0 price +0.0)  Pin 41.5 $3,000  books 41.5/42  2,711 bets  2027-01-05 01:15Z

## FOLLOWED — the number moved WITH the public  (2)
   not a fade. Printed because these get mistaken for fades afterwards.

   LV@ARI     spread  LV     public  77%/ 83% (entry 74%/80%)  -5.5 (-110) -> -5.5 (-120) [held 13/15s, line 15/15s]  =  +2.2pp (line +0.0 price +2.2)  Pin -5.5 $10,000  books -6.5/-6  2,241 bets  2027-01-03 21:05Z
   BAL@CIN    spread  CIN    public  65%/ 71%  -8.5 (-105) -> -10.5 (-108) [held 1/15s, line 10/15s]  =  +6.2pp (line +5.5 price +0.7)  Pin ?  books -10.5  10,112 bets  2027-01-01 01:15Z

------------------------------------------------------------------------------------
Movement is in PROBABILITY POINTS with the price included, not line points: a
half point of spread is ~1.4pp and 20 cents of juice is ~4.5pp, so a line move
paired with worse juice can be a move against you. Threshold |pp| >= 1.0.
Public = >=65% of BOTH tickets and money AT THE ENTRY SNAPSHOT, carried
forward; the current split prints first and the entry split in brackets when
they differ, so a market whose money has left stays on the board instead of
deleting itself. [held N/Ms, line L/Ms] is how many of the M snapshots we hold
for this market the current FanDuel number AND price (N), and the number ALONE
with the price ignored (L), have survived -- counts, NOT a
duration: the collector ran at ~60 min up to 2026-11-25T1300Z and ~10 min
after it, so 6 prints before that change is an hour and 6 after it is ten
minutes. M is also the same for every market in a week that entered the feed
together, so "open" is the earliest value we hold, never a week opener.
L at or near M with a non-zero line leg means the HANDICAP has not moved in the
whole window and whatever put this market on the board today is the price leg or
the public split crossing the threshold, not a market event. Runs 7 and 8 each
lost their only new crossing to exactly that, in opposite legs.
Pinnacle read from the current
snapshot, main lines only (isAlternate false), sides matched by team not by
home/away label. Movement measured from the earliest snapshot held, so a number
that opened before our first snapshot shows less movement than it really had.
------------------------------------------------------------------------------------

## PINNACLE VERIFICATION of each BROKEN item
   Computed here rather than by hand in a session. For each BROKEN market: the
   Pinnacle path across every snapshot held, its extreme, how far it has come
   back, and the limit. A retrace means the move is spent and you would be
   buying the wrong end of it. No rows matched is evidence about the JOIN first.

   DET@CHI    spread  bet CHI   (public on DET)  2 changes over 2026-12-29T1621Z -> 2026-12-29T2122Z; path -4.5 -> -4.5; extreme -4.5; now -4.5; limit $20,000; Pinnacle has NOT moved toward this side
   PHI@SF     total   bet over  (public on under)  17 changes over 2026-12-28T0117Z -> 2026-12-29T1921Z; path ... 42.5 -> 42 -> 42 -> 42 -> 41 -> 41 -> 41 -> 41; extreme 45.5; now 41; limit $3,000; RETRACED 4.5 off the extreme — a round trip is a finished move

------------------------------------------------------------------------------------
```
