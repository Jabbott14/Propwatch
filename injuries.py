"""NFL injury report snapshots from ESPN's public site API (no key).

Why: the line-movement signals cannot tell a sharp move from a news move. A total that
drops two points because the starting QB was ruled out is not "Pinnacle leading" -- it is
the whole market reacting to public news. Nothing in this repo knew who was injured.

What it does, every run:
  * fetches the league-wide injury list,
  * stores the RAW payload (gzip) so a better parser can be run later over history,
  * writes a compact snapshot data/injuries/nfl/<day>/<HHMM>Z.json,
  * writes data/injuries/nfl_latest.json and INJURIES.md (Out / Doubtful / Questionable,
    starting-calibre positions first) for the card.

There is no history before the first run: ESPN serves the CURRENT report only. So every
hypothesis built on this is forward-only by construction, which is the honest kind.
Runs in Actions; the Claude workspace cannot reach ESPN.
"""
import json, os, sys, gzip, datetime as dt, urllib.request

URL = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"
ROOT = "data/injuries/nfl"
KEY_POS = ("QB", "RB", "WR", "TE", "OT", "T", "LT", "RT", "C", "G", "K")
SEVERE = ("Out", "Doubtful", "Injured Reserve", "Questionable")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 propwatch"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def parse(d):
    """-> list of {team, player, pos, status, detail, date}. Defensive: ESPN shapes vary."""
    out = []
    for team in d.get("injuries", []) or []:
        tname = team.get("displayName") or (team.get("team") or {}).get("displayName")
        for inj in team.get("injuries", []) or []:
            a = inj.get("athlete") or {}
            pos = (a.get("position") or {}).get("abbreviation")
            out.append({
                "team": tname,
                "player": a.get("displayName"),
                "pos": pos,
                "status": inj.get("status") or (inj.get("type") or {}).get("description"),
                "detail": inj.get("shortComment") or (inj.get("details") or {}).get("type"),
                "date": inj.get("date"),
            })
    return out


def main():
    now = dt.datetime.now(dt.timezone.utc)
    stamp = now.strftime("%Y-%m-%dT%H%MZ")
    day = now.strftime("%Y-%m-%d")
    raw = get(URL)
    d = json.loads(raw)
    rows = parse(d)
    # Rule 4: an empty parse is evidence about the parser first. Fail loudly.
    if not rows:
        print(f"ERROR: parsed 0 injuries; top-level keys {list(d)[:8]}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(f"{ROOT}/{day}", exist_ok=True)
    os.makedirs("raw/espn_injuries", exist_ok=True)
    with gzip.open(f"raw/espn_injuries/{stamp}.json.gz", "wb") as f:
        f.write(raw)
    snap = {"fetched": now.isoformat(), "n": len(rows), "rows": rows}
    json.dump(snap, open(f"{ROOT}/{day}/{stamp}.json", "w"))
    json.dump(snap, open("data/injuries/nfl_latest.json", "w"), indent=1)

    teams = sorted({r["team"] for r in rows if r["team"]})
    key = [r for r in rows if r["pos"] in KEY_POS and (r["status"] or "") in SEVERE]
    order = {s: i for i, s in enumerate(SEVERE)}
    key.sort(key=lambda r: (r["team"] or "", order.get(r["status"], 9), KEY_POS.index(r["pos"])))
    md = ["# NFL injuries", "",
          f"Fetched {now.strftime('%Y-%m-%d %H:%M UTC')} from ESPN. {len(rows)} entries across "
          f"{len(teams)} teams. Offensive skill, line and kicker only; Out / Doubtful / IR / "
          "Questionable.", "",
          "**QBs listed** -- the line moves on these as news, not as sharp money:", ""]
    qbs = [r for r in key if r["pos"] == "QB"]
    md += [f"- {r['team']}: **{r['player']}** -- {r['status']}" + (f" ({r['detail']})" if r['detail'] else "")
           for r in qbs] or ["- none"]
    md += ["", "| team | player | pos | status | detail |", "|---|---|---|---|---|"]
    md += [f"| {r['team']} | {r['player']} | {r['pos']} | {r['status']} | {r['detail'] or ''} |" for r in key]
    open("INJURIES.md", "w").write("\n".join(md) + "\n")
    print(f"injuries: {len(rows)} rows, {len(teams)} teams, {len(qbs)} QBs listed", file=sys.stderr)


if __name__ == "__main__":
    main()
