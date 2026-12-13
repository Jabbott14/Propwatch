"""Named-hypothesis tracker for NFL sides and totals.

Why this exists: the scorecard grades the signals the system already has. Nothing
tested NEW ideas -- combinations (fade the public AND sharp money), splits (is the
totals edge really an UNDER edge?), or timing (early vs close). This file is where a
new idea gets written down, frozen, and then has to earn a forward record.

Rules, so this does not become a machine for finding noise:
  * A hypothesis is a named function, added to HYPOTHESES with the date it was frozen.
  * Every game BEFORE its frozen date is DISCOVERY: the idea was written after seeing
    those results, so they are in-sample no matter how good they look.
  * Only games AFTER the frozen date are FORWARD. Only FORWARD can promote anything.
  * Graded at the logged line and price of that snapshot, by market, never pooled.
  * Changing a hypothesis's definition means a new name and a new frozen date.

Reads nfl/graded/games.json. Writes nfl/HYPOTHESES.md and nfl/graded/hypotheses.json.
"""
import json, datetime as dt, collections, sys

GAMES = "nfl/graded/games.json"
CORE = ("pin_move", "follow_move", "rlm", "rlm_quiet", "pin_rlm")
MARKETS = ("total", "spread", "moneyline")


# ------------------------------------------------------------------ helpers
def sides(market):
    return ("over", "under") if market == "total" else ("home", "away")


def other(market, s):
    a, b = sides(market)
    return b if s == a else a


def public(snap, market, thresh):
    """Side holding >= thresh % of TICKETS, or None."""
    t = snap.get("tix") or {}
    for s in sides(market):
        if (t.get(s) or 0) >= thresh:
            return s
    return None


def sharp_gap(snap, s):
    """Money % minus ticket % on side s. Positive = bigger bets than bettors."""
    m, t = snap.get("mny") or {}, snap.get("tix") or {}
    if m.get(s) is None or t.get(s) is None:
        return None
    return m[s] - t[s]


def calls(snap):
    return snap.get("calls") or {}


def core_votes(snap, s):
    return sum(1 for c in CORE if calls(snap).get(c) == s)


# ------------------------------------------------------------------ hypotheses
# Each: (name, frozen, markets, fn(snap, market) -> side or None, description)
def h_side(side):
    return lambda snap, mk: side if side in sides(mk) else None


def h_core_side(sig, side):
    return lambda snap, mk: side if calls(snap).get(sig) == side else None


def h_fade_public(th):
    def f(snap, mk):
        p = public(snap, mk, th)
        return other(mk, p) if p else None
    return f


def h_fade_public_sharp(th, gap):
    def f(snap, mk):
        p = public(snap, mk, th)
        if not p:
            return None
        s = other(mk, p)
        g = sharp_gap(snap, s)
        return s if g is not None and g >= gap else None
    return f


def h_sharp_buy(gap):
    def f(snap, mk):
        for s in sides(mk):
            g = sharp_gap(snap, s)
            if g is not None and g >= gap:
                return s
        return None
    return f


def h_sharp_buy_pin(gap):
    def f(snap, mk):
        s = h_sharp_buy(gap)(snap, mk)
        return s if s and calls(snap).get("pin_move") == s else None
    return f


def h_fade_public_pin(th):
    def f(snap, mk):
        p = public(snap, mk, th)
        if not p:
            return None
        s = other(mk, p)
        return s if calls(snap).get("pin_move") == s else None
    return f


def h_triple(th, gap):
    """Fade the public + sharp money on the other side + Pinnacle moved there."""
    def f(snap, mk):
        s = h_fade_public_sharp(th, gap)(snap, mk)
        return s if s and calls(snap).get("pin_move") == s else None
    return f


def h_consensus(k):
    def f(snap, mk):
        for s in sides(mk):
            if core_votes(snap, s) >= k and core_votes(snap, other(mk, s)) == 0:
                return s
        return None
    return f


F0 = "2026-12-13"
HYPOTHESES = [
    # Base rates -- the sanity checks every other row is read against.
    ("base_under", F0, ("total",), h_side("under"), "every under (base rate)"),
    ("base_over", F0, ("total",), h_side("over"), "every over (base rate)"),
    ("base_home", F0, ("spread", "moneyline"), h_side("home"), "every home side (base rate)"),
    # Is the totals edge an UNDER edge?
    *[(f"{c}_under", F0, ("total",), h_core_side(c, "under"), f"{c} when it says under")
      for c in CORE],
    *[(f"{c}_over", F0, ("total",), h_core_side(c, "over"), f"{c} when it says over")
      for c in CORE],
    # Fade the public.
    ("fade_public_65", F0, MARKETS, h_fade_public(65), "against a side with >=65% of tickets"),
    ("fade_public_75", F0, MARKETS, h_fade_public(75), "against a side with >=75% of tickets"),
    # Sharp buys: money % well above ticket % on one side.
    ("sharp_buy_10", F0, MARKETS, h_sharp_buy(10), "money% - tickets% >= 10 on a side"),
    ("sharp_buy_15", F0, MARKETS, h_sharp_buy(15), "money% - tickets% >= 15 on a side"),
    # Combinations.
    ("fade65+sharp10", F0, MARKETS, h_fade_public_sharp(65, 10),
     "fade >=65% public AND money-ticket gap >=10 on our side"),
    ("fade65+pin", F0, MARKETS, h_fade_public_pin(65),
     "fade >=65% public AND Pinnacle moved to our side"),
    ("sharp10+pin", F0, MARKETS, h_sharp_buy_pin(10),
     "money-ticket gap >=10 AND Pinnacle moved to that side"),
    ("fade65+sharp10+pin", F0, MARKETS, h_triple(65, 10),
     "all three: fade public, sharp money, Pinnacle moved"),
    # How many core signals agree, with none against.
    ("consensus_3", F0, MARKETS, h_consensus(3), ">=3 core signals agree, 0 against"),
    ("consensus_4", F0, MARKETS, h_consensus(4), ">=4 core signals agree, 0 against"),
]


# ------------------------------------------------------------------ grading
def american_units(odds, res):
    if res == "W":
        return odds / 100 if odds > 0 else 100 / abs(odds)
    return -1.0 if res == "L" else 0.0


def grade(game, mk, snap, side):
    try:
        a, h = (int(x) for x in str(game["final"]).split("-"))
    except Exception:
        return None
    line = (snap.get("line") or {}).get(side)
    odds = (snap.get("odds") or {}).get(side)
    if odds is None:
        return None
    if mk == "total":
        if line is None:
            return None
        d = a + h - line
        res = "P" if d == 0 else ("W" if (d > 0) == (side == "over") else "L")
    elif mk == "spread":
        if line is None:
            return None
        marg = (h - a) if side == "home" else (a - h)
        d = marg + line
        res = "P" if d == 0 else ("W" if d > 0 else "L")
    else:
        if a == h:
            res = "P"
        else:
            res = "W" if (h > a) == (side == "home") else "L"
    return res, american_units(odds, res), odds


def breakeven(odds_list):
    if not odds_list:
        return None
    imp = [(-o / (-o + 100)) if o < 0 else (100 / (o + 100)) for o in odds_list]
    return 100 * sum(imp) / len(imp)


def run():
    games = json.load(open(GAMES))
    cells = collections.defaultdict(lambda: {"W": 0, "L": 0, "P": 0, "u": 0.0, "odds": []})
    for g in games:
        if not g.get("final"):
            continue
        ko = (g.get("kickoff") or "")[:10]
        for name, frozen, mks, fn, _ in HYPOTHESES:
            half = "FORWARD" if ko >= frozen else "DISCOVERY"
            for mk in mks:
                for timing in ("close", "early"):
                    snap = (g["markets"].get(mk) or {}).get(timing)
                    if not snap:
                        continue
                    side = fn(snap, mk)
                    if not side:
                        continue
                    r = grade(g, mk, snap, side)
                    if not r:
                        continue
                    res, u, odds = r
                    c = cells[(half, timing, name, mk)]
                    c[res] += 1
                    c["u"] += u
                    c["odds"].append(odds)
    return games, cells


def fmt_rows(cells, half, timing):
    rows = []
    for (h, t, name, mk), c in cells.items():
        if h != half or t != timing:
            continue
        n = c["W"] + c["L"]
        if not n:
            continue
        hit = 100 * c["W"] / n
        be = breakeven(c["odds"])
        roi = 100 * c["u"] / (n + c["P"])
        rows.append((mk, name, c, n, hit, be, roi))
    order = {m: i for i, m in enumerate(MARKETS)}
    names = [h[0] for h in HYPOTHESES]
    rows.sort(key=lambda r: (order[r[0]], names.index(r[1])))
    return rows


def main():
    games, cells = run()
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    n_cells = len({(k[2], k[3]) for k in cells})
    out = [
        "# NFL hypotheses",
        "",
        f"Generated {now} from {len(games)} graded games. Written by `hypotheses.py`.",
        "",
        "New ideas, frozen on a date, graded at the snapshot's own line and price, by",
        "market. **DISCOVERY rows are in-sample**: the idea was written after those games",
        "were played, so a strong DISCOVERY row is a reason to watch, never to bet. Only",
        "FORWARD rows (games after the frozen date) can promote anything.",
        "",
        f"**Multiple comparisons:** {n_cells} hypothesis x market cells here, each at two",
        "timings. At z>=1.65 chance alone lights up about 1 in 20. Read accordingly.",
        "",
        "**Sanity check:** `base_under` + `base_over` must sum to the graded totals count and",
        "sit near 50% each; `base_home` near 50% on spreads. If not, the grader is wrong.",
        "",
    ]
    for half in ("FORWARD", "DISCOVERY"):
        for timing in ("close", "early"):
            rows = fmt_rows(cells, half, timing)
            out += [f"## {half} -- {timing.upper()}", ""]
            if not rows:
                out += ["_No graded games yet._", ""]
                continue
            out += ["| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |",
                    "|---|---|---|---|---|---|---|"]
            for mk, name, c, n, hit, be, roi in rows:
                out.append(f"| {mk} | {name} | {c['W']}-{c['L']}-{c['P']} | {hit:.1f} | "
                           f"{be:.1f} | {c['u']:+.2f} | {roi:+.1f} |")
            out.append("")
    out += ["## Definitions", "", "| hypothesis | frozen | markets | rule |", "|---|---|---|---|"]
    for name, frozen, mks, _, desc in HYPOTHESES:
        out.append(f"| {name} | {frozen} | {', '.join(mks)} | {desc} |")
    open("nfl/HYPOTHESES.md", "w").write("\n".join(out) + "\n")
    json.dump({"generated": now,
               "cells": [{"half": k[0], "timing": k[1], "hypothesis": k[2], "market": k[3],
                          "W": v["W"], "L": v["L"], "P": v["P"], "units": round(v["u"], 3)}
                         for k, v in sorted(cells.items())]},
              open("nfl/graded/hypotheses.json", "w"), indent=1)
    print(f"wrote nfl/HYPOTHESES.md ({len(cells)} cells)", file=sys.stderr)


if __name__ == "__main__":
    main()
