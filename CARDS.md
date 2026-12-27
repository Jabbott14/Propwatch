# Propwatch — card ledger

Maintained by `cardlog.py maintain` in `.github/workflows/cards.yml`.
Not written by a Claude session, so it cannot be stopped by a usage
limit. Every card is graded at the line and price it was LOGGED at,
never at the close.

Generated 2026-12-27T18:34Z

```

#### CBB
-- CBB — distinct plays (first entry per game/market/side; 12 re-quotes folded) --
  total                            176-159  -0.27u  ROI -0.1%  hit 52.5%  n=335
  spread                           52-52  -6.16u  ROI -5.9%  hit 50.0%  n=104
  moneyline                        47-56  +10.39u  ROI +10.1%  hit 45.6%  n=103
  A                                0-2  -2.00u  ROI -100.0%  hit 0.0%  n=2
  B                                0-1  -1.00u  ROI -100.0%  hit 0.0%  n=1
  C                                3-1  +1.74u  ROI +43.5%  hit 75.0%  n=4
  LEAN                             272-263  +5.23u  ROI +1.0%  hit 50.8%  n=535

== CBB — every logged entry, re-quotes counted each time (never pooled) ==
  total                            181-166  -2.88u  ROI -0.8%  hit 52.2%  n=347  (break-even ~52.4%)
  spread                           52-52  -6.16u  ROI -5.9%  hit 50.0%  n=104  (break-even ~52.4%)
  moneyline                        47-56  +10.39u  ROI +10.1%  hit 45.6%  n=103  (break-even ~varies by price)
-- CBB — by group --
  A                                0-2  -2.00u  ROI -100.0%  hit 0.0%  n=2
  B                                0-1  -1.00u  ROI -100.0%  hit 0.0%  n=1
  C                                3-1  +1.74u  ROI +43.5%  hit 75.0%  n=4
  LEAN                             277-270  +2.62u  ROI +0.5%  hit 50.6%  n=547

#### NFL
-- NFL — distinct plays (first entry per game/market/side; 104 re-quotes folded) --
  total                            19-19  -1.89u  ROI -5.0%  hit 50.0%  n=38
  spread                           18-16  +0.29u  ROI +0.8%  hit 52.9%  n=34
  moneyline                        14-23  +1.61u  ROI +4.3%  hit 37.8%  n=37
  half/quarter/team total          11-12  -0.85u  ROI -3.7%  hit 47.8%  n=23
  player prop                      5-7  -2.50u  ROI -20.9%  hit 41.7%  n=12
  td scorer                        9-8  +3.40u  ROI +20.0%  hit 52.9%  n=17
  CONVICTION                       9-9  -0.71u  ROI -3.9%  hit 50.0%  n=18
  LEAN                             52-62  +3.09u  ROI +2.7%  hit 45.6%  n=114
  PIN-GAP                          18-19  -4.42u  ROI -11.9%  hit 48.6%  n=37

== NFL — every logged entry, re-quotes counted each time (never pooled) ==
  total                            37-32  +1.30u  ROI +1.9%  hit 53.6%  n=69  (break-even ~52.4%)
  spread                           32-31  -1.80u  ROI -2.9%  hit 50.8%  n=63  (break-even ~52.4%)
  moneyline                        30-51  +2.58u  ROI +3.2%  hit 37.0%  n=81  (break-even ~varies by price)
  half/quarter/team total          11-12  -0.85u  ROI -3.7%  hit 47.8%  n=23  (break-even ~52.4%)
  player prop                      5-7  -2.50u  ROI -20.9%  hit 41.7%  n=12  (break-even ~52.4%)
  td scorer                        9-8  +3.40u  ROI +20.0%  hit 52.9%  n=17  (break-even ~varies by price)
-- NFL — by group --
  CONVICTION                       20-19  -0.81u  ROI -2.1%  hit 51.3%  n=39
  LEAN                             76-97  +4.89u  ROI +2.8%  hit 43.9%  n=173
  PIN-GAP                          28-25  -1.95u  ROI -3.7%  hit 52.8%  n=53

-- conditional, reported separately, not in the headline --
  conditional                      1-2  -1.05u  ROI -34.9%  hit 33.3%  n=3

open: 86
  !! STUCK: 2026-12-25-nfl-GB@CHI-prop_recv_yds-under-savion-williams kicked off 2026-12-25T18:00 and is still open
  !! STUCK: 2026-12-25-nfl-LAR@SEA-prop_pass_yds-under-sam-darnold kicked off 2026-12-26T01:15 and is still open
  !! STUCK: 2026-12-27-nfl-WAS@MIN-prop_pass_yds-under-jayden-daniels kicked off 2026-12-27T01:00 and is still open
  !! STUCK: 2026-12-27-nfl-WAS@MIN-prop_recv_yds-over-justin-jefferson kicked off 2026-12-27T01:00 and is still open
  2026-12-25T18:00  LEAN       2026-12-25-nfl-GB@CHI-prop_recv_yds-under-savion-williams Savion Williams Under 34.5 Receiving Yds (-113)
  2026-12-26T01:15  LEAN       2026-12-25-nfl-LAR@SEA-prop_pass_yds-under-sam-darnold Sam Darnold Under 227.5 Passing Yds (-113)
  2026-12-27T01:00  LEAN       2026-12-27-nfl-WAS@MIN-prop_pass_yds-under-jayden-daniels Jayden Daniels Under 187.5 Passing Yds (-113)
  2026-12-27T01:00  LEAN       2026-12-27-nfl-WAS@MIN-prop_recv_yds-over-justin-jefferson Justin Jefferson Over 78.5 Receiving Yds (-113)
  2026-12-27T18:00  PIN-GAP    2026-12-24-nfl-CLE@BAL-moneyline-home          Baltimore Ravens ML -162
  2026-12-27T18:00  PIN-GAP    2026-12-26-nfl-NE@NYJ-spread-home              New York Jets -2.5 (-120)
  2026-12-27T18:00  PIN-GAP    2026-12-27-nfl-ARI@NO-spread-home              New Orleans Saints -7 (-110)
  2026-12-27T18:00  PIN-GAP    2026-12-27-nfl-ARI@NO-spread-home-pin-gap--7_-110 New Orleans Saints -7 (-110)
  2026-12-27T18:00  PIN-GAP    2026-12-27-nfl-LAC@MIA-total-over              Over 42.5 (-108)
  2026-12-27T18:00  LEAN       2026-12-22-nfl-TB@ATL-moneyline-home           Atlanta Falcons ML +136
  2026-12-27T18:00  LEAN       2026-12-23-nfl-LAC@MIA-moneyline-home          Miami Dolphins ML +176
  2026-12-27T18:00  LEAN       2026-12-24-nfl-CAR@PIT-moneyline-home          Pittsburgh Steelers ML +130
  2026-12-27T18:00  LEAN       2026-12-24-nfl-CLE@BAL-spread-home             Baltimore Ravens -3 (-110)
  2026-12-27T18:00  LEAN       2026-12-24-nfl-LAC@MIA-moneyline-home          Miami Dolphins ML +180
  2026-12-27T18:00  LEAN       2026-12-24-nfl-NE@NYJ-moneyline-home           New York Jets ML -146
  2026-12-27T18:00  LEAN       2026-12-24-nfl-TB@ATL-moneyline-home           Atlanta Falcons ML +130
  2026-12-27T18:00  LEAN       2026-12-25-nfl-CLE@BAL-moneyline-home          Baltimore Ravens ML -158
  2026-12-27T18:00  LEAN       2026-12-26-nfl-CAR@PIT-moneyline-home          Pittsburgh Steelers ML +132
  2026-12-27T18:00  LEAN       2026-12-26-nfl-TB@ATL-moneyline-home           Atlanta Falcons ML +138
  2026-12-27T18:00  CONVICTION 2026-12-26-nfl-TB@ATL-total-under              Under 41.5 (-110)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-ARI@NO-moneyline-home           New Orleans Saints ML -405
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-ARI@NO-total-over               Over 44.5 (-105)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CAR@PIT-1h_total-under          1H Under 21.5 (-110)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-CAR@PIT-moneyline-away          Carolina Panthers ML -168
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CAR@PIT-moneyline-home          Pittsburgh Steelers ML +132
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CAR@PIT-prop_anytime_td-yes-darnell-washington Darnell Washington Anytime TD (+350)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CAR@PIT-spread-home             Pittsburgh Steelers +2.5 (+100)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CAR@PIT-spread-home             Pittsburgh Steelers +3 (-110)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-CAR@PIT-total-over              Over 42.5 (-116)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CLE@BAL-prop_anytime_td-yes-derrick-henry Derrick Henry Anytime TD (-150)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CLE@BAL-prop_recv_yds-over-zay-flowers Zay Flowers Over 68.5 Receiving Yds (-113)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-CLE@BAL-spread-away             Cleveland Browns +3 (-116)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CLE@BAL-spread-home             Baltimore Ravens -3 (-108)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CLE@BAL-spread-home-lean--3.0_-105 Baltimore Ravens -3 (-105)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-CLE@BAL-spread-home-lean--3.0_-108 Baltimore Ravens -3 (-108)
  2026-12-27T18:00  PIN-MOVE   2026-12-27-nfl-CLE@BAL-total-over              Over 42.5 (-105)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-CLE@BAL-total-over-public-42.5_-105 Over 42.5 (-105)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-LAC@MIA-1h_tt_home-over         Dolphins 1H team total Over 9.5 (-111)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-LAC@MIA-moneyline-away          Los Angeles Chargers ML -240
  2026-12-27T18:00  PIN-GAP    2026-12-27-nfl-LAC@MIA-total-over-pin-gap-42.5_-112 Over 42.5 (-112)
  2026-12-27T18:00  PIN-MOVE   2026-12-27-nfl-LAC@MIA-total-over-pin-move-42.5_-112 Over 42.5 (-112)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-LAC@MIA-total-over-public-42.5_-112 Over 42.5 (-112)
  2026-12-27T18:00  LEAN       2026-12-27-nfl-NE@NYJ-moneyline-home           New York Jets ML -146
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-NE@NYJ-spread-away              New England Patriots +2.5 (-115)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-NE@NYJ-total-over               Over 40.5 (-115)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-TB@ATL-moneyline-away           Tampa Bay Buccaneers ML -180
  2026-12-27T18:00  LEAN       2026-12-27-nfl-TB@ATL-q4_total-under           4Q Under 10.5 (-110)
  2026-12-27T18:00  PUBLIC     2026-12-27-nfl-TB@ATL-total-over               Over 40.5 (-112)
  2026-12-27T18:00  CONVICTION 2026-12-27-nfl-TB@ATL-total-under              Under 41.5 (-114)
  2026-12-27T18:00  CONVICTION 2026-12-27-nfl-TB@ATL-total-under-conviction-40.5_-105 Under 40.5 (-105)
  2026-12-27T18:00  CONVICTION 2026-12-27-nfl-TB@ATL-total-under-conviction-40.5_-108 Under 40.5 (-108)
  2026-12-27T18:00  CONVICTION 2026-12-27-nfl-TB@ATL-total-under-conviction-41.5_-114 Under 41.5 (-114)
  2026-12-27T18:00  PIN-MOVE   2026-12-27-nfl-TB@ATL-total-under-pin-move-40.5_-108 Under 40.5 (-108)
  2026-12-27T21:05  LEAN       2026-12-22-nfl-TEN@LV-moneyline-away           Tennessee Titans ML +126
  2026-12-27T21:05  LEAN       2026-12-23-nfl-TEN@LV-moneyline-away           Tennessee Titans ML +128
  2026-12-27T21:05  LEAN       2026-12-25-nfl-TEN@LV-moneyline-away           Tennessee Titans ML +130
  2026-12-27T21:05  PUBLIC     2026-12-27-nfl-TEN@LV-moneyline-home           Las Vegas Raiders ML -154
  2026-12-27T21:05  LEAN       2026-12-27-nfl-TEN@LV-prop_anytime_td-yes-brock-bowers Brock Bowers Anytime TD (-120)
  2026-12-27T21:25  CONVICTION 2026-12-22-nfl-SF@KC-total-under               Under 47.5 (-115)
  2026-12-27T21:25  CONVICTION 2026-12-23-nfl-SF@KC-total-under               Under 47.5 (-116)
  2026-12-27T21:25  LEAN       2026-12-26-nfl-SF@KC-moneyline-home            Kansas City Chiefs ML +134
  2026-12-27T21:25  LEAN       2026-12-26-nfl-SF@KC-spread-home               Kansas City Chiefs +2.5 (+100)
  2026-12-27T21:25  PUBLIC     2026-12-27-nfl-SF@KC-moneyline-away            San Francisco 49ers ML -162
  2026-12-27T21:25  LEAN       2026-12-27-nfl-SF@KC-moneyline-home            Kansas City Chiefs ML +136
  2026-12-27T21:25  LEAN       2026-12-27-nfl-SF@KC-moneyline-home-lean-136   Kansas City Chiefs ML +136
  2026-12-27T21:25  PUBLIC     2026-12-27-nfl-SF@KC-total-over                Over 47.5 (-104)
  2026-12-27T21:25  CONVICTION 2026-12-27-nfl-SF@KC-total-under               Under 47.5 (-116)
  2026-12-28T01:20  PIN-GAP    2026-12-23-nfl-JAX@DAL-total-over              Over 54.5 (-110)
  2026-12-28T01:20  PIN-GAP    2026-12-24-nfl-JAX@DAL-total-over              Over 54.5 (-115)
  2026-12-28T01:20  LEAN       2026-12-27-nfl-JAX@DAL-2h_total-over           2H Over 27.5 (-110)
  2026-12-28T01:20  PUBLIC     2026-12-27-nfl-JAX@DAL-moneyline-away          Jacksonville Jaguars ML -188
  2026-12-28T01:20  LEAN       2026-12-27-nfl-JAX@DAL-moneyline-home          Dallas Cowboys ML +162
  2026-12-28T01:20  LEAN       2026-12-27-nfl-JAX@DAL-moneyline-home-lean-158 Dallas Cowboys ML +158
  2026-12-28T01:20  LEAN       2026-12-27-nfl-JAX@DAL-moneyline-home-lean-162 Dallas Cowboys ML +162
  2026-12-28T01:20  LEAN       2026-12-27-nfl-JAX@DAL-prop_pass_yds-over-dak-prescott Dak Prescott Over 261.5 Passing Yds (-113)
  2026-12-28T01:20  LEAN       2026-12-27-nfl-JAX@DAL-total-over              Over 55.5 (-112)
  2026-12-28T01:20  PIN-MOVE   2026-12-27-nfl-JAX@DAL-total-over-pin-move-55.5_-112 Over 55.5 (-112)
  2026-12-28T01:20  PUBLIC     2026-12-27-nfl-JAX@DAL-total-over-public-55.5_-112 Over 55.5 (-112)
  2026-12-29T01:15  PIN-GAP    2026-12-22-nfl-NYG@DET-total-over              Over 49.5 (-115)
  2026-12-29T01:15  LEAN       2026-12-22-nfl-NYG@DET-moneyline-away          New York Giants ML +230
  2026-12-29T01:15  LEAN       2026-12-22-nfl-NYG@DET-spread-away             New York Giants +5.5 (-105)
  2026-12-29T01:15  LEAN       2026-12-23-nfl-NYG@DET-moneyline-away          New York Giants ML +225
  2026-12-29T01:15  PUBLIC     2026-12-27-nfl-NYG@DET-moneyline-home          Detroit Lions ML -295
  2026-12-29T01:15  LEAN       2026-12-27-nfl-NYG@DET-spread-away             New York Giants +5.5 (+100)
  2026-12-29T01:15  PIN-MOVE   2026-12-27-nfl-NYG@DET-total-over              Over 50.5 (-105)
  2026-12-29T01:15  PUBLIC     2026-12-27-nfl-NYG@DET-total-over-public-50.5_-105 Over 50.5 (-105)

Multiple comparisons: 806 graded cells with n>=30; chance alone gives ~40 at z>=1.65.
No slice here is outside that band. FIT is a hypothesis; only FORWARD is evidence.
```
