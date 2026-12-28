"""Method league: ranks every betting method on its own forward record, retires the
losers, and puts new ones on trial -- with no Claude session involved.

    python3 methods.py nfl cbb      -> <sport>/METHODS.md, <sport>/graded/methods.json,
                                       data/methods_registry.json, data/methods_log.json

Justin, 2026-12-27: "our goal is for you to self learn and evolve this so I can just ask
you see what our best methods are ... if we are tracking other things working better we
need to rank and use them."

A METHOD is a named list of conditions ("atoms") in ONE sport and ONE market. It plays a
side when every atom holds for that side. The hand-written ones are in BASE below; the
rest are found by `evolve()`.

HOW IT LEARNS, and the guard against learning noise
  * Every method has a frozen date. Only games kicking off on or after it count toward
    its FORWARD record, its status and its rank. Earlier games are BACKTEST: shown, never used.
  * evolve() searches 2-3 atom combinations on finished games and puts at most
    MAX_NEW_PER_WEEK on TRIAL. The search reads the past, so a trial's record starts at
    0-0. Searching hundreds of combinations always finds pretty ones; a pretty backtest
    is the reason to start a trial and never a reason to bet.
  * Status: LEAD   n >= MIN_N forward, profitable, and last RECENT bets not losing
            COOLING n >= MIN_N forward, profitable, but the last RECENT bets are losing
            TRIAL  n <  MIN_N forward
            BENCH  n >= MIN_N forward and not profitable (still graded; can come back)
            RETIRED an evolved trial that reached BENCH -- frees its slot, never deleted
  * Rank = ROI shrunk toward -4.5% (what random -110 bets return) by PRIOR_N phantom bets,
    so a 6-0 cannot outrank a 46-20.
  * One bet per game per method. Re-quotes cannot inflate a record here.

THREE RECORDS. `forward` grades the snapshot just before kickoff. `taken first` grades the
number on the board when the method FIRST fired on that game; `taken late` grades the last
board before kickoff on which it still fired. Both are logged live in data/methods_log.json
from 2026-12-27 and are what a bettor could have had. Where they disagree with `forward`,
believe them.
"""
import collections, datetime as dt, itertools, json, os, sys

import hypotheses as H

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)
MARKETS = ("total", "spread", "moneyline")
MIN_N, RECENT, PRIOR_N, PRIOR_ROI = 30, 20, 30, -0.045
MAX_TRIALS, MAX_NEW_PER_WEEK = 12, 3        # per sport
# NCAAF only ranks: ~104 games and a season ending in January cannot support a search. Turn it on
# in the 2027 season.
EVOLVE_MIN_N = {"nfl": 20, "cbb": 60, "ncaaf": 10**6}
HOLDOUT = "2026-11-21"                      # the engine's own signals were frozen here
BORN = "2026-12-27T18:00"                   # combinations written the day this file was
REG, LOG = P("data", "methods_registry.json"), P("data", "methods_log.json")

# Every public ticket range, followed AND faded, in every market (Justin, 2026-12-27: "all
# public tickets should be tracked"). Written after seeing that on NFL spreads 65-74% was
# 5-17 and 75%+ was 12-6 since 11-21, so all of it is frozen at BANDS_BORN and starts 0-0.
BANDS = {"50_59": (50, 60), "60_64": (60, 65), "65_74": (65, 75), "75_84": (75, 85), "85_100": (85, 101)}
BANDS_BORN = "2026-12-27T19:00"

SIGNALS = ("pin_move", "follow_move", "rlm", "rlm_quiet", "rlm_ratio", "pin_rlm", "sharp_gap",
           "money_level", "money_moving", "money_delta", "pin_value", "consensus_gap")
# A full, near-kickoff Pinnacle limit. NFL: the usual closing limit. CBB limits are small.
FULL_LIMIT = {"nfl": {"total": 20000, "spread": 75000, "moneyline": 75000},
              "cbb": {"total": 1000, "spread": 3000, "moneyline": 1000},
              "ncaaf": {"total": 3000, "spread": 10000, "moneyline": 5000}}
CORE = ("follow_move", "pin_move", "rlm", "rlm_quiet", "pin_rlm")

LABEL = {"pin_move": "Pinnacle moved this way", "follow_move": "FanDuel moved this way",
         "rlm": "line moved against the public",
         "rlm_quiet": "line moved toward the low-ticket, low-money side",
         "rlm_ratio": "FanDuel moved against the public, bigger money on this side",
         "pin_rlm": "Pinnacle moved against the public, bigger money on this side",
         "sharp_gap": "money % above ticket %", "money_level": "majority of the money",
         "money_moving": "money shifting this way", "money_delta": "big money swing this way",
         "pin_value": "FanDuel's number better than Pinnacle's",
         "consensus_gap": "FanDuel better than the other books",
         "fade60": "public (60%+ tickets and money) on the other side",
         "fade_tix65": "65%+ of tickets on the other side",
         "public65": "65%+ of tickets on this side", "public75": "75%+ of tickets on this side",
         "pin_hold": "Pinnacle's move is holding", "full_limit": "Pinnacle at full limit",
         "fd_ok": "FanDuel no worse than Pinnacle", "core3": "3 of the 5 original signals",
         "low_tix": "under 50% of tickets on this side",
         "dog": "underdog", "fav": "favorite"}
for _b, (_lo, _hi) in BANDS.items():
    LABEL["with_" + _b] = f"{_lo}-{_hi - 1}% of tickets on this side"
    LABEL["fade_" + _b] = f"{_lo}-{_hi - 1}% of tickets on the other side"


# ---- context atoms (2026-12-28). "You need to be cooking up new shit ... there has to be some
# sort of trends." The archive already held bet counts, limit paths, how a line moved, game size
# and time slot; nothing was testing them. They qualify a side and never pick one.
CONTEXT = {"busy": "heavily bet game", "quiet": "lightly bet game", "big_move": "line moved 1.5+ points",
           "steady_move": "line moved in one direction", "choppy": "line went back and forth",
           "limit_cut": "Pinnacle cut its limit", "limit_peak": "Pinnacle at its highest limit",
           "money_reversed": "money % gave back 10+ points", "short_spread": "spread of 3 or less",
           "big_spread": "spread of 7+ (NFL) or 10+ (college)", "high_total": "high total for the sport",
           "low_total": "low total for the sport", "night": "starts 7pm ET or later",
           "early": "starts before 3pm ET", "conf_game": "conference game", "nonconf": "non-conference game"}
SIDE_ATOMS = {"home": "home team", "away": "road team", "over": "over", "under": "under",
              "gap10": "money % 10+ points above ticket %", "gap_neg10": "ticket % 10+ points above money %"}
BUSY = {}          # sport -> market -> (33rd, 67th percentile of bets), set from the archive by enrich()
TOTALS = {"nfl": (41.5, 47.5), "cbb": (139.5, 152.5), "ncaaf": (45.5, 55.5)}


def enrich(sport, games):
    """Copy game-level facts onto each snapshot so an atom can see them."""
    for g in games:
        mk_ = g["markets"]
        for mk in MARKETS:
            m = mk_.get(mk) or {}
            for s in ([m] if "calls" in m else [x for x in m.values() if isinstance(x, dict)]):
                def near(o):
                    n = mk_.get(o) or {}
                    n = n if "calls" in n else (n.get("close") or n.get("now") or {})
                    return n.get("line") or {}
                sp, tot = near("spread").get("home"), near("total").get("over")
                c = g.get("conf")
                s["_c"] = {"sport": sport, "mk": mk, "sp": abs(sp) if sp is not None else None, "tot": tot,
                           "hr": (int(H.kickoff(g)[11:13]) - 5) % 24,
                           "conf": (len(set(c)) == 1) if isinstance(c, list) and len(c) == 2 else None}
    if any(g.get("final") for g in games):
        BUSY[sport] = {}
        for mk in MARKETS:
            v = sorted(((g["markets"].get(mk) or {}).get("close") or {}).get("nb") or 0 for g in games)
            v = [x for x in v if x]
            if len(v) >= 30:
                BUSY[sport][mk] = (v[len(v) // 3], v[2 * len(v) // 3])


def context(name, s):
    c, p = s.get("_c") or {}, s.get("path") or {}
    lo, hi = BUSY.get(c.get("sport"), {}).get(c.get("mk"), (None, None))
    nb, sp, tot, hr = s.get("nb"), c.get("sp"), c.get("tot"), c.get("hr")
    big = 7 if c.get("sport") == "nfl" else 10
    tl, th = TOTALS.get(c.get("sport"), (0, 999))
    late = hr is not None and (hr >= 19 or hr < 3)
    return bool({
        "busy": lambda: hi and nb and nb >= hi, "quiet": lambda: lo and nb and nb <= lo,
        "big_move": lambda: abs(p.get("line_net") or 0) >= 1.5 and c.get("mk") != "moneyline",
        "steady_move": lambda: (p.get("line_eff") or 0) >= 0.8,
        "choppy": lambda: (p.get("line_revs") or 0) >= 2, "limit_cut": lambda: p.get("lim_slashed"),
        "limit_peak": lambda: p.get("lim_peak") and p.get("lim_last") == p.get("lim_peak"),
        "money_reversed": lambda: (p.get("mny_gave_back") or 0) >= 10,
        "short_spread": lambda: sp is not None and sp <= 3, "big_spread": lambda: sp is not None and sp >= big,
        "high_total": lambda: tot and tot >= th, "low_total": lambda: tot and tot <= tl,
        "night": lambda: late, "early": lambda: hr is not None and 3 <= hr < 15,
        "conf_game": lambda: c.get("conf") is True, "nonconf": lambda: c.get("conf") is False}[name]())


def atom(name, sport, mk, s, sd):
    """Does this condition hold for side sd? Missing data is always False."""
    if name in SIGNALS:
        return H.calls(s).get(name) == sd
    t, m = s.get("tix") or {}, s.get("mny") or {}
    o = H.other(mk, sd)
    if name in CONTEXT:
        return context(name, s)
    if name in ("home", "away", "over", "under"):
        return sd == name
    if name in ("gap10", "gap_neg10"):
        if not t.get(sd) or not m.get(sd):
            return False
        d = m[sd] - t[sd]
        return d >= 10 if name == "gap10" else d <= -10
    if name[5:] in BANDS:
        lo, hi = BANDS[name[5:]]
        x = t.get(sd if name.startswith("with_") else o) or 0
        # an exact 50/50 split has no public side
        return lo <= x < hi and x != 50
    if name in ("dog", "fav"):
        v = (s.get("line") if mk == "spread" else s.get("odds")) or {}
        a, b = v.get(sd), v.get(o)
        if mk == "total" or a is None or b is None or a == b:
            return False
        return (a > b) == (name == "dog")
    if name == "low_tix":
        return 0 < (t.get(sd) or 0) < 50
    if name == "fade60":
        return (t.get(o) or 0) >= 60 and (m.get(o) or 0) >= 60
    if name == "fade_tix65":
        return (t.get(o) or 0) >= 65
    if name == "public65":
        return (t.get(sd) or 0) >= 65
    if name == "public75":
        return (t.get(sd) or 0) >= 75
    if name == "pin_hold":          # pin_bounce = how far Pinnacle came back off its extreme
        b = s.get("pin_bounce")
        return b is not None and b < (1.0 if mk == "moneyline" else 0.5)
    if name == "full_limit":
        return (s.get("pin_lim") or 0) >= FULL_LIMIT[sport][mk]
    if name == "fd_ok":
        pin = (s.get("pin_side") or {}).get(sd)
        ln = ((s.get("odds") if mk == "moneyline" else s.get("line")) or {}).get(sd)
        if pin is None or ln is None:
            return False
        if mk == "moneyline":
            return H.units(ln, "W") >= H.units(pin, "W")
        return ln <= pin if sd == "over" else ln >= pin
    if name == "core3":
        return sum(H.calls(s).get(x) == sd for x in CORE) >= 3
    raise ValueError(f"unknown atom {name}")


LABEL.update(CONTEXT)
LABEL.update(SIDE_ATOMS)


def play(meth, sport, s):
    hit = [sd for sd in H.sides(meth["market"])
           if all(atom(a, sport, meth["market"], s, sd) for a in meth["atoms"])]
    return hit[0] if len(hit) == 1 else None


# ------------------------------------------------------------------ hand-written methods
def base():
    out = []
    for mk in MARKETS:
        for a in SIGNALS:
            out.append((a, mk, [a], HOLDOUT, "signal"))
        out += [
            ("public_65", mk, ["public65"], BORN, "public"),
            ("public_75", mk, ["public75"], BORN, "public"),
            ("fade_public_65", mk, ["fade_tix65"], "2026-12-13", "public"),
            # Justin's own method, in steps, so each added condition has to earn its place.
            ("justin_fade+line", mk, ["fade60", "follow_move"], BORN, "justin"),
            ("justin_fade+line+pin", mk, ["fade60", "follow_move", "pin_move"], BORN, "justin"),
            ("justin_fade+line+pin+limit", mk,
             ["fade60", "follow_move", "pin_move", "pin_hold", "full_limit"], BORN, "justin"),
            # His second pattern: a low-ticket side with a money gap, line moving toward it.
            ("justin_quiet_money", mk, ["low_tix", "sharp_gap", "follow_move"], "2026-12-27T21:15", "justin"),
            ("justin_quiet_money+pin", mk, ["low_tix", "sharp_gap", "follow_move", "pin_move"],
             "2026-12-27T21:15", "justin"),
            ("pin_holding", mk, ["pin_move", "pin_hold"], BORN, "pinnacle"),
            ("pin_holding+good_number", mk, ["pin_move", "pin_hold", "fd_ok"], BORN, "pinnacle"),
            ("old_strong", mk, ["core3"], "2026-12-03", "original rule")]
        out += [(f"{w}_public_{b}", mk, [f"{w}_{b}"], BANDS_BORN, "public")
                for b in BANDS for w in ("with", "fade")]
    return [dict(name=n, market=mk, atoms=a, frozen=f, kind=k) for n, mk, a, f, k in out]


# Mined 2026-12-28 from ~19,000 combinations, discovered on the first 60% of games and still
# profitable on the last 40%. The same mining showed why that is not proof: of the top 40 finds
# per market, 37 of 40 held on NFL totals (all Pinnacle-move variants), but only 1 of 40 on NFL
# spreads and about half -- a coin flip -- in every CBB market. So these start at 0-0.
SEEDS = [dict(sport=sp, name=n, market=mk, atoms=a, frozen="2026-12-28T22:00", kind="evolved", why=w)
         for sp, n, mk, a, w in (
    ("cbb", "mined_quiet_side_full_limit", "total", ["full_limit", "fade_50_59"],
     "71-39 then 27-15"),
    ("cbb", "mined_sharp_steady_low_total", "spread", ["sharp_gap", "steady_move", "low_total"],
     "47-27 then 37-23"),
    ("cbb", "mined_swing_quiet_game", "total", ["money_delta", "fd_ok", "quiet"],
     "49-23 then 23-16"),
    ("ncaaf", "mined_bigger_bets_other_side", "total", ["gap_neg10", "limit_peak"],
     "17-6 then 9-7, 39 games"))]


def key(m):
    return f"{m['market']}:{m['name']}"


# ------------------------------------------------------------------ grading
def blank():
    return {"W": 0, "L": 0, "P": 0, "u": 0.0, "odds": [], "seq": []}


def put(c, res, u, odds):
    c[res] += 1
    c["u"] += u
    c["odds"].append(odds)
    c["seq"].append(u)


def stats(c):
    n = c["W"] + c["L"]
    rec = f"{c['W']}-{c['L']}" + (f"-{c['P']}" if c["P"] else "")
    last = c["seq"][-RECENT:]
    be = H.breakeven(c["odds"])
    return {"n": n, "rec": rec, "units": round(c["u"], 2),
            "roi": round(100 * c["u"] / n, 1) if n else None,
            "hit": round(100 * c["W"] / n, 1) if n else None,
            "breakeven": round(be, 1) if be else None,
            "recent_units": round(sum(last), 2), "recent_n": len(last),
            "score": round(100 * (c["u"] + PRIOR_ROI * PRIOR_N) / (n + PRIOR_N), 2)}


def run_method(m, sport, games, timing="close"):
    back, fwd = blank(), blank()
    for g in games:
        s = (g["markets"].get(m["market"]) or {}).get(timing)
        sd = play(m, sport, s) if s else None
        r = H.grade(g, m["market"], s, sd) if sd else None
        if r:
            put(fwd if H.kickoff(g) >= m["frozen"] else back, *r)
    return back, fwd


def status(f, evolved):
    if f["n"] < MIN_N:
        return "TRIAL"
    if f["units"] <= 0:
        return "RETIRED" if evolved else "BENCH"
    return "LEAD" if f["recent_units"] > 0 else "COOLING"


# ------------------------------------------------------------------ self-learning
def evolve(sport, games, reg, now):
    """Search finished games for new combinations; freeze the best few as trials."""
    mine = [m for m in reg if m["sport"] == sport]
    active = [m for m in mine if not m.get("retired")]
    week = (now - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M")
    room = min(MAX_TRIALS - len(active),
               MAX_NEW_PER_WEEK - sum(m["frozen"] >= week and not m["name"].startswith("mined_")
                                      for m in mine))
    if room <= 0:
        return [], 0
    pool = list(SIGNALS) + (["fade60", "fade_tix65", "public65", "pin_hold", "full_limit", "fd_ok", "dog", "fav"]
                            + [f"{w}_{b}" for b in BANDS for w in ("with", "fade")]
                            + list(SIDE_ATOMS) + list(CONTEXT))
    passive = {"pin_hold", "full_limit", "fd_ok", "dog", "fav"} | set(CONTEXT)        # these qualify a side, never pick one
    sets = [(g, mk, (g["markets"].get(mk) or {}).get("close")) for g in games for mk in MARKETS]
    # which (game, side) each atom covers, once, so the search is set intersection
    cover, res = {mk: collections.defaultdict(set) for mk in MARKETS}, {mk: {} for mk in MARKETS}
    for i, (g, mk, s) in enumerate(sets):
        if not s:
            continue
        for sd in H.sides(mk):
            r = H.grade(g, mk, s, sd)
            if not r:
                continue
            res[mk][(i, sd)] = r
            for a in pool:
                if atom(a, sport, mk, s, sd):
                    cover[mk][a].add((i, sd))
    known = {(m["market"], tuple(sorted(m["atoms"]))) for m in base() + mine}
    found, tested, seen = [], 0, {}
    for mk in MARKETS:
        for k in (2, 3):
            for combo in itertools.combinations(pool, k):
                if sum(a in passive for a in combo) == k:
                    continue
                hit = set.intersection(*(cover[mk][a] for a in combo))
                games_hit = [i for i, _ in hit]
                if len(set(games_hit)) != len(games_hit) or len(hit) < EVOLVE_MIN_N[sport]:
                    continue
                tested += 1
                if (mk, tuple(sorted(combo))) in known:
                    continue
                us = [res[mk][h][1] for h in sorted(hit)]
                half = len(us) // 2                      # must win in BOTH halves of the season
                if sum(us[:half]) <= 0 or sum(us[half:]) <= 0:
                    continue
                c = blank()
                for h in sorted(hit):
                    put(c, *res[mk][h])
                worst = min(sum(x) / (len(x) + PRIOR_N / 2) for x in (us[:half], us[half:]))
                found.append((min(stats(c)["score"], 100 * worst), -k, mk, combo, frozenset(hit), stats(c)))
    found.sort(key=lambda x: (x[0], x[1]), reverse=True)
    # reject a near-copy of something already tracked: >70% of the same bets
    taken = []
    for m in base() + active:
        cv = [cover[m["market"]].get(a, set()) for a in m["atoms"] if a in pool]
        if len(cv) == len(m["atoms"]):
            taken.append((m["market"], set.intersection(*cv)))
    new = []
    for sc, _, mk, combo, hit, st in found:
        if len(new) >= room or sc <= 0:
            break
        if any(k == mk and hit and len(hit & t) / max(1, len(hit | t)) > 0.7 for k, t in taken):
            continue
        taken.append((mk, set(hit)))
        new.append(dict(name="auto_" + "+".join(combo), market=mk, atoms=list(combo), sport=sport,
                        kind="evolved", frozen=now.strftime("%Y-%m-%dT%H:%M"),
                        why=f"backtest {st['rec']}, {st['roi']:+.1f}% (in-sample; "
                            f"best of {tested} combinations tested)"))
    return new, tested


# ------------------------------------------------------------------ live plays + log
def pick(rec, mk, sd, s):
    odds = (s.get("odds") or {}).get(sd)
    line = (s.get("line") or {}).get(sd)
    o = f"{odds:+d}" if isinstance(odds, int) else str(odds)
    team = {"away": rec["away"], "home": rec["home"]}.get(sd)
    if mk == "total":
        return f"{sd.title()} {line:g} ({o})"
    return f"{team} ML {o}" if mk == "moneyline" else f"{team} {line:+g} ({o})"


def load(p, d):
    try:
        return json.load(open(p))
    except FileNotFoundError:
        return d


def run(sport, reg, log, now):
    games = [g for g in load(P(sport, "graded", "games.json"), []) if g.get("final") is not None]
    games.sort(key=H.kickoff)
    enrich(sport, games)
    nows = now.strftime("%Y-%m-%dT%H:%M")
    live = [r for r in load(P(sport, "graded", "live.json"), []) if H.kickoff(r) > nows]

    enrich(sport, live)
    keys = {(m["sport"], key(m)) for m in reg}
    reg += [dict(m) for m in SEEDS if m["sport"] == sport and (sport, key(m)) not in keys]
    new, tested = evolve(sport, games, reg, now)
    reg += new
    meths = base() + [m for m in reg if m["sport"] == sport]

    # settle the log first, so `taken` is current
    done = {(str(g["gid"])): g for g in games}
    for e in log:
        if e["sport"] == sport and e.get("res") is None and str(e["gid"]) in done:
            for x in (e, e.get("late")):
                r = x and H.grade(done[str(e["gid"])], e["market"],
                                  {"line": {x["side"]: x["line"]}, "odds": {x["side"]: x["price"]}}, x["side"])
                if r:
                    x["res"], x["u"] = r[0], round(r[1], 3)
    have = {(e["sport"], e["method"], str(e["gid"])): e for e in log}

    rows, plays = [], collections.defaultdict(list)
    for m in meths:
        b, f = run_method(m, sport, games)
        tk, lt = blank(), blank()
        for e in sorted(log, key=lambda e: e["kickoff"]):
            if e["sport"] == sport and e["method"] == key(m):
                if e.get("res"):
                    put(tk, e["res"], e["u"], e["price"])
                if (e.get("late") or {}).get("res"):
                    put(lt, e["late"]["res"], e["late"]["u"], e["late"]["price"])
        fs = stats(f)
        _, sn = run_method(dict(m, frozen=HOLDOUT), sport,
                           [g for g in games if H.kickoff(g) < m["frozen"]])
        st = status(fs, m["kind"] == "evolved")
        if st == "RETIRED" and not m.get("retired"):
            m["retired"] = nows
        if m.get("retired"):
            st = "RETIRED"
        rows.append(dict(m, key=key(m), status=st, fwd=fs, back=stats(b), taken=stats(tk), late=stats(lt), since=stats(sn)))
    order = {"LEAD": 0, "COOLING": 0, "TRIAL": 2, "BENCH": 3, "RETIRED": 4}   # cooling is a flag, not a demotion
    rows.sort(key=lambda r: (order[r["status"]], -r["fwd"]["score"], -r["back"]["score"]))
    for rank, r in enumerate(rows, 1):
        r["rank"] = rank
        if r["status"] == "RETIRED":
            continue
        for g in live:
            s = g["markets"].get(r["market"])
            if s and "calls" not in s:
                s = s.get("close") or s.get("now")
            sd = play(r, sport, s) if s else None
            if sd and (s.get("odds") or {}).get(sd) is None:
                sd = None
            k = (sport, r["key"], str(g["gid"]))
            if not sd:
                if k in have:
                    have[k]["late"] = None    # it stopped firing: a late bettor would not have it
                continue
            now_ = dict(side=sd, at=s.get("t") or nows,   # when the PRICE was seen, not when this ran
                        line=(s.get("line") or {}).get(sd), price=s["odds"][sd],
                        pick=pick(g, r["market"], sd, s), res=None)
            plays[(H.kickoff(g), g["game"], r["market"], sd)].append((r, now_["pick"]))
            if k not in have:                 # first fire stands; later runs only move `late`
                have[k] = dict(sport=sport, method=r["key"], gid=g["gid"], game=g["game"],
                               kickoff=H.kickoff(g), market=r["market"], **now_)
                log.append(have[k])
            have[k]["late"] = now_
    return rows, plays, new, tested, len(games), len(live)


# ------------------------------------------------------------------ report
def summary_rows(path, sigs):
    """Forward rows for props / periods, which their own graders already compute."""
    s = load(path, {}).get("signals", [])
    out = [(r["signal"], r["checkpoint"], r) for r in s
           if r.get("slice") == "all" and r.get("period") == "fwd" and r["signal"] in sigs]
    return sorted(out, key=lambda x: -(x[2].get("units", 0) + PRIOR_ROI * PRIOR_N * 1.0)
                  / (x[2]["W"] + x[2]["L"] + PRIOR_N))


def f_(st):
    return f"{st['rec']} ({st['roi']:+.1f}%)" if st["n"] else "0-0"


def report(sport, rows, plays, new, tested, ngames, nlive, now):
    L = [f"# {sport.upper()} methods, ranked", "",
         f"Generated {now:%Y-%m-%d %H:%M} UTC by `methods.py` from {ngames} graded games. No Claude session.",
         "", "**FORWARD** = games after the method was frozen, one bet per game, closing number. "
         "Rank and status use only this.", "**BACKTEST** = games it was chosen on. Never a reason to bet.",
         "**TAKEN FIRST / LATE** = numbers actually on the board, when the method first fired and on the last board "
         "before kickoff (log starts 2026-12-27). The honest test of when to bet.", "",
         f"LEAD = {MIN_N}+ forward bets, profitable, last {RECENT} not losing. COOLING = profitable, last "
         f"{RECENT} losing. TRIAL = under {MIN_N} bets. BENCH = {MIN_N}+ and losing.", "",
         f"{len(rows)} methods are ranked side by side, so a few will look good by luck.", ""]
    for st in ("PROVEN SO FAR", "TRIAL", "BENCH", "RETIRED"):
        rs = [r for r in rows if r["status"] == st or (st == "PROVEN SO FAR" and r["status"] in ("LEAD", "COOLING"))]
        rs = [r for r in rs if r["fwd"]["n"] + r["back"]["n"]]
        if not rs:
            continue
        L += [f"## {st} ({len(rs)})", "",
              f"| # | market | method | needs | forward | last {RECENT} | backtest | taken first | taken late | since |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for r in rs:
            L.append(f"| {r['rank']} | {r['market']} | `{r['name']}` | "
                     f"{'; '.join(LABEL[a] for a in r['atoms'])} | {f_(r['fwd'])} | "
                     f"{r['fwd']['recent_units']:+.1f}u{" COOLING" if r["status"] == "COOLING" else ""} | {f_(r['back'])} | {f_(r['taken'])} | {f_(r['late'])} | {r['frozen'][:10]} |")
        L.append("")
    L += ["## Public ticket ranges: following the public", "",
          "Fading is the other side of the same bet. FORWARD starts when the ranges were frozen.", "",
          "| market | tickets | forward | backtest | backtest since 11-21 | fade backtest |", "|---|---|---|---|---|---|"]
    by = {r["key"]: r for r in rows}
    for mk in MARKETS:
        for b, (lo, hi) in BANDS.items():
            w, x = by[f"{mk}:with_public_{b}"], by[f"{mk}:fade_public_{b}"]
            L.append(f"| {mk} | {lo}-{hi - 1}% | {f_(w['fwd'])} | {f_(w['back'])} | {f_(w['since'])} | {f_(x['back'])} |")
    L.append("")
    L += ["## Plays on the board now", "",
          "Ordered by the best-ranked method behind each side. Methods overlap heavily, so ten "
          "names on one play is NOT ten reasons; read the best one.", ""]
    clash = collections.Counter((k[1], k[2]) for k in plays)
    if not plays:
        L.append(f"None ({nlive} upcoming games in `{sport}/graded/live.json`).")
    else:
        L += ["| best status | kickoff (UTC) | game | play | best method | others | other side also has plays |",
              "|---|---|---|---|---|---|---|"]
        for (ko, g, mk, sd), ms in sorted(plays.items(), key=lambda kv: kv[1][0][0]["rank"]):
            r, pk = ms[0]
            L.append(f"| {r['status']} | {ko[:16]} | {g} | {pk} | `{r['name']}` {f_(r['fwd'])} | "
                     f"{', '.join(x['name'] for x, _ in ms[1:]) or '-'} | {'yes' if clash[(g, mk)] > 1 else ''} |")
    L += ["", "## What the search added this run", "",
          f"{tested} combinations tested." if tested else "No search this run (trial slots or weekly quota full)."]
    L += [f"- **{m['market']} `{m['name']}`**: {m['why']}. Forward record starts at 0-0." for m in new]
    if sport == "nfl":
        for title, p, sigs in (
                ("Props", P("nfl", "graded", "props_summary.json"),
                 ("pin_lead", "fd_move", "fd_juice", "pin_value", "pin_price", "td_steam")),
                ("Halves, quarters, team totals", P("nfl", "graded", "periods_summary.json"),
                 ("follow_move", "fd_juice", "pin_value", "pin_price"))):
            L += ["", f"## {title} (forward, from their own grader)", "",
                  "| signal | when | record | ROI |", "|---|---|---|---|"]
            L += [f"| {s} | {cp} | {r['W']}-{r['L']} | {r['roi_pct']:+.1f}% |"
                  for s, cp, r in summary_rows(p, sigs) if r["W"] + r["L"]]
    open(P(sport, "METHODS.md"), "w").write("\n".join(L) + "\n")
    json.dump({"generated": f"{now:%Y-%m-%dT%H:%MZ}", "graded_games": ngames, "methods": rows,
               "plays": [{"kickoff": k[0], "game": k[1], "market": k[2], "side": k[3], "pick": v[0][1],
                          "methods": [r["key"] for r, _ in v], "best_status": v[0][0]["status"]}
                         for k, v in sorted(plays.items(), key=lambda kv: kv[1][0][0]["rank"])]},
              open(P(sport, "graded", "methods.json"), "w"), indent=1)


def main():
    now = dt.datetime.now(dt.timezone.utc)
    reg, log = load(REG, []), load(LOG, [])
    for sport in sys.argv[1:] or ["nfl", "cbb"]:
        rows, plays, new, tested, ng, nl = run(sport, reg, log, now)
        report(sport, rows, plays, new, tested, ng, nl, now)
        c = collections.Counter(r["status"] for r in rows)
        print(f"{sport}: {ng} graded, {nl} live, {dict(c)}, {len(new)} new trials, {len(plays)} plays")
    json.dump(reg, open(REG, "w"), indent=1)
    json.dump(log, open(LOG, "w"), indent=1)


if __name__ == "__main__":
    main()
