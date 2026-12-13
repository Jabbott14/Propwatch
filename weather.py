"""Game-time weather for NFL games, from Open-Meteo (free, no key).

Why: wind and cold are the best-documented non-market effects on NFL totals -- wind
cuts passing and kicking. Nothing in this repo measured them. This collector gives every
game a weather record so hypotheses.py can test it.

Writes data/weather/nfl.json: {gid: {...}}. Domes and retractable roofs are recorded as
dome=True with no fetch. Finished games use the ARCHIVE API (observed weather); upcoming
games use the FORECAST API. Note the asymmetry when reading results: a graded game's
weather is what actually happened, which is slightly better information than a bettor
had at kickoff. Every record keeps `src` so the two can be split.

Runs in Actions (the Claude workspace cannot reach the internet). Safe to re-run: a game
already fetched from the archive is never fetched again.
"""
import json, os, sys, glob, gzip, datetime as dt, urllib.request, urllib.parse

OUT = "data/weather/nfl.json"

# (lat, lon, dome). Retractable roofs count as dome: they are closed in bad weather.
STADIUMS = {
    "Arizona Cardinals": (33.5276, -112.2626, True),
    "Atlanta Falcons": (33.7554, -84.4008, True),
    "Baltimore Ravens": (39.2780, -76.6227, False),
    "Buffalo Bills": (42.7738, -78.7870, False),
    "Carolina Panthers": (35.2258, -80.8528, False),
    "Chicago Bears": (41.8623, -87.6167, False),
    "Cincinnati Bengals": (39.0955, -84.5161, False),
    "Cleveland Browns": (41.5061, -81.6995, False),
    "Dallas Cowboys": (32.7473, -97.0945, True),
    "Denver Broncos": (39.7439, -105.0201, False),
    "Detroit Lions": (42.3400, -83.0456, True),
    "Green Bay Packers": (44.5013, -88.0622, False),
    "Houston Texans": (29.6847, -95.4107, True),
    "Indianapolis Colts": (39.7601, -86.1639, True),
    "Jacksonville Jaguars": (30.3239, -81.6373, False),
    "Kansas City Chiefs": (39.0489, -94.4839, False),
    "Las Vegas Raiders": (36.0909, -115.1833, True),
    "Los Angeles Chargers": (33.9535, -118.3392, True),
    "Los Angeles Rams": (33.9535, -118.3392, True),
    "Miami Dolphins": (25.9580, -80.2389, False),
    "Minnesota Vikings": (44.9736, -93.2575, True),
    "New England Patriots": (42.0909, -71.2643, False),
    "New Orleans Saints": (29.9511, -90.0812, True),
    "New York Giants": (40.8135, -74.0745, False),
    "New York Jets": (40.8135, -74.0745, False),
    "Philadelphia Eagles": (39.9008, -75.1675, False),
    "Pittsburgh Steelers": (40.4468, -80.0158, False),
    "San Francisco 49ers": (37.4030, -121.9700, False),
    "Seattle Seahawks": (47.5952, -122.3316, False),
    "Tampa Bay Buccaneers": (27.9759, -82.5033, False),
    "Tennessee Titans": (36.1665, -86.7713, False),
    "Washington Commanders": (38.9077, -76.8645, False),
}

HOURLY = "temperature_2m,wind_speed_10m,wind_gusts_10m,precipitation"


def fetch(lat, lon, ko, archive):
    day = ko[:10]
    base = ("https://archive-api.open-meteo.com/v1/archive" if archive
            else "https://api.open-meteo.com/v1/forecast")
    q = urllib.parse.urlencode({
        "latitude": lat, "longitude": lon, "hourly": HOURLY,
        "start_date": day, "end_date": day, "timezone": "UTC",
        "wind_speed_unit": "mph", "temperature_unit": "fahrenheit",
        "precipitation_unit": "inch"})
    with urllib.request.urlopen(f"{base}?{q}", timeout=30) as r:
        d = json.load(r)
    h = d["hourly"]
    hour = ko[11:13]
    # kickoff hour and the two after it: the weather the game is played in
    idx = [i for i, t in enumerate(h["time"]) if t[11:13] >= hour][:3]
    if not idx:
        return None
    avg = lambda k: round(sum(h[k][i] or 0 for i in idx) / len(idx), 1)
    return {"wind_mph": avg("wind_speed_10m"), "gust_mph": avg("wind_gusts_10m"),
            "temp_f": avg("temperature_2m"),
            "precip_in": round(sum(h["precipitation"][i] or 0 for i in idx), 2)}


def upcoming():
    """Upcoming NFL games from the newest Action Network snapshot."""
    fs = sorted(glob.glob("raw/actionnet/*/*.json*"))
    if not fs:
        return []
    p = fs[-1]
    raw = gzip.open(p).read() if p.endswith(".gz") else open(p, "rb").read()
    d = json.loads(raw)
    out = []
    for g in d.get("games", []):
        teams = {t["id"]: t.get("full_name") for t in g.get("teams", [])}
        home = teams.get(g.get("home_team_id"))
        if home and g.get("start_time"):
            out.append({"gid": str(g["id"]), "home": home, "kickoff": g["start_time"]})
    return out


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    have = json.load(open(OUT)) if os.path.exists(OUT) else {}
    games = [{"gid": g["gid"], "home": g["home"], "kickoff": g["kickoff"]}
             for g in json.load(open("nfl/graded/games.json"))]
    try:
        games += upcoming()
    except Exception as e:
        print(f"warning: upcoming games unreadable: {e}", file=sys.stderr)
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    n_new = n_fail = 0
    for g in games:
        st = STADIUMS.get(g["home"])
        if not st:
            print(f"warning: no stadium for {g['home']}", file=sys.stderr)
            continue
        lat, lon, dome = st
        ko = g["kickoff"]
        prev = have.get(g["gid"])
        if dome:
            have[g["gid"]] = {"dome": True, "kickoff": ko, "src": "dome"}
            continue
        archive = ko[:10] < (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)).strftime("%Y-%m-%d")
        if prev and prev.get("src") == "archive":
            continue
        try:
            w = fetch(lat, lon, ko, archive)
        except Exception as e:
            n_fail += 1
            print(f"warning: {g['gid']} {g['home']} {ko}: {e}", file=sys.stderr)
            continue
        if w:
            have[g["gid"]] = {"dome": False, "kickoff": ko, "src": "archive" if archive else "forecast",
                              "fetched": now, **w}
            n_new += 1
    json.dump(have, open(OUT, "w"), indent=1, sort_keys=True)
    print(f"weather: {len(have)} games held, {n_new} fetched, {n_fail} failed", file=sys.stderr)
    # A run where every fetch failed must be visible, not green.
    if n_fail and not n_new:
        sys.exit(1)


if __name__ == "__main__":
    main()
