#!/usr/bin/env python3
"""props.py — the props & periods watch, in code. Writes PROPS_WATCH.{json,md}.

WHY THIS EXISTS
---------------
Props were the reason this project was started, and in five weeks of cards Justin has
never been given one. Two causes, and only the second is fixable here.

The first is that the measured answer has mostly been "don't". Props carry the LARGEST
forward sample in the project -- n=1,359 against ~28 graded forward games on sides --
and `nfl/PROPS_SCORECARD.md` FORWARD/CLOSE reads:

    pin_price  41-116   -27.3%   DROP
    td_steam   15-43     -8.2%   DROP        (anytime-TD steam: the popular one)
    fd_move   371-383    -6.4%   DROP
    pin_value 165-149    -1.8%   no edge
    fd_juice  215-169    -1.2%   no edge     (56.0% hit rate and still loses money)
    pin_lead   47-36     +7.2%   no edge     <-- the only positive cell

So the one defensible prop read is `pin_lead`: Pinnacle has moved and FanDuel has not
yet. That is the PIN LEADING bucket below, and it is the only bucket that is ahead of
the market rather than chasing it. `fd_move` is also 36-24 (+14.1%) at EARLY against
371-383 (-6.4%) at CLOSE, which says WHEN you take a prop move matters more than that
it moved -- a hypothesis on n=60, flagged, not promoted.

The second cause is cost. The props watch ran 5x/day as a scheduled Claude session
that rebuilt every prop series by hand from the archive each run. On 2026-12-04 those
runs started failing with USAGE_LIMIT_REACHED and kept failing. Justin: "I'm just
trying to figure out ways we can minimize using so much of my usage up bc I'm running
out every week." Series building is arithmetic, so it belongs here, in Actions, free.

ENGINE DEFECTS THIS ENCODES
---------------------------
- Defect 7: key series by eventId + market + runner, NEVER by team or player name.
  FanDuel posts next week's board mid-week and a name filter merges two games.
- Defect 6: Pinnacle prop child matchups have NO `designation` field -- filtering on
  it returns zero rows. Join participantId -> participants[].id -> "Over"/"Under",
  and find the prop by `special.description` on the child matchup.
- Defect 3: 1H + 2H + full game moving together is ONE input, not three.

Usage: python3 props.py          # writes PROPS_WATCH.json and PROPS_WATCH.md
"""
import glob
import gzip
import json
import os
import re
import sys
import datetime as dt
from collections import defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(ROOT, "PROPS_WATCH.json")
OUT_MD = os.path.join(ROOT, "PROPS_WATCH.md")

# Pinnacle risks $75,000 on an NFL side and $1,000-$3,000 on a prop at kickoff,
# $250-$500 earlier in the week. The sharpest book in the world is telling you it is
# 25-75x less confident in its own prop number. Never size a prop like a side.
PROP_LIMIT_NOTE = ("Pinnacle risks $1,000-$3,000 on a prop at kickoff vs $75,000 on a "
                   "side. A weak reference -- say so when leaning on it.")

FWD = {  # nfl/PROPS_SCORECARD.md FORWARD/CLOSE, 2026-12-24, n=2284. Regenerate if it moves.
    "pin_lead": "75-71, -3.7% (no edge; was 47-36 +7.2% at n=1359)",
    "fd_move": "646-622, -2.9% at CLOSE / 66-42, +17.0% at EARLY (PROMOTE, z~2.1)",
    "fd_juice": "361-280, +0.3% (56.3% hit rate, flat money)",
    "pin_value": "277-300, -10.6% DROP",
    "pin_price": "75-195, -19.3% DROP",
    "td_steam": "26-66, -2.8%",
}


def load_gz(p):
    try:
        with gzip.open(p, "rt") as fh:
            return json.load(fh)
    except Exception:
        return None


def imp(o):
    """American odds -> implied probability."""
    if o is None:
        return None
    return (100.0 / (o + 100.0)) if o > 0 else (-o / (-o + 100.0))


def week_dirs(base, days=7):
    return sorted(glob.glob(os.path.join(ROOT, base, "*")))[-days:]


def fd_series(days=7):
    """FanDuel prop/period series keyed by (eventId, marketType, runner, handicap-less).

    Records only CHANGES, so a static market does not bloat the path. A handicap and a
    price are tracked together: a number that holds while its juice moves 12+ cents is
    `fd_juice`, a different thing from the number moving.
    """
    ser = defaultdict(list)
    meta = {}
    seen = {}          # last snapshot each market was ACTIVE in, changed or not
    for d in week_dirs("props", days):
        for f in sorted(glob.glob(os.path.join(d, "*.jsonl.gz"))):
            try:
                fh = gzip.open(f, "rt")
            except Exception:
                continue
            with fh:
                for line in fh:
                    try:
                        r = json.loads(line)
                    except Exception:
                        continue
                    if r.get("s") != "ACTIVE":
                        continue
                    key = (r.get("e"), r.get("mt"), r.get("r"))
                    if None in key:
                        continue
                    meta[key] = {"game": r.get("g"), "market": r.get("mn"),
                                 "runner": r.get("r"), "mt": r.get("mt")}
                    seen[key] = r.get("t")
                    seq = ser[key]
                    pt = (r.get("t"), r.get("h"), r.get("o"))
                    if not seq or seq[-1][1:] != pt[1:]:
                        seq.append(pt)
    for key, t in seen.items():
        meta[key]["seen"] = t
    return ser, meta


def pin_props(days=7):
    """Pinnacle prop numbers by description, across snapshots.

    Child matchups carry the prop in `special.description` and their participants are
    named "Over"/"Under" with ids. Price rows reference those ids, and have NO
    `designation` -- engine defect 6. Matchups are read from every snapshot because an
    id in an older prices file may be absent from the newest matchups file.
    """
    part, desc, parent, games = {}, {}, {}, {}
    for d in week_dirs("raw/pin_matchups", days):
        for f in sorted(glob.glob(os.path.join(d, "*.json.gz"))):
            for m in (load_gz(f) or []):
                if m.get("parentId") is None:
                    al = {x.get("alignment"): x.get("name")
                          for x in (m.get("participants") or [])}
                    if al.get("away") and al.get("home"):
                        games[m["id"]] = f"{al['away']} @ {al['home']}"
                    continue
                sp = m.get("special") or {}
                dsc = sp.get("description")
                if not dsc:
                    continue
                desc[m["id"]] = dsc
                parent[m["id"]] = m.get("parentId")
                for p in (m.get("participants") or []):
                    part[p["id"]] = (m["id"], p.get("name"))

    ser = defaultdict(list)
    for d in week_dirs("raw/pin_prices", days):
        for f in sorted(glob.glob(os.path.join(d, "*.json.gz"))):
            ts = os.path.basename(f).replace(".json.gz", "")
            for r in (load_gz(f) or []):
                mid = r.get("matchupId")
                if mid not in desc:
                    continue
                lim = max([x.get("amount", 0) for x in (r.get("limits") or [])],
                          default=0)
                for p in (r.get("prices") or []):
                    pid = p.get("participantId")
                    side = None
                    if pid in part:
                        side = part[pid][1]
                    elif p.get("designation"):
                        side = p["designation"].title()
                    if side not in ("Over", "Under"):
                        continue
                    # keyed by GAME too (2026-12-24): a description such as
                    # "C.J. Stroud Total Passing Yards" recurs every week, and without
                    # the game last week's closing number and this week's opener were
                    # one series -- the new week's first posting read as a "move".
                    k = (games.get(parent.get(mid)), desc[mid], side)
                    seq = ser[k]
                    pt = (ts, p.get("points"), p.get("price"), lim)
                    if not seq or seq[-1][1:3] != pt[1:3]:
                        seq.append(pt)
    return ser


def _norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


# FanDuel stat suffix ("<Player> - Receiving Yds") -> Pinnacle's description suffix.
# Only stats both books price as a player over/under. Exact, not substring.
FD_TO_PIN_STAT = {
    "receiving yds": "total receiving yards",
    "rushing yds": "total rushing yards",
    "passing yds": "total passing yards",
    "passing tds": "total touchdown passes",
    "total receptions": "total receptions",
}


def match_pin(meta_row, pin, fd_h):
    """Find the Pinnacle series for a FanDuel prop. Name-based by necessity -- the two
    feeds share no id -- so it requires the SAME GAME, an EXACT "<player> <stat>"
    description, and a similar number. A miss returns None rather than a wrong match.
    An empty result here is evidence about the JOIN.

    History, each caught by a number being absurd:
    - "Cooper Kupp Most Receiving Yards" (game leader, handicap 0) once joined
      Pinnacle's "Kupp Total Receiving Yards 26.5": 6 of 6 PIN LEADING, all false.
    - Until 2026-12-24 the join was a SUBSTRING test on the runner. FanDuel's O/U
      runners read "C.J. Stroud Over", which never appears in Pinnacle's text, so NO
      real over/under prop ever joined. What did join were handicap-0 scorer, drive and
      leader markets whose runner is a bare name ("6th Touchdown Scorer" -> Pinnacle
      "Touchdowns 0.5"), across games, because Pinnacle's key carried no game. On
      2026-12-24 that was 48 of 48 PIN LEADING entries, 40 of them finished games.
    """
    if fd_h is None or fd_h == 0:
        return None, None
    mkt = meta_row.get("market") or ""
    if " - " not in mkt:
        return None, None
    player, stat = mkt.split(" - ", 1)
    pstat = FD_TO_PIN_STAT.get(_norm(stat))
    if not pstat:
        return None, None
    want = _norm(player) + " " + pstat
    game = meta_row.get("game")
    best = {}
    for (g, dsc, side), seq in pin.items():
        if g != game or _norm(dsc) != want:
            continue
        pts = [x[1] for x in seq if x[1] is not None]
        if not pts:
            continue
        if abs(pts[-1] - fd_h) > max(1.5, 0.15 * abs(pts[-1])):
            continue                      # numbers disagree -> not the same market
        best[side] = seq
    if not best:
        return None, None
    return best.get("Over"), best.get("Under")


MOVE_WINDOW_H = 3.0      # "since the previous run" -- the props task fires every 2-3h
LEAD_WINDOW_H = 8.0      # Pinnacle leads by hours, not days
JUICE_PP = 3.0           # ~18 cents at -110


def _hours_ago(ts, now):
    """`2026-12-07T2052Z` -> hours before `now`. Returns None if unparseable."""
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})T(\d{2})(\d{2})Z", ts or "")
    if not m:
        return None
    y, mo, d, hh, mm = (int(x) for x in m.groups())
    t = dt.datetime(y, mo, d, hh, mm, tzinfo=dt.timezone.utc)
    return (now - t).total_seconds() / 3600.0


def _in_window(seq, now, hours):
    """The sub-path of `seq` inside the last `hours`, plus the last point before it so
    a change AT the window edge is still visible."""
    # 0 <= age <= hours. Without the lower bound a replay at a past moment also
    # admitted every point AFTER it (negative age passes `<= hours`), which put 758
    # markets in MOVING on a Sunday replay against 48 live. The bound is also what
    # makes a replay honest: it cannot see the future.
    idx = [i for i, p in enumerate(seq)
           if 0 <= (_hours_ago(p[0], now) if _hours_ago(p[0], now) is not None
                    else 1e9) <= hours]
    if not idx:
        return []
    i0 = max(0, idx[0] - 1)
    return seq[i0:]


def classify(seq, pin_over, pin_under, now):
    """Bucket one market, measuring movement over a RECENT WINDOW, not the whole week.

    Measuring across the week flagged 4,380 of 9,953 markets -- a watch that flags 44%
    of the board is a description, not a signal, the same failure as a conviction rule
    that promotes 13 of 15 qualifiers. Over seven days almost every prop moves at least
    once, so "it moved" carries no information; "it moved since the last run" does, and
    that is what the task's own MOVING NOW bucket always meant.

    RETRACED is deliberately judged over the full week: a round trip is a week-scale
    fact and it is the one bucket that kills a play rather than surfacing it.
    """
    # pin_lead first -- Pinnacle moved recently and FanDuel has not. The only positive
    # forward cell (47-36, +7.2%), and the only read that is ahead of the market.
    fd_win = _in_window(seq, now, LEAD_WINDOW_H)
    fd_flat_recent = len(fd_win) < 2 or fd_win[0][1] == fd_win[-1][1]
    # 2026-12-29 (weekly review): "FanDuel flat" is not "FanDuel behind". A FanDuel number
    # that was ALREADY at Pinnacle's new number (or past it) is flat too, and was flagged
    # PIN LEADING with nothing left to take -- 52 such props on 2026-12-25. Pinnacle must
    # have moved p0 -> p1 and FanDuel's current number must still sit on the p0 side of p1.
    fd_now = seq[-1][1] if seq else None
    for ps in (pin_over, pin_under):
        pw = _in_window(ps or [], now, LEAD_WINDOW_H)
        if len(pw) >= 2:
            pts = [x[1] for x in pw if x[1] is not None]
            if len(set(pts)) > 1 and fd_flat_recent:
                p0, p1 = pts[0], pts[-1]
                if fd_now is not None and p1 != p0 and (p1 - p0) * (p1 - fd_now) > 0:
                    return "PIN LEADING"

    hs = [x[1] for x in seq if x[1] is not None]
    if len(hs) >= 2:
        h0, h1 = hs[0], hs[-1]
        ext = max(hs) if h1 > h0 else min(hs)
        if h1 != ext and h0 != h1:
            return "RETRACED"          # went out and came back -- a finished move

    mv = _in_window(seq, now, MOVE_WINDOW_H)
    if len(mv) >= 2:
        if mv[0][1] != mv[-1][1]:
            return "MOVING"
        dp = ((imp(mv[-1][2]) or 0) - (imp(mv[0][2]) or 0)) * 100.0
        if abs(dp) >= JUICE_PP:
            return "HELD, JUICE DRIFTING"
    return "NO MOVE"


def main():
    NOW = dt.datetime.now(dt.timezone.utc)
    if len(sys.argv) > 1 and sys.argv[1].startswith("--at="):
        # Replay the detector at a past moment, to check an empty bucket is really
        # empty rather than broken. Rule 4: an empty filter is evidence about the
        # filter first. Format: --at=2026-12-06T1500Z
        NOW = dt.datetime.strptime(sys.argv[1][5:], "%Y-%m-%dT%H%MZ").replace(
            tzinfo=dt.timezone.utc)
        print(f"REPLAY at {NOW:%Y-%m-%dT%H:%MZ}", file=sys.stderr)
    ser, meta = fd_series()
    pin = pin_props()
    now = NOW.strftime("%Y-%m-%dT%H:%MZ")
    buckets = defaultdict(list)
    pin_hits = 0
    for key, seq in ser.items():
        m = meta.get(key) or {}
        po, pu = match_pin(m, pin, seq[-1][1])
        # 2026-12-24: Pinnacle prop series are keyed by description, which carries no
        # game, so a player's THIS-week Pinnacle move also joined LAST week's finished
        # FanDuel market (40 of 48 PIN LEADING entries were 12-20/21 games). A market
        # FanDuel no longer lists cannot be "Pinnacle moved, FanDuel has not".
        sa = _hours_ago(m.get("seen"), NOW)
        if sa is None or sa > 2.0:
            po = pu = None
        if po or pu:
            pin_hits += 1
        b = classify(seq, po, pu, NOW)
        if b == "NO MOVE":
            continue
        lim = 0
        for ps in (po, pu):
            if ps:
                lim = max(lim, ps[-1][3] or 0)
        buckets[b].append({
            "game": m.get("game"), "market": m.get("market"), "runner": m.get("runner"),
            "open": seq[0][1], "open_odds": seq[0][2],
            "now": seq[-1][1], "now_odds": seq[-1][2],
            "changes": len(seq), "first": seq[0][0], "last": seq[-1][0],
            "pin_over": (po[-1][1] if po else None), "pin_under": (pu[-1][1] if pu else None),
            "pin_limit": lim or None,
        })

    order = ["PIN LEADING", "MOVING", "HELD, JUICE DRIFTING", "RETRACED"]
    out = {"generated": now, "markets_tracked": len(ser),
           "pinnacle_joined": pin_hits,
           "counts": {k: len(buckets.get(k, [])) for k in order}}
    out["buckets"] = {k: sorted(buckets.get(k, []),
                                key=lambda r: -(r["changes"] or 0))[:60] for k in order}
    with open(OUT_JSON, "w") as fh:
        json.dump(out, fh, indent=1, default=str)

    L = [f"# Propwatch props & periods watch", "",
         f"Generated {now} by `props.py` in GitHub Actions. No Claude session.", "",
         f"{len(ser)} FanDuel prop/period markets tracked this week; "
         f"{pin_hits} joined to a Pinnacle number.", "",
         "**Forward records (n=1,359, PROPS_SCORECARD FORWARD/CLOSE):**"]
    for k, v in FWD.items():
        L.append(f"- `{k}` {v}")
    L += ["", f"**{PROP_LIMIT_NOTE}**", "",
          "`PIN LEADING` was the only bucket backed by a positive forward cell; as of 2026-12-24 `pin_lead` is 75-71, -3.7%. "
          "A RETRACED market is a finished move, not a signal.", "", "```"]
    for b in order:
        rows = out["buckets"][b]
        L.append(f"## {b} ({out['counts'][b]})")
        if not rows:
            L.append("   none")
        for r in rows:
            L.append(f"   {str(r['game'])[:34]:34} {str(r['market'])[:30]:30} "
                     f"{str(r['runner'])[:22]:22} {r['open']} ({r['open_odds']}) -> "
                     f"{r['now']} ({r['now_odds']})  pin O/U {r['pin_over']}/"
                     f"{r['pin_under']}  lim {r['pin_limit']}  {r['changes']} chg")
        L.append("")
    L.append("```")
    with open(OUT_MD, "w") as fh:
        fh.write("\n".join(L) + "\n")
    print(f"tracked {len(ser)} markets, pinnacle joined {pin_hits}, "
          f"buckets { {k: out['counts'][k] for k in order} }")
    return 0


if __name__ == "__main__":
    sys.exit(main())
