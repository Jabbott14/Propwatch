"""NFL touchdown scorers per finished game, from ESPN's public site API (no key).

Why (2026-12-15): every play on a card is now logged, TD scorers included, but
nfl/graded/props.json only records a player's anytime-TD result when that player's
market carried a signal call. 10 of 11 TD picks from the 12-13/12-14 cards had no record
there and could never settle. This collects the scorers themselves.

Writes data/td_scorers.json: {"<Away> @ <Home>": {"kickoff": iso, "scorers": {name: n}}}.
A rushing, receiving or return TD counts; the passer on a TD pass does not.
Runs in Actions (the Claude workspace cannot reach ESPN). Idempotent: a game already
recorded as final is never fetched again.
"""
import json, os, re, sys, datetime as dt, urllib.request

OUT = "data/td_scorers.json"
SB = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?dates={d}"
SUM = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event={e}"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 propwatch"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


# "Bhayshul Tuten 5 Yd Run (Cam Little Kick)" / "Jakobi Meyers 12 Yd pass from Mason Rudolph"
# / "Keisean Nixon 98 Yd Kickoff Return" / "Josh Allen 1 Yd Run"
TD_RE = re.compile(r"^(?P<name>.+?)\s+\d+\s+(?:Yd|Yard|Yds)\b", re.I)


def scorers(summary):
    out = {}
    for p in summary.get("scoringPlays") or []:
        ty = ((p.get("scoringType") or {}).get("name") or "").lower()
        txt = p.get("text") or ""
        if "touchdown" not in ty and "TD" not in txt.upper():
            continue
        m = TD_RE.match(txt.strip())
        if not m:
            print(f"warning: unparsed scoring play: {txt!r}", file=sys.stderr)
            continue
        name = m.group("name").strip()
        out[name] = out.get(name, 0) + 1
    return out


def main():
    os.makedirs("data", exist_ok=True)
    have = json.load(open(OUT)) if os.path.exists(OUT) else {}
    today = dt.datetime.now(dt.timezone.utc).date()
    n_new = 0
    for back in range(0, 10):
        d = (today - dt.timedelta(days=back)).strftime("%Y%m%d")
        try:
            sb = get(SB.format(d=d))
        except Exception as e:
            print(f"warning: scoreboard {d}: {e}", file=sys.stderr)
            continue
        for ev in sb.get("events") or []:
            comp = (ev.get("competitions") or [{}])[0]
            if not (comp.get("status") or {}).get("type", {}).get("completed"):
                continue
            teams = {c.get("homeAway"): (c.get("team") or {}).get("displayName")
                     for c in comp.get("competitors") or []}
            key = f"{teams.get('away')} @ {teams.get('home')}"
            if key in have and have[key].get("final"):
                continue
            try:
                s = scorers(get(SUM.format(e=ev["id"])))
            except Exception as e:
                print(f"warning: summary {key}: {e}", file=sys.stderr)
                continue
            have[key] = {"kickoff": ev.get("date"), "final": True, "scorers": s}
            n_new += 1
    json.dump(have, open(OUT, "w"), indent=1, sort_keys=True)
    print(f"td_scorers: {len(have)} games held, {n_new} new", file=sys.stderr)


if __name__ == "__main__":
    main()
