#!/usr/bin/env python3
"""Fade-side price board for the scheduled line watch.

WHY THIS FILE EXISTS. Through run 20 this table was rebuilt by hand in a session
script every single run, and it has now been got WRONG TWICE in the same place:

  * run 4  -- a pairing bug.
  * run 20 -- the same bug in the spread leg. A ladder keyed on a single `points`
    value never pairs Browns -6 with Raiders +6, so FOUR spreads dropped out of
    the board silently (rule 4: an empty filter is evidence about the filter
    first), and where a near-pick'em ladder happened to carry both sides at the
    same SIGNED value it paired two different rungs -- printing a NEGATIVE
    overround of -2.67% and a fake +3.22% EV, which would have been the largest
    positive retail rung in the project's history (rule 5).

The fix is structural, not careful: a Pinnacle spread/total ROW already carries
both sides at opposite points inside `prices`, so the ROW is the pair. Nothing
is keyed on a handicap value and nothing can silently drop.

Three guards print unconditionally, pass or fail:

  overround    -- Pinnacle's vig on every ladder used. Nineteen runs of history
                  put this at +2.4% to +4.1%. A NEGATIVE value means the pair is
                  wrong; that is how run 20's bug was caught.
  coverage     -- markets in, markets priced, markets dropped AND WHY (rule 4).
  composition  -- spreads vs totals, so no pooled figure is ever quoted (rule 3).

Standing reads this file does NOT make, and must not be read as making:
  * price is INFORMATION, never a filter. Price gating is CLOSED with evidence.
  * a better NUMBER than Pinnacle is not an edge (defect 11 category 7).
  * the laggard-book category (defect 23 cat 1) is FALSIFIED and RETIRED, and
    the per-book latency correction is still unwritten -- so no EV figure here
    may be quoted as an edge.
  * bk30 (frozen opener) and bk15 (AN consensus row, not a book) are excluded.
"""
import collections
import glob
import gzip
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
# defect 15: bk30 is the frozen opener. bk15 is AN's CONSENSUS row, not a sportsbook
# (2026-12-11 outside research, re-verified 2026-12-18 by bookaudit.py over 3,240
# snapshots: it sits strictly outside the field of the other books in 0.03% of cells,
# against 2.4-10.5% for the five real books -- a median is pinned between its inputs).
# price_board takes the MAX EV across books, so with bk15 in, the top rung of this
# board can be a price that exists at no sportsbook. Both are derived rows; neither is
# a place a bet can be made.
EXCLUDE_BOOKS = {"30", "15"}


def load_gz(p):
    try:
        return json.load(gzip.open(p, "rt"))
    except Exception:
        return None


def newest(pattern):
    fs = sorted(glob.glob(os.path.join(ROOT, pattern)))
    return fs[-1] if fs else None


def am_to_prob(odds):
    """American price -> implied probability."""
    if odds is None:
        return None
    o = float(odds)
    if o >= 100:
        return 100.0 / (o + 100.0)
    if o <= -100:
        return -o / (-o + 100.0)
    return None                  # -99..99 is not a valid American price


def pin_ladders():
    """Every Pinnacle period-0 spread/total ROW, main and alternate.

    Returns {(away, home, type, side_key): {points: (own_price, opp_price, limit,
    is_alt)}} -- built from the row, so the two sides of a pair can never be
    mismatched. side_key is 'over'/'under' for totals and the TEAM NAME for
    spreads, never a home/away label.
    """
    mf, pf = newest("raw/pin_matchups/*/*.json.gz"), newest("raw/pin_prices/*/*.json.gz")
    if not mf or not pf:
        return {}, None
    mm = {}
    for m in (load_gz(mf) or []):
        if m.get("parentId") is not None:
            continue
        p = m.get("participants") or []
        if len(p) != 2:
            continue
        d = {x.get("alignment"): x.get("name") for x in p}
        if len(d) == 2:
            mm[m["id"]] = (d.get("away"), d.get("home"))
    out = collections.defaultdict(dict)
    for r in (load_gz(pf) or []):
        mid = r.get("matchupId")
        if mid not in mm or r.get("period") != 0 or r.get("type") not in ("total", "spread"):
            continue
        away, home = mm[mid]
        prices = r.get("prices") or []
        if len(prices) != 2:
            continue
        lim = max([x.get("amount", 0) for x in (r.get("limits") or [])], default=0)
        alt = bool(r.get("isAlternate"))
        for i, p in enumerate(prices):
            opp = prices[1 - i]
            des = p.get("designation")
            k2 = des if r["type"] == "total" else ({"away": away, "home": home}).get(des)
            if k2 is None or p.get("points") is None:
                continue
            out[(away, home, r["type"], k2)][float(p["points"])] = (
                p.get("price"), opp.get("price"), lim, alt)
    return out, os.path.basename(pf).replace(".json.gz", "")


def book_board():
    """Current retail prices from the newest Action Network snapshot.

    {(away_abbr, home_abbr, type, side_key): {book_id: (points, odds)}}
    """
    af = newest("raw/actionnet/*/*.json.gz")
    if not af:
        return {}, {}, None
    j = load_gz(af) or {}
    out = collections.defaultdict(dict)
    full = {}
    for g in j.get("games", []):
        tm, nm = {}, {}
        for t in (g.get("teams") or []):
            tm[t.get("id")] = t.get("abbr")
            nm[t.get("abbr")] = t.get("full_name") or t.get("display_name")
        a, h = tm.get(g.get("away_team_id")), tm.get(g.get("home_team_id"))
        if not a or not h:
            continue
        full.update(nm)
        for bid, bm in (g.get("markets") or {}).items():
            if bid in EXCLUDE_BOOKS:
                continue
            for mk in ("spread", "total"):
                for x in ((bm.get("event") or {}).get(mk) or []):
                    if x.get("is_alt_market") or x.get("is_live"):
                        continue
                    if x.get("value") is None or x.get("odds") is None:
                        continue
                    sd = x.get("side")
                    k2 = sd if mk == "total" else (h if sd == "home" else a)
                    out[(a, h, mk, k2)][bid] = (float(x["value"]), x["odds"])
    return out, full, os.path.basename(af).replace(".json.gz", "")


def price_board(markets):
    """markets: [(away_abbr, home_abbr, type, fade_side_key)].

    Returns (rows, guards). Every rung is priced against Pinnacle's no-vig fair
    at the IDENTICAL rung (defect 21), via the alternate ladder where the main
    does not sit there (run 44's method).
    """
    pin, pin_ts = pin_ladders()
    books, full, an_ts = book_board()
    # map abbr -> pinnacle full name by matching the (away, home) pair
    rows, dropped, overrounds = [], [], []
    for (a, h, mk, side) in markets:
        bk = books.get((a, h, mk, side)) or {}
        if not bk:
            dropped.append((a, h, mk, side, "no retail rows in newest AN snapshot"))
            continue
        fa, fh = full.get(a), full.get(h)
        pside = side if mk == "total" else ({a: fa, h: fh}).get(side, side)
        lad = pin.get((fa, fh, mk, pside))
        if not lad:
            dropped.append((a, h, mk, side,
                            f"no Pinnacle period-0 ladder for {pside!r} "
                            f"(takedown, or name join {fa!r}/{fh!r})"))
            continue
        best = None
        for bid, (pts, odds) in sorted(bk.items()):
            rung = lad.get(pts)
            if rung is None:
                continue
            own, opp, lim, alt = rung
            po, pp = am_to_prob(own), am_to_prob(opp)
            bo = am_to_prob(odds)
            if po is None or pp is None or bo is None:
                continue
            ovr = po + pp - 1.0
            overrounds.append((a, h, mk, side, pts, ovr))
            fair = po / (po + pp)
            ev = (fair / bo - 1.0) * 100.0
            cand = (ev, bid, pts, odds, fair, lim, alt, ovr)
            if best is None or ev > best[0]:
                best = cand
        if best is None:
            dropped.append((a, h, mk, side, "no retail rung sits on any Pinnacle rung"))
            continue
        rows.append((a, h, mk, side) + best)
    rows.sort(key=lambda r: -r[4])
    guards = {
        "pin_snapshot": pin_ts, "an_snapshot": an_ts,
        "n_rungs": len(overrounds),
        "overround_min": min((o[-1] for o in overrounds), default=None),
        "overround_max": max((o[-1] for o in overrounds), default=None),
        "negative_overround": [o for o in overrounds if o[-1] < 0],
        "in": len(markets), "priced": len(rows), "dropped": dropped,
        "spreads": sum(1 for r in rows if r[2] == "spread"),
        "totals": sum(1 for r in rows if r[2] == "total"),
    }
    return rows, guards


def report(markets):
    rows, g = price_board(markets)
    print("=" * 84)
    print(f"FADE-SIDE PRICE BOARD   pin {g['pin_snapshot']}   an {g['an_snapshot']}")
    print("=" * 84)
    print(f"{'game':<12}{'mkt':<8}{'fade side':<22}{'book':<7}{'price':>7}"
          f"{'pin fair':>10}{'EV%':>8}  rung")
    for (a, h, mk, side, ev, bid, pts, odds, fair, lim, alt, ovr) in rows:
        tag = "ALT" if alt else "main"
        print(f"{a+'@'+h:<12}{mk:<8}{(str(side)+' '+str(pts)):<22}bk{bid:<5}"
              f"{odds:>7}{fair*100:>9.2f}%{ev:>8.2f}  {tag} ${lim:,}")
    print("-" * 84)
    print("GUARDS (print pass or fail -- rules 2, 3 and 4 run mechanically here)")
    if g["overround_min"] is None:
        print("  overround    : NO RUNGS PRICED -- investigate the filter, not the market")
    else:
        print(f"  overround    : {g['overround_min']*100:+.2f}% to {g['overround_max']*100:+.2f}% "
              f"on n={g['n_rungs']} pairs   (19 runs of history: +2.4% to +4.1%)")
        if g["negative_overround"]:
            print(f"  ** {len(g['negative_overround'])} NEGATIVE OVERROUND PAIRS -- THE PAIRING IS "
                  f"WRONG. Every EV above is void (rule 5). **")
        else:
            print("  overround    : no negative pair, so the row-level pairing held")
    print(f"  coverage     : {g['in']} markets in, {g['priced']} priced, {len(g['dropped'])} dropped")
    for d in g["dropped"]:
        print(f"                 DROPPED {d[0]}@{d[1]} {d[2]} {d[3]}: {d[4]}")
    print(f"  composition  : {g['spreads']} spreads, {g['totals']} totals -- "
          f"every rung quoted against its own Pinnacle pair, no pooled figure")
    print("-" * 84)
    print("Price is INFORMATION, not a filter (price gating is CLOSED). A better NUMBER")
    print("than Pinnacle is not an edge (defect 11 cat 7). The laggard-book category is")
    print("RETIRED (defect 23 cat 1) and the per-book latency correction is UNWRITTEN, so")
    print("no EV figure here may be quoted as an edge. bk30 excluded (defect 15).")
    return rows, g


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        report([tuple(m.split(":")) for m in sys.argv[1:]])
    else:
        print(__doc__)
