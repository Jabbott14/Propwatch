"""Named-hypothesis tracker for NFL and CBB sides and totals.

    python3 hypotheses.py nfl     -> nfl/HYPOTHESES.md, nfl/graded/hypotheses.json
    python3 hypotheses.py cbb     -> cbb/HYPOTHESES.md, cbb/graded/hypotheses.json

Why this exists: the scorecards grade the signals the system already has. Nothing
tested NEW ideas -- combinations (fade the public AND sharp money), splits (is the
totals edge really an UNDER edge?), timing (early vs close), or outside data (weather).
This file is where a new idea gets written down, frozen, and then has to earn a
forward record.

Rules, so this does not become a machine for finding noise:
  * A hypothesis is a named rule with the date it was frozen.
  * Every game BEFORE its frozen date is DISCOVERY: the idea was written after those
    results existed, so they are in-sample no matter how good they look.
  * Only games ON OR AFTER the frozen date are FORWARD. Only FORWARD can promote.
  * Graded at the snapshot's own line and price, by market, never pooled.
  * Changing a definition means a new name and a new frozen date.
  * Signals are per SPORT. pin_move is the best NFL totals signal and negative in CBB;
    never port a list across sports (CLAUDE.md, "SPORT before signal").
"""
import json, os, sys, collections, datetime as dt

SPORTS = {
    "nfl": {"games": "nfl/graded/games.json", "out": "nfl",
            "core": ("pin_move", "follow_move", "rlm", "rlm_quiet", "pin_rlm")},
    # CBB core = the signals with positive forward ROI in some CBB market (CLAUDE.md
    # table). follow_move and pin_move are deliberately absent: negative in CBB.
    "cbb": {"games": "cbb/graded/games.json", "out": "cbb",
            "core": ("pin_rlm", "money_delta", "consensus_gap", "rlm_ratio")},
}
MARKETS = ("total", "spread", "moneyline")
WEATHER = "data/weather/nfl.json"


# ------------------------------------------------------------------ helpers
def sides(mk):
    return ("over", "under") if mk == "total" else ("home", "away")


def other(mk, s):
    a, b = sides(mk)
    return b if s == a else a


def public(snap, mk, th):
    t = snap.get("tix") or {}
    for s in sides(mk):
        if (t.get(s) or 0) >= th:
            return s
    return None


def sharp_gap(snap, s):
    m, t = snap.get("mny") or {}, snap.get("tix") or {}
    if m.get(s) is None or t.get(s) is None:
        return None
    return m[s] - t[s]


def calls(snap):
    return snap.get("calls") or {}


def kickoff(g):
    return g.get("kickoff") or g.get("tip") or ""


# ------------------------------------------------------------------ rule builders
# Every rule is fn(ctx, game, snap, mk) -> side or None. ctx carries sport config.
def r_side(side):
    return lambda c, g, s, mk: side if side in sides(mk) else None


def r_signal_side(sig, side):
    return lambda c, g, s, mk: side if calls(s).get(sig) == side else None


def r_signal_any(sig):
    """whichever side sig called."""
    return lambda c, g, s, mk: calls(s).get(sig) or None


def r_fade(th):
    def f(c, g, s, mk):
        p = public(s, mk, th)
        return other(mk, p) if p else None
    return f


def r_sharp(gap):
    def f(c, g, s, mk):
        for sd in sides(mk):
            x = sharp_gap(s, sd)
            if x is not None and x >= gap:
                return sd
        return None
    return f


def r_and(base, cond):
    """base picks a side; cond(c, g, s, mk, side) must also hold."""
    def f(c, g, s, mk):
        sd = base(c, g, s, mk)
        return sd if sd and cond(c, g, s, mk, sd) else None
    return f


def c_signal(sig):
    return lambda c, g, s, mk, sd: calls(s).get(sig) == sd


def c_not_signal(sig):
    """sig did NOT call this side (silent, or called the other side)."""
    return lambda c, g, s, mk, sd: calls(s).get(sig) != sd


def c_sharp(gap):
    return lambda c, g, s, mk, sd: (sharp_gap(s, sd) or -999) >= gap


def r_consensus(k):
    def f(c, g, s, mk):
        for sd in sides(mk):
            pro = sum(1 for x in c["core"] if calls(s).get(x) == sd)
            con = sum(1 for x in c["core"] if calls(s).get(x) == other(mk, sd))
            if pro >= k and con == 0:
                return sd
        return None
    return f


def r_steam(k):
    """Totals: k+ other books moved the number one way, none the other. Market-wide
    repricing, the classic definition of steam. Follow it."""
    def f(c, g, s, mk):
        b = s.get("books") or {}
        up, dn = b.get("books_up") or 0, b.get("books_dn") or 0
        if up >= k and dn == 0:
            return "over"
        if dn >= k and up == 0:
            return "under"
        return None
    return f


def r_weather(field, op, th, side):
    def f(c, g, s, mk):
        w = c["weather"].get(str(g.get("gid")))
        if not w or w.get("dome") or w.get(field) is None:
            return None
        hit = w[field] >= th if op == ">=" else w[field] <= th
        return side if hit else None
    return f


def r_dome(side):
    def f(c, g, s, mk):
        w = c["weather"].get(str(g.get("gid")))
        return side if w and w.get("dome") else None
    return f


def r_pin_gap(min_gap):
    """Pinnacle moved toward a side (pin_move) AND FanDuel's number on that side is still
    better than Pinnacle's by >= min_gap. The PIN-GAP card group (pinscan.py), backtested."""
    def f(c, g, s, mk):
        pin, line = s.get("pin_side") or {}, s.get("line") or {}
        for sd in sides(mk):
            if calls(s).get("pin_move") != sd or pin.get(sd) is None or line.get(sd) is None:
                continue
            if mk == "total":
                gap = (pin[sd] - line[sd]) if sd == "over" else (line[sd] - pin[sd])
            else:
                gap = line[sd] - pin[sd]
            if gap >= min_gap:
                return sd
        return None
    return f


def r_pin_caught(max_gap):
    """Pinnacle moved toward a side (pin_move) AND FanDuel has ALREADY caught up: its number on
    that side is better than Pinnacle's by LESS than max_gap (or worse). The complement of
    r_pin_gap. 2027-01-01, outside research on q_mechanism / pin_move: if the NFL totals edge
    were retail latency, it would live only where FanDuel still lags; this tests the opposite."""
    def f(c, g, s, mk):
        pin, line = s.get("pin_side") or {}, s.get("line") or {}
        for sd in sides(mk):
            if calls(s).get("pin_move") != sd or pin.get(sd) is None or line.get(sd) is None:
                continue
            if mk == "total":
                gap = (pin[sd] - line[sd]) if sd == "over" else (line[sd] - pin[sd])
            else:
                gap = line[sd] - pin[sd]
            if gap < max_gap:
                return sd
        return None
    return f


# ------------------------------------------------------------------ the register
F0 = "2026-12-13"


def hypotheses(sport, core):
    H = [
        ("base_under", F0, ("total",), r_side("under"), "every under (base rate)"),
        ("base_over", F0, ("total",), r_side("over"), "every over (base rate)"),
        ("base_home", F0, ("spread", "moneyline"), r_side("home"), "every home side (base rate)"),
    ]
    for c in core:
        H += [(f"{c}_under", F0, ("total",), r_signal_side(c, "under"), f"{c} when it says under"),
              (f"{c}_over", F0, ("total",), r_signal_side(c, "over"), f"{c} when it says over")]
    H += [
        ("fade_public_65", F0, MARKETS, r_fade(65), "against a side with >=65% of tickets"),
        ("fade_public_75", F0, MARKETS, r_fade(75), "against a side with >=75% of tickets"),
        ("sharp_buy_10", F0, MARKETS, r_sharp(10), "money% - tickets% >= 10 on a side"),
        ("sharp_buy_15", F0, MARKETS, r_sharp(15), "money% - tickets% >= 15 on a side"),
        ("fade65+sharp10", F0, MARKETS, r_and(r_fade(65), c_sharp(10)),
         "fade >=65% public AND money-ticket gap >=10 on our side"),
        ("fade65+pin", F0, MARKETS, r_and(r_fade(65), c_signal("pin_move")),
         "fade >=65% public AND Pinnacle moved to our side"),
        ("sharp10+pin", F0, MARKETS, r_and(r_sharp(10), c_signal("pin_move")),
         "money-ticket gap >=10 AND Pinnacle moved to that side"),
        ("fade65+sharp10+pin", F0, MARKETS,
         r_and(r_and(r_fade(65), c_sharp(10)), c_signal("pin_move")),
         "all three: fade public, sharp money, Pinnacle moved"),
        ("consensus_3", F0, MARKETS, r_consensus(3), ">=3 core signals agree, 0 against"),
        ("consensus_4", F0, MARKETS, r_consensus(4), ">=4 core signals agree, 0 against"),
        # Claude's own, 2026-12-13, each with a stated mechanism.
        ("pin_gap_0.5", "2026-12-15", ("total", "spread"), r_pin_gap(0.5),
         "Pinnacle moved toward a side and FanDuel is still >= 0.5 better there (PIN-GAP)"),
        ("pin_gap_1", "2026-12-15", ("total", "spread"), r_pin_gap(1.0), "same, >= 1 point"),
        ("steam_2", F0, ("total",), r_steam(2),
         "2+ other books moved the total one way, none the other -- follow (market-wide repricing)"),
        ("steam_3", F0, ("total",), r_steam(3), "same, 3+ books"),
        # 2026-12-25, outside research on q_quiet_vs_ratio (claude/propwatch-microstructure.md).
        # Mechanism: a retail number that moves with little money behind it was moved by
        # something OTHER than its own handle -- copied from a market maker, or a head fake
        # (a small bet on the wrong side to drag copycat books, then the real bet the other
        # way). If copied, Pinnacle moved too and the move is real but already priced; if
        # Pinnacle did not move with it, nothing backs the move. Prediction, declared before
        # any game is graded: rlmq_nopin < rlmq_pin, and the gap is LARGER than for rlm_ratio,
        # which has its own money behind it. Split by market; never pooled.
        ("rlmq_pin", "2026-12-25", MARKETS, r_and(r_signal_any("rlm_quiet"), c_signal("pin_move")),
         "rlm_quiet AND Pinnacle moved the same way (copied move)"),
        ("rlmq_nopin", "2026-12-25", MARKETS, r_and(r_signal_any("rlm_quiet"), c_not_signal("pin_move")),
         "rlm_quiet and Pinnacle did NOT move that way (unbacked move / head-fake shape)"),
        ("rlmr_pin", "2026-12-25", MARKETS, r_and(r_signal_any("rlm_ratio"), c_signal("pin_move")),
         "rlm_ratio AND Pinnacle moved the same way (control)"),
        ("rlmr_nopin", "2026-12-25", MARKETS, r_and(r_signal_any("rlm_ratio"), c_not_signal("pin_move")),
         "rlm_ratio and Pinnacle did NOT move that way (control)"),
        # 2027-01-01, outside research on q_mechanism for pin_move (claude/propwatch-microstructure.md).
        # Latency mechanism (FanDuel copies Pinnacle late) predicts the edge lives in pin_gap_0.5
        # and pin_caught is flat. Under-adjustment mechanism (low-confidence totals market, the
        # whole board under-moves) predicts pin_caught is positive on totals too. Declared before
        # any forward game. Split by market; never pooled.
        ("pin_caught", "2027-01-02", ("total", "spread"), r_pin_caught(0.5),
         "Pinnacle moved toward a side and FanDuel has already caught up (< 0.5 better) -- not latency"),
    ]
    if sport == "nfl":
        H += [
            ("wind15_under", F0, ("total",), r_weather("wind_mph", ">=", 15, "under"),
             "outdoor, sustained wind >=15 mph at kickoff -- under (passing and kicking suffer)"),
            ("wind20_under", F0, ("total",), r_weather("wind_mph", ">=", 20, "under"), "same, >=20 mph"),
            ("cold25_under", F0, ("total",), r_weather("temp_f", "<=", 25, "under"),
             "outdoor, <=25F -- under"),
            ("precip_under", F0, ("total",), r_weather("precip_in", ">=", 0.05, "under"),
             "outdoor, measurable precipitation in the first 3 hours -- under"),
            ("dome_over", F0, ("total",), r_dome("over"), "dome or closed roof -- over (base-rate check)"),
            ("wind15+pin_under", F0, ("total",),
             r_and(r_weather("wind_mph", ">=", 15, "under"), c_signal("pin_move")),
             "wind >=15 mph AND Pinnacle moved the total down"),
        ]
    return H


# ------------------------------------------------------------------ grading
def score(g):
    f = g.get("final")
    if isinstance(f, dict):
        return f.get("as"), f.get("hs")
    try:
        a, h = (int(x) for x in str(f).split("-"))
        return a, h
    except Exception:
        return None, None


def units(odds, res):
    if res == "W":
        return odds / 100 if odds > 0 else 100 / abs(odds)
    return -1.0 if res == "L" else 0.0


def grade(g, mk, snap, side):
    a, h = score(g)
    if a is None or h is None:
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
        d = ((h - a) if side == "home" else (a - h)) + line
        res = "P" if d == 0 else ("W" if d > 0 else "L")
    else:
        res = "P" if a == h else ("W" if (h > a) == (side == "home") else "L")
    return res, units(odds, res), odds


def breakeven(odds):
    imp = [(-o / (-o + 100)) if o < 0 else (100 / (o + 100)) for o in odds]
    return 100 * sum(imp) / len(imp) if imp else None


def run(sport):
    cfg = SPORTS[sport]
    ctx = {"core": cfg["core"],
           "weather": json.load(open(WEATHER)) if sport == "nfl" and os.path.exists(WEATHER) else {}}
    H = hypotheses(sport, cfg["core"])
    games = json.load(open(cfg["games"]))
    cells = collections.defaultdict(lambda: {"W": 0, "L": 0, "P": 0, "u": 0.0, "odds": []})
    for g in games:
        if g.get("final") is None:
            continue
        ko = kickoff(g)[:10]
        for name, frozen, mks, fn, _ in H:
            half = "FORWARD" if ko >= frozen else "DISCOVERY"
            for mk in mks:
                for timing in ("close", "early"):
                    snap = (g["markets"].get(mk) or {}).get(timing)
                    if not snap:
                        continue
                    sd = fn(ctx, g, snap, mk)
                    r = grade(g, mk, snap, sd) if sd else None
                    if not r:
                        continue
                    res, u, o = r
                    c = cells[(half, timing, name, mk)]
                    c[res] += 1
                    c["u"] += u
                    c["odds"].append(o)
    return H, games, ctx, cells


def write(sport, H, games, ctx, cells):
    cfg = SPORTS[sport]
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    names = [h[0] for h in H]
    n_cells = len({(k[2], k[3]) for k in cells})
    out = [f"# {sport.upper()} hypotheses", "",
           f"Generated {now} from {len(games)} graded games. Written by `hypotheses.py {sport}`.", "",
           "New ideas, frozen on a date, graded at the snapshot's own line and price, by market.",
           "**DISCOVERY rows are in-sample** -- the idea was written after those games were",
           "played. A strong DISCOVERY row is a reason to watch, never to bet. Only FORWARD rows",
           "(games on or after the frozen date) can promote anything.", "",
           f"**Multiple comparisons:** {n_cells} hypothesis x market cells, each at two timings.",
           "At z>=1.65 chance alone lights up about 1 in 20.", "",
           "**Sanity check:** `base_under` and `base_over` sit near 50% at -110, and `base_home`",
           "near 50% on spreads. If they do not, the grader is wrong, not the market.", ""]
    if sport == "nfl":
        w = ctx["weather"]
        out += [f"Weather records held: {len(w)} "
                f"({sum(1 for x in w.values() if x.get('dome'))} dome, "
                f"{sum(1 for x in w.values() if x.get('src') == 'archive')} observed, "
                f"{sum(1 for x in w.values() if x.get('src') == 'forecast')} forecast). "
                "Graded games use OBSERVED weather, which is slightly better than a bettor "
                "had at kickoff.", ""]
    order = {m: i for i, m in enumerate(MARKETS)}
    for half in ("FORWARD", "DISCOVERY"):
        for timing in ("close", "early"):
            rows = []
            for (h, t, name, mk), c in cells.items():
                n = c["W"] + c["L"]
                if h == half and t == timing and n:
                    rows.append((order[mk], names.index(name), mk, name, c, n))
            rows.sort()
            out += [f"## {half} -- {timing.upper()}", ""]
            if not rows:
                out += ["_No graded games yet._", ""]
                continue
            out += ["| market | hypothesis | W-L-P | hit % | break-even % | units | ROI % |",
                    "|---|---|---|---|---|---|---|"]
            for _, _, mk, name, c, n in rows:
                out.append(f"| {mk} | {name} | {c['W']}-{c['L']}-{c['P']} | {100*c['W']/n:.1f} | "
                           f"{breakeven(c['odds']):.1f} | {c['u']:+.2f} | "
                           f"{100*c['u']/(n+c['P']):+.1f} |")
            out.append("")
    out += ["## Definitions", "", "| hypothesis | frozen | markets | rule |", "|---|---|---|---|"]
    for name, frozen, mks, _, desc in H:
        out.append(f"| {name} | {frozen} | {', '.join(mks)} | {desc} |")
    open(f"{cfg['out']}/HYPOTHESES.md", "w").write("\n".join(out) + "\n")
    json.dump({"generated": now, "cells": [
        {"half": k[0], "timing": k[1], "hypothesis": k[2], "market": k[3],
         "W": v["W"], "L": v["L"], "P": v["P"], "units": round(v["u"], 3)}
        for k, v in sorted(cells.items())]},
        open(f"{cfg['out']}/graded/hypotheses.json", "w"), indent=1)
    print(f"{sport}: wrote {cfg['out']}/HYPOTHESES.md ({len(cells)} cells)", file=sys.stderr)


def main():
    for sport in (sys.argv[1:] or ["nfl", "cbb"]):
        write(sport, *run(sport))


if __name__ == "__main__":
    main()
