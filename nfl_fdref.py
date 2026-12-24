"""FanDuel LINE reference for NFL from FanDuel's own lobby, spliced into the Action
Network series wherever AN's FanDuel (book 69) line has frozen.

WHY (2026-12-13). Action Network's NFL book-69 rows kept arriving after 2026-12-11T00:02Z
but their LINE and PRICE never changed again -- every one of 16 upcoming-game series
froze in the same hour, while the ticket/money split in the same rows kept updating
(last split change 2026-12-13T21Z). Nothing errored. Found by comparing against
FanDuel's own lobby on 12-13: PIT@JAX AN 39.5 vs lobby 37.5, BUF@GB 49.5 vs 51.5,
NYG@SEA -7.5 vs -9.5. Every card number, every follow_move / rlm / rlm_quiet call and
every closing line since then was read off a frozen line. This is the NFL half of the
CBB defect that cbb/fdref.py fixed on 12-12.

The fix keeps AN's SPLIT (it is live) and takes the LINE and PRICE from the lobby the
props collector polls every cycle (props/<day>/<ts>.jsonl.gz, main-market rows).

Splice rule: for each AN row at time t, if a lobby quote for that exact market and side
exists within LOBBY_TOL_MIN before t, the row's line and price become the lobby's. This
is applied to EVERY row, not just after the freeze: validate() measures agreement on
the pre-freeze window so the substitution is checked, not assumed.
"""
import bisect, collections, datetime as dt, glob, gzip, json, os

LOBBY_TOL_MIN = 90
# Splice only from the freeze on: before it AN book 69 was live (lines agree with the
# lobby 86% exactly, the rest timing), and rewriting it would move graded history.
FREEZE_FROM = "2026-12-11T0000Z"
MAIN_MT = {"MATCH_HANDICAP_(2-WAY)": "spread", "TOTAL_POINTS_(OVER/UNDER)": "total",
           "MONEY_LINE": "moneyline"}


def _ts(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H%MZ").replace(tzinfo=dt.timezone.utc)


def load_lobby(root, days=None, since=None):
    """{(game, mkt, side_label): [(t, value, odds)]}, side_label = team name, 'over', 'under'.

    since="YYYY-MM-DD" keeps every day from that date on. The grader MUST use it: it
    used days=10, so on 2026-12-23 the 12-13 lobby files aged out and every graded
    12-13/12-14 game silently reverted to Action Network's FROZEN line (KC@CIN close
    49.5 -> 47.5, ATL@CLE's follow_move total flipped sides), moving forward records
    with no new games -- follow_move total 36-17 -> 31-18."""
    out = collections.defaultdict(list)
    dirs = sorted(glob.glob(os.path.join(root, "props", "*")))
    if since:
        dirs = [d for d in dirs if os.path.basename(d) >= since]
    if days:
        dirs = dirs[-days:]
    for d in dirs:
        for f in sorted(glob.glob(os.path.join(d, "*.jsonl.gz"))):
            t = os.path.basename(f)[:16]
            try:
                fh = gzip.open(f, "rt")
                for line in fh:
                    r = json.loads(line)
                    mk = MAIN_MT.get(r.get("mt"))
                    if not mk or r.get("s") != "ACTIVE":
                        continue
                    side = r.get("r") or ""
                    if mk == "total":
                        side = side.lower()
                    val = r.get("o") if mk == "moneyline" else r.get("h")
                    out[(r.get("g"), mk, side)].append((t, val, r.get("o")))
            except Exception:
                continue
    for v in out.values():
        v.sort()
    return out


def _side_label(game, mkt, side):
    if mkt == "total":
        return side
    away, _, home = game.partition(" @ ")
    return home if side == "home" else away if side == "away" else None


def lookup(lobby, game, mkt, side, t):
    """Latest lobby (value, odds) at or before t within tolerance, else None."""
    lab = _side_label(game, mkt, side)
    seq = lobby.get((game, mkt, lab))
    if not seq:
        return None
    i = bisect.bisect_right([x[0] for x in seq], t) - 1
    if i < 0:
        return None
    lt, v, o = seq[i]
    if (_ts(t) - _ts(lt)).total_seconds() > LOBBY_TOL_MIN * 60 or v is None:
        return None
    return v, o


def splice(ser, games, lobby):
    """ser: (gid, mkt, side) -> [(t, v, o, tx, mn, nb)]. Rewrites v and o from the lobby.
    Returns counts so the caller can print coverage (rule 4: an empty splice is a bug)."""
    n = hit = changed = 0
    for (gid, mkt, side), rows in ser.items():
        g = games.get(gid)
        if not g or mkt not in ("spread", "total", "moneyline"):
            continue
        for i, r in enumerate(rows):
            if r[0] < FREEZE_FROM:
                continue
            n += 1
            lb = lookup(lobby, g["game"], mkt, side, r[0])
            if not lb:
                continue
            hit += 1
            if (lb[0], lb[1]) != (r[1], r[2]):
                changed += 1
            rows[i] = (r[0], lb[0], lb[1]) + tuple(r[3:])
    return {"rows": n, "lobby_hits": hit, "changed": changed}


def validate(ser, games, lobby, before="2026-12-11T0000Z"):
    """Agreement between AN book-69 and the lobby BEFORE the freeze, per market."""
    agree = collections.Counter(); tot = collections.Counter()
    for (gid, mkt, side), rows in ser.items():
        g = games.get(gid)
        if not g or mkt not in ("spread", "total", "moneyline"):
            continue
        for r in rows:
            if r[0] >= before:
                continue
            lb = lookup(lobby, g["game"], mkt, side, r[0])
            if not lb:
                continue
            tot[mkt] += 1
            agree[mkt] += int(lb[0] == r[1])
    return {m: (agree[m], tot[m]) for m in tot}
