"""FanDuel reference series for CBB games Action Network no longer prices with FanDuel.

WHY THIS EXISTS (2026-12-12). Action Network stopped carrying FanDuel (book 69) in its
college basketball feed after 2026-12-11T04:57Z; the NFL feed still has it. Every CBB
signal is defined on FanDuel's line plus the public ticket/money split, so from that
moment the grader found ZERO upcoming games and the board went blank without an error.
Dec 11 and Dec 12 produced no CBB board and no forward record.

The two halves of the reference still exist separately:

* the LINE -- the collector polls FanDuel's own NJ lobby every cycle (cbb/props/,
  MAIN_MT rows). Measured on 2026-12-01..10 against AN's book-69 rows, see validate().
* the SPLIT -- every AN book row carries the same bet_info. Before the drop, book 15
  (AN's consensus row) had tickets/money identical to book 69's in 98.0% of cells.
  The collector only kept bet_info for book 69 until 2026-12-12, so for Dec 11-12 the
  split series is LOST except one raw payload per day; it cannot be backfilled.

What is NOT a substitute: book 15's LINE. It equals FanDuel's only 79.5% of the time
on spreads and 68.8% on totals (7,055 / 7,153 paired cells, 2026-12-0x). It is a median
of the other books, a number nobody can bet. Never use it as the line.

synth() builds the same tuple series the grader reads for book 69,
(t, value, odds, tickets%, money%, num_bets), for any AN game with no book-69 rows.
"""
import bisect, collections, datetime as dt, glob, gzip, json, os

CONS = "15"
MAIN = {"MATCH_HANDICAP_(2-WAY)": "spread", "TOTAL_POINTS_(OVER/UNDER)": "total",
        "MONEY_LINE": "moneyline"}
TIP_TOL_MIN = 90


def _iso(s):
    """'2026-12-12T23:00:00.000Z' or '2026-12-12T2300Z' -> naive UTC datetime."""
    s = s.replace("Z", "")
    if len(s) >= 15 and s[13] != ":" and "T" in s and ":" not in s:   # 2026-12-12T2300
        return dt.datetime.strptime(s[:15], "%Y-%m-%dT%H%M")
    return dt.datetime.strptime(s[:16], "%Y-%m-%dT%H:%M")


def load_fd(cbb_dir, days):
    """FanDuel lobby main lines -> ({(e, mkt, runner): [(t, h, o)]}, {e: (away, home, kick)}).

    Delta files only record changes; hourly keyframes ('-k') restate every live market,
    so a market missing from a keyframe is recorded as pulled (h=None)."""
    ser = collections.defaultdict(list)
    meta = {}
    for d in sorted(days):
        files = sorted(glob.glob(os.path.join(cbb_dir, "props", d, "*.jsonl.gz")))
        for f in files:
            kf = f.endswith("-k.jsonl.gz")
            seen_here = set()
            try:
                lines = gzip.open(f, "rt").read().splitlines()
            except Exception:
                continue
            t = None
            for ln in lines:
                r = json.loads(ln)
                m = MAIN.get(r.get("mt"))
                if not m or "(W)" in (r.get("g") or "") or " @ " not in (r.get("g") or ""):
                    continue
                t = r["t"]
                key = (str(r["e"]), m, r.get("r"))
                if key in seen_here:            # second handicap for one runner: keep first
                    continue
                seen_here.add(key)
                if r.get("s") not in (None, "ACTIVE"):
                    ser[key].append((t, None, None)); continue
                ser[key].append((t, r.get("h"), r.get("o")))
                a, h = r["g"].split(" @ ", 1)
                meta[str(r["e"])] = (a, h, r.get("k"))
            if kf and t:
                for key, s in ser.items():
                    if key not in seen_here and s and s[-1][0] < t and s[-1][1:] != (None, None) \
                            and _iso(meta.get(key[0], ("", "", t))[2] or t) > _iso(t):
                        s.append((t, None, None))
    for s in ser.values():
        s.sort(key=lambda x: x[0])
    return ser, meta


GENERIC = {"state", "university", "college", "saint", "st", "the", "of", "north", "south",
           "east", "west", "northern", "southern", "eastern", "western", "central", "a",
           "and", "at", "mt", "mount", "ut", "nw", "se", "sw", "ne", "nc"}


def _toks(s):
    out, cur = [], ""
    for ch in (s or "").lower().replace("'", ""):
        if ch.isalnum(): cur += ch
        elif cur: out.append(cur); cur = ""
    if cur: out.append(cur)
    return out


def side_score(an, fd, name_match):
    """3 = the grader's own name_match, or AN's name starts with FanDuel's (>=3 chars:
    'BYU' / 'BYU Cougars', which name_match's 4-char floor rejects). 2 = a distinctive
    word in common ('Nebraska Omaha' / 'Omaha Mavericks', 'Citadel' / 'The Citadel').
    1 = same first letter. 0 = nothing."""
    if name_match(an, fd): return 3
    a, f = "".join(_toks(an)), "".join(_toks(fd))
    if len(f) >= 3 and a.startswith(f): return 3
    A = {t for t in _toks(an) if t not in GENERIC and len(t) >= 4}
    F = {t for t in _toks(fd) if t not in GENERIC and len(t) >= 4}
    if A & F: return 2
    return 1 if a[:1] == f[:1] else 0


def match(game, fdmeta, name_match):
    """AN game {away_name, home_name, tip} -> (fd event id, swapped) or None.

    Kickoff within TIP_TOL_MIN, then both sides scored. Accept only when both sides
    score >= 2, or one side is exact (3) and the other at least shares its first letter
    -- AND that candidate is the unique best. Validated against AN's own book-69 games
    2026-12-04..10 (see validate notes in the module docstring)."""
    a, h = game.get("away_name"), game.get("home_name")
    if not a or not h:
        return None
    tip = _iso(game["tip"])
    cands = []
    for e, (fa, fh, k) in fdmeta.items():
        if not k or abs((_iso(k) - tip).total_seconds()) > TIP_TOL_MIN * 60:
            continue
        for sw, (x, y) in ((False, (fa, fh)), (True, (fh, fa))):
            sa, sh = side_score(a, x, name_match), side_score(h, y, name_match)
            if min(sa, sh) >= 2 or (max(sa, sh) == 3 and min(sa, sh) >= 1):
                cands.append((sa + sh, e, sw))
    if not cands:
        return None
    cands.sort(reverse=True)
    if len(cands) > 1 and cands[1][0] == cands[0][0]:
        return None
    return cands[0][1], cands[0][2]


def _side(mkt, runner, fa, fh, swapped):
    if mkt == "total":
        return (runner or "").lower() if runner in ("Over", "Under") else None
    s = "away" if runner == fa else "home" if runner == fh else None
    if s and swapped:
        s = "home" if s == "away" else "away"
    return s


def synth(gid, game, fd_e, swapped, fdser, fdmeta, cons):
    """-> {(gid, mkt, side): [(t, val, o, tx, mn, nb)]} on the union of change times."""
    fa, fh, _ = fdmeta[fd_e]
    out = {}
    for (e, mkt, runner), lines in fdser.items():
        if e != fd_e:
            continue
        sd = _side(mkt, runner, fa, fh, swapped)
        if not sd:
            continue
        sp = cons.get((gid, mkt, sd), [])
        times = sorted({x[0] for x in lines} | {x[0] for x in sp})
        lt = [x[0] for x in lines]; st = [x[0] for x in sp]
        s = []
        for t in times:
            i = bisect.bisect_right(lt, t) - 1
            j = bisect.bisect_right(st, t) - 1
            if i < 0 or j < 0:
                continue
            _, hcap, o = lines[i]
            if o is None:
                continue
            _, tx, mn, nb = sp[j]
            val = o if mkt == "moneyline" else hcap
            if val is None:
                continue
            s.append((t, val, o, tx, mn, nb))
        if s:
            out[(gid, mkt, sd)] = s
    return out
