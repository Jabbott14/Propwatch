"""Pinnacle-gap scanner: every live NFL market where Pinnacle has moved and FanDuel
is behind it, or where Pinnacle has made any fresh move at all. Spreads, totals AND
moneylines.

    python3 pinscan.py           -> PINSCAN.md, data/pinscan.json
    python3 pinscan.py --json    -> print entries for cardlog

Why this exists (2026-12-13): the card is built from nfl/BOARD.md, and the board only
promotes a market when its SIGNALS agree. On 12-13 Pinnacle took KC@CIN's total from
46.5 to 50 with the limit going $2k -> $20k while FanDuel sat at 47.5, and then moved
the KC@CIN spread -2.5 -> -2 twenty minutes before kickoff. Neither reached the card:
the signals on that game were SPLIT, and the board had been built in the same hour
Pinnacle crossed 50. Justin found both himself. "Pinnacle moved and FanDuel has not"
is the read that drives the totals record, so it must never depend on the board's
signal vote or its build time. This reads the raw archive directly, every run.

Definitions (frozen 2026-12-13; changing one is a threshold change):
  * MOVE   = Pinnacle's current number minus the first number in the held window
             (4 days of snapshots), in the direction of the side it moved TOWARD.
             Spreads/totals: >= 0.5 point. Moneylines: >= 10 cents of no-vig
             probability-equivalent (implied prob change >= 0.02).
  * LIVE   = the current number is still Pinnacle's extreme in that direction (not
             retraced). A retraced move is reported as SPENT, never as live.
  * GAP    = how much better FanDuel's number is than Pinnacle's, on the side
             Pinnacle moved toward. Points for spreads/totals, implied-probability
             points for moneylines. GAP > 0 means FanDuel has not caught up.
  * FRESH  = Pinnacle's last change was within 3 hours.

Every hit is reported. Nothing is filtered by signal agreement, public split, market
gate or record -- those are for the card's grouping, not for whether Justin sees it.
"""
import os, sys, json, glob, gzip, datetime as dt, importlib.util

ROOT = os.path.dirname(os.path.abspath(__file__))
PT_MOVE = 0.5
ML_MOVE = 0.02
FRESH_H = 3


def _watch():
    s = importlib.util.spec_from_file_location("watch", os.path.join(ROOT, "watch.py"))
    w = importlib.util.module_from_spec(s)
    s.loader.exec_module(w)
    return w


def load_gz(p):
    try:
        with gzip.open(p) as f:
            return json.load(f)
    except Exception:
        return None


def implied(o):
    if o is None:
        return None
    return (-o / (-o + 100)) if o < 0 else (100 / (o + 100))


def ts_dt(ts):
    return dt.datetime.strptime(ts, "%Y-%m-%dT%H%MZ").replace(tzinfo=dt.timezone.utc)


def pin_moneylines(days=4):
    """Pinnacle full-game moneyline path per team. watch.pin_series() covers only
    spreads and totals, which is why every ML lean on the 12-13 card read NO PIN DATA."""
    mm = {}
    for d in sorted(glob.glob(os.path.join(ROOT, "raw/pin_matchups/*")))[-days:]:
        for f in sorted(glob.glob(os.path.join(d, "*.json.gz"))):
            for m in (load_gz(f) or []):
                if m.get("parentId") is not None or m["id"] in mm:
                    continue
                al = {x.get("alignment"): x.get("name") for x in (m.get("participants") or [])}
                if "away" in al and "home" in al:
                    mm[m["id"]] = al
    paths = {}
    for d in sorted(glob.glob(os.path.join(ROOT, "raw/pin_prices/*")))[-days:]:
        for f in sorted(glob.glob(os.path.join(d, "*.json.gz"))):
            ts = os.path.basename(f).replace(".json.gz", "")
            for r in (load_gz(f) or []):
                mid = r.get("matchupId")
                if mid not in mm or r.get("isAlternate") or r.get("period") != 0:
                    continue
                if r.get("type") != "moneyline":
                    continue
                g = mm[mid]
                lim = max([x.get("amount", 0) for x in (r.get("limits") or [])], default=0)
                for p in (r.get("prices") or []):
                    team = g.get(p.get("designation"))
                    if not team or p.get("price") is None:
                        continue
                    key = (g["away"], g["home"], "moneyline", team)
                    seq = paths.setdefault(key, [])
                    if not seq or seq[-1][2] != p["price"]:
                        seq.append((ts, None, p["price"], lim))
    return paths


def fd_moneylines():
    """FanDuel's current full-game moneyline per team, from the newest AN snapshot."""
    fs = sorted(glob.glob(os.path.join(ROOT, "raw/actionnet/*/*.json.gz")))
    if not fs:
        return {}
    j = load_gz(fs[-1]) or {}
    out = {}
    for g in j.get("games", []):
        tm = {t.get("id"): t.get("full_name") or t.get("display_name") for t in (g.get("teams") or [])}
        a, h = tm.get(g.get("away_team_id")), tm.get(g.get("home_team_id"))
        fd = ((g.get("markets") or {}).get("69") or {}).get("event") or {}
        for x in (fd.get("moneyline") or []):
            if x.get("odds") is None:
                continue
            team = h if x.get("side") == "home" else a
            out[(a, h, team)] = {"odds": x["odds"], "st": g.get("start_time")}
    return out


def fd_lobby():
    """FanDuel's OWN lobby lines (props/<day>/<ts>.jsonl.gz, written by the props
    collector): {(game, market, side): (value, odds, ts)} for the main spread, total and
    moneyline. Preferred over the Action Network FanDuel row, which on 12-13 lagged the
    lobby by up to 2 points (NYG@SEA AN -7.5 vs lobby -9.5; BUF@GB AN 49.5 vs lobby
    51.5) and made three PIN-GAP hits look live when FanDuel had already caught up."""
    fs = sorted(glob.glob(os.path.join(ROOT, "props/*/*.jsonl.gz")))
    if not fs:
        return {}
    out = {}
    try:
        with gzip.open(fs[-1], "rt") as f:
            for line in f:
                r = json.loads(line)
                if r.get("s") != "ACTIVE" or r.get("mt", "").startswith("ALTERNATE"):
                    continue
                mn, g, run = r.get("mn"), r.get("g"), r.get("r")
                if mn == "Spread" and r.get("mt") == "MATCH_HANDICAP_(2-WAY)":
                    out[(g, "spread", run)] = (r.get("h"), r.get("o"), r.get("t"))
                elif mn == "Total Points":
                    out[(g, "total", (run or "").lower())] = (r.get("h"), r.get("o"), r.get("t"))
                elif mn == "Moneyline":
                    out[(g, "moneyline", run)] = (None, r.get("o"), r.get("t"))
    except Exception as e:
        print(f"warning: FanDuel lobby unreadable: {e}", file=sys.stderr)
    return out


def scan(now=None):
    w = _watch()
    now = now or dt.datetime.now(dt.timezone.utc)
    hist, names, _ = w.fd_series()
    abbr = {v: k for k, v in names.items()}
    pin = w.pin_series()
    pin.update(pin_moneylines())
    fdml = fd_moneylines()
    lobby = fd_lobby()
    hits = []
    for (away, home, mk, side), seq in pin.items():
        if len(seq) < 2:
            continue
        A, H = abbr.get(away), abbr.get(home)
        # FanDuel current for this exact side; this also restricts to games not yet started
        if mk == "moneyline":
            f = fdml.get((away, home, side))
            if not f:
                continue
            ko = f["st"]
            fd_val, fd_odds = None, f["odds"]
        else:
            fk = (A, H, mk, side if mk == "total" else abbr.get(side))
            d = hist.get(fk)
            if not d:
                continue
            last = d[max(d)]
            ko, fd_val, fd_odds = last.get("st"), last["v"], last.get("odds")
        try:
            if dt.datetime.fromisoformat(ko.replace("Z", "+00:00")) <= now:
                continue
        except Exception:
            continue
        lb = lobby.get((f"{away} @ {home}", mk, side))
        src = "AN"
        if lb and lb[1] is not None:
            fd_odds = lb[1]
            if mk != "moneyline" and lb[0] is not None:
                fd_val = lb[0]
            src = "lobby"

        first, cur = seq[0], seq[-1]
        if mk == "moneyline":
            p0, p1 = implied(first[2]), implied(cur[2])
            move = p1 - p0                        # >0: this team got MORE likely at Pinnacle
            if move < ML_MOVE:
                continue
            path_vals = [implied(x[2]) for x in seq]
            live = p1 >= max(path_vals) - 1e-9
            gap = p1 - implied(fd_odds)           # >0: FanDuel prices this team cheaper
            num = f"{first[2]:+d} -> {cur[2]:+d}"
            fd_str = f"{fd_odds:+d}"
        elif mk == "total":
            move = cur[1] - first[1]
            if abs(move) < PT_MOVE:
                continue
            toward = "over" if move > 0 else "under"
            if side != toward:
                continue                          # report each total once, on the side it moved to
            vals = [x[1] for x in seq]
            live = (cur[1] >= max(vals)) if toward == "over" else (cur[1] <= min(vals))
            gap = (cur[1] - fd_val) if toward == "over" else (fd_val - cur[1])
            move = abs(move)
            num = f"{first[1]:g} -> {cur[1]:g}"
            fd_str = f"{fd_val:g} ({fd_odds:+d})" if fd_odds is not None else f"{fd_val:g}"
        else:                                     # spread, keyed by team; fewer points = money on team
            move = first[1] - cur[1]
            if move < PT_MOVE:
                continue
            vals = [x[1] for x in seq]
            live = cur[1] <= min(vals)
            gap = fd_val - cur[1]                 # FanDuel gives this team more points than Pinnacle
            num = f"{first[1]:+g} -> {cur[1]:+g}"
            fd_str = f"{fd_val:+g} ({fd_odds:+d})" if fd_odds is not None else f"{fd_val:+g}"
        age_h = (now - ts_dt(cur[0])).total_seconds() / 3600
        hits.append({
            "game": f"{away} @ {home}", "market": mk, "side": side, "kickoff": ko,
            "pin_path": num, "pin_now": cur[1] if mk != "moneyline" else cur[2],
            "pin_limit": cur[3], "pin_changes": len(seq) - 1,
            "last_change": cur[0], "hours_since": round(age_h, 1),
            "move": round(move, 3), "live": bool(live), "fresh": age_h <= FRESH_H,
            "gap": round(gap, 3), "fd_now": fd_str, "fd_val": fd_val, "fd_odds": fd_odds,
            "fd_src": src,
        })
    # GAP ONLY: Pinnacle and FanDuel disagree by >= 1 point with no move inside the held
    # window (the move happened earlier, e.g. PIT@JAX: Pinnacle 38 all window, FanDuel
    # 39.5). Reported so it is never invisible; not added to the card as PIN-GAP.
    seen = {(h["game"], h["market"]) for h in hits}
    for (away, home, mk, side), seq in pin.items():
        if mk == "moneyline" or (f"{away} @ {home}", mk) in seen:
            continue
        A, H = abbr.get(away), abbr.get(home)
        d = hist.get((A, H, mk, side if mk == "total" else abbr.get(side)))
        if not d:
            continue
        last = d[max(d)]
        try:
            if dt.datetime.fromisoformat(last["st"].replace("Z", "+00:00")) <= now:
                continue
        except Exception:
            continue
        cur = seq[-1]
        lb = lobby.get((f"{away} @ {home}", mk, side))
        if lb and lb[0] is not None:
            last = dict(last, v=lb[0], odds=lb[1])
        if mk == "total":
            gap = (cur[1] - last["v"]) if side == "over" else (last["v"] - cur[1])
        else:
            gap = last["v"] - cur[1]
        if gap < 1:
            continue
        age_h = (now - ts_dt(cur[0])).total_seconds() / 3600
        hits.append({
            "game": f"{away} @ {home}", "market": mk, "side": side, "kickoff": last["st"],
            "pin_path": f"{cur[1]:g} (no move in window)", "pin_now": cur[1],
            "pin_limit": cur[3], "pin_changes": len(seq) - 1, "last_change": cur[0],
            "hours_since": round(age_h, 1), "move": 0.0, "live": True, "fresh": False,
            "gap": round(gap, 3), "fd_now": f"{last['v']:g} ({last.get('odds')})",
            "fd_val": last["v"], "fd_odds": last.get("odds"), "gap_only": True,
        })
        seen.add((f"{away} @ {home}", mk))

    def rank(x):
        return (not x["live"], -(x["gap"] > 0), not x["fresh"], -x["gap"], -x["move"])
    hits.sort(key=rank)
    return hits


def label(h):
    mk, sd = h["market"], h["side"]
    if mk == "total":
        return f"{sd.capitalize()} {h['fd_val']:g} ({h['fd_odds']:+d})"
    if mk == "moneyline":
        return f"{sd} ML {h['fd_odds']:+d}"
    return f"{sd} {h['fd_val']:+g} ({h['fd_odds']:+d})"


def status(h):
    if h.get("gap_only"):
        return "GAP ONLY (old move)"
    if not h["live"]:
        return "SPENT (retraced)"
    if h["gap"] > 0:
        return "FANDUEL BEHIND"
    return "FD caught up"


def write(hits, now):
    stamp = now.strftime("%Y-%m-%d %H:%M UTC")
    md = ["# Pinnacle scan", "",
          f"Generated {stamp} by `pinscan.py` from the raw archive -- independent of the board.",
          "Every live NFL spread, total and moneyline where Pinnacle has moved. "
          "FANDUEL BEHIND = Pinnacle moved and FanDuel's number is still better on that side. "
          "Units of gap: points (spread/total), implied-probability points (moneyline).", "",
          "| status | kickoff (UTC) | game | play at FanDuel | Pinnacle path | limit | gap | last Pin change |",
          "|---|---|---|---|---|---|---|---|"]
    for h in hits:
        gap = f"{h['gap']*100:+.1f}pp" if h["market"] == "moneyline" else f"{h['gap']:+g}"
        md.append(f"| {status(h)}{' FRESH' if h['fresh'] and h['live'] else ''} | {h['kickoff'][5:16]} | "
                  f"{h['game']} | {label(h)} | {h['pin_path']} | ${h['pin_limit']:,} | {gap} | "
                  f"{h['hours_since']}h ago |")
    if not hits:
        md.append("| _none_ | | | | | | | |")
    open(os.path.join(ROOT, "PINSCAN.md"), "w").write("\n".join(md) + "\n")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    json.dump({"generated": stamp, "hits": hits}, open(os.path.join(ROOT, "data/pinscan.json"), "w"), indent=1)


def card_entries(now=None):
    """Hits for cardlog.gen(): LIVE Pinnacle moves where FanDuel is still behind.
    Group PIN-GAP, so they are logged and graded separately from the §8 groups."""
    now = now or dt.datetime.now(dt.timezone.utc)
    out = []
    for h in scan(now):
        if not (h["live"] and h["gap"] > 0) or h.get("gap_only"):
            continue
        a, _, hm = h["game"].partition(" @ ")
        mk = h["market"]
        side = h["side"] if mk == "total" else ("home" if h["side"] == hm else "away")
        out.append({"market": mk, "side": side, "game": h["game"], "kickoff": h["kickoff"],
                    "line": h["fd_val"], "price": h["fd_odds"],
                    "driver": f"pin_gap: Pinnacle {h['pin_path']} (limit ${h['pin_limit']:,}, "
                              f"{h['pin_changes']} changes, last {h['hours_since']}h ago); "
                              f"FanDuel {h['fd_now']}, gap {h['gap']:+g}",
                    "why_lean": "PIN-GAP group (pinscan.py, frozen 2026-12-13): Pinnacle moved, "
                                "FanDuel behind. Graded separately from §8."})
    return out


if __name__ == "__main__":
    now = dt.datetime.now(dt.timezone.utc)
    hits = scan(now)
    if "--json" in sys.argv:
        print(json.dumps(hits, indent=1))
    else:
        write(hits, now)
        live = [h for h in hits if h["live"] and h["gap"] > 0]
        print(f"pinscan: {len(hits)} Pinnacle moves, {len(live)} live with FanDuel behind", file=sys.stderr)
        for h in live:
            print(f"  {h['game']:44} {label(h):34} Pin {h['pin_path']:>14}  gap {h['gap']:+g}", file=sys.stderr)
