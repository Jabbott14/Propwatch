"""
bookaudit.py -- is an Action Network book id a TRADED book or a DERIVED row?

Written 2026-12-18 for register q_bk49. Outside research has now surveyed four
independent sources that read this same feed (two on 12-11, two on 12-18) and
NONE of them names id 49, while all of them agree on 15 = Action Network's
CONSENSUS row, 30 = the opener, 68 = DraftKings NJ, 69 = FanDuel NJ,
71 = BetRivers NJ, 75 = BetMGM NJ (plus 79 = bet365 NJ, 123 = Caesars NJ,
2725 = Hard Rock FL, 4727 = Kalshi, 4795 = Polymarket, which we do not collect).
49 is not in any published catalogue found, so it is settled from BEHAVIOUR,
which is what register q_bk49's `next` field already specified:

    "a traded book posts a number no other book has sometimes; a derived row
     essentially never does."

That is a deterministic computation, so it lives here and not in a session.

Three measures per id, over every (game, market, side, snapshot) cell that has
at least three books present:

  ALONE    the id posts a value NO other book posts at that cell. A real trader
           disagrees with everyone sometimes. A median of the field cannot:
           it is pinned between the books it is computed from.
  OUTSIDE  the id's value is strictly outside [min, max] of the other books.
           Stricter than ALONE and the measure the 2026-12-11 work used.
  SPLITS   how often its bet_info (tickets %, money %) equals FanDuel's.
           bk15's was identical in 98.0% of cells, which is what proved it
           derived rather than a second source of splits.

Run: python3 bookaudit.py
"""
import collections
import glob
import gzip
import json

NAMES = {'15': 'consensus(15)', '30': 'opener(30)', '49': 'b49', '68': 'DraftKings',
         '69': 'FanDuel', '71': 'BetRivers', '75': 'BetMGM'}

val = collections.defaultdict(dict)   # cell -> {bid: value}
spl = collections.defaultdict(dict)   # cell -> {bid: (tickets, money)}

for f in sorted(glob.glob('raw/actionnet/*/*.json.gz')):
    ts = f.split('/')[-1].replace('.json.gz', '')
    try:
        js = json.load(gzip.open(f, 'rt'))
    except Exception:
        continue
    for g in (js.get('games') or []):
        for bid, m in (g.get('markets') or {}).items():
            ev = m.get('event') or {}
            for mk in ('spread', 'total'):
                for x in (ev.get(mk) or []):
                    if x.get('is_alt_market') or x.get('is_live') or x.get('value') is None:
                        continue
                    k = (g.get('id'), mk, x.get('side'), ts)
                    val[k][bid] = x['value']
                    bi = x.get('bet_info') or {}
                    t = (bi.get('tickets') or {}).get('percent')
                    mn = (bi.get('money') or {}).get('percent')
                    if t is not None or mn is not None:
                        spl[k][bid] = (t, mn)

present = collections.Counter()
alone = collections.Counter()
outside = collections.Counter()
for k, d in val.items():
    if len(d) < 3:
        continue
    for b, v in d.items():
        present[b] += 1
        others = [w for ob, w in d.items() if ob != b]
        if all(abs(v - w) > 1e-9 for w in others):
            alone[b] += 1
        if v > max(others) + 1e-9 or v < min(others) - 1e-9:
            outside[b] += 1

fd_both = collections.Counter()
fd_same = collections.Counter()
for k, d in spl.items():
    if '69' not in d:
        continue
    for b, s in d.items():
        if b == '69':
            continue
        fd_both[b] += 1
        if s == d['69']:
            fd_same[b] += 1

print(f'cells with >=3 books: {sum(1 for d in val.values() if len(d) >= 3):,}'
      f'   snapshots: {len({k[3] for k in val}):,}')
print()
print(f'{"book":16} {"cells":>9} {"ALONE":>8} {"OUTSIDE":>9}   {"splits==FanDuel":>16}')
for b in sorted(present, key=lambda x: -present[x]):
    s = f'{fd_same[b]/fd_both[b]*100:.1f}% of {fd_both[b]:,}' if fd_both[b] else '-'
    print(f'{NAMES.get(b, b):16} {present[b]:>9,} {alone[b]/present[b]*100:>7.2f}% '
          f'{outside[b]/present[b]*100:>8.2f}%   {s:>16}')
print()
print('READ: ALONE near zero = the id cannot disagree with the field = derived.')
print('A traded book disagrees with everyone some of the time.')
