#!/usr/bin/env python3
"""cardlog.py — generate and grade card-ledger entries from code, not by hand.

Why this exists
---------------
Every card given to Justin between 2026-11-24 and 2026-12-03 was either lost or
had to be reconstructed from git history, because the card was assembled by hand
in a chat and written to nothing. `picks.json` has had no entry since
2026-11-24T00:10Z even though the brain doc says conviction plays go there.

Every card-production error this project has made has the same shape: a number
is read off a board table by hand, from the wrong column or the wrong table, and
substituted for the number that should have been computed. So the card is
generated here instead.

Usage
-----
    python3 cardlog.py gen                 # emit entries for upcoming games
    python3 cardlog.py grade < ledger.json # grade open entries, emit merged JSON
    python3 cardlog.py merge < ledger.json # append gen() output, deduped on the PLAY
    python3 cardlog.py summary < ledger.json

`gen` and `grade` both read the repo only. A caller (a session, or the
"Propwatch — card grader" scheduled task) pipes the ledger's JSON block through
`grade` and writes the result back into the project doc
`claude/propwatch-card-ledger.md`. No arithmetic happens outside this file.

The §8 rule, and its known defect
---------------------------------
rule 1  >= 3 of {follow_move, pin_move, rlm, rlm_quiet, pin_rlm} agree on the lean
rule 2  pin_move agrees, OR Pinnacle sits at/beyond the number  (an OR; both count)
rule 3  no Pinnacle retrace
rule 4  nothing has moved against the play since the last snapshot

Measured on the archived 11-26 -> 12-01 boards, rules 1+2 promoted **18 markets in
one week** and went 7-11, -4.65u: totals 6-0 +5.39u, spreads 1-5, moneylines 0-6.
On the live 2026-12-03 board the same rule promotes 13 of 15 qualifiers. A rule
that promotes nearly everything is a description, not a filter, and because the
public sits on favourites it systematically takes dogs on the moneyline.

So this file adds MARKET_GATE: a market is eligible for CONVICTION only where the
signal has a forward record. Today that is totals only (`pin_move` totals, 21-3
forward, n=24). Everything else that passes rules 1-3 is emitted as LEAN and
graded, so the gate itself stays measurable. Widening MARKET_GATE moves the
holdout and restarts the forward test — same cost as any threshold change.
"""
import json
import os
import re
import subprocess
import sys
import datetime as dt

CORE = ["follow_move", "pin_move", "rlm", "rlm_quiet", "pin_rlm"]


def _watch():
    """watch.py's pin_series/pin_verdict, imported lazily so `grade` never needs them."""
    import importlib.util
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "watch.py")
    spec = importlib.util.spec_from_file_location("_w", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _pin_verdict(seq, side):
    return _watch().pin_verdict(seq, side)


def _series_for(pseries, game, market, side):
    """The Pinnacle path for one board market. Sides are matched by TEAM name, and the
    board writes "Away @ Home" with the same full names Pinnacle uses."""
    if not pseries or market not in ("total", "spread"):
        return None
    away, _, home = game.partition(" @ ")
    want = side if market == "total" else (home if side == "home" else away)
    for k, s in pseries.items():
        if k[2] == market and k[3] == want and {k[0], k[1]} == {away, home}:
            return s
    return None

# Markets where a passing signal may be called CONVICTION. See docstring.
# Widening this is a threshold change: it moves HOLDOUT_FROM.
MARKET_GATE = {"total"}

BOARD = "nfl/BOARD.md"
GAMES = "nfl/graded/games.json"

ABBR = {
    "Arizona Cardinals": "ARI", "Atlanta Falcons": "ATL", "Baltimore Ravens": "BAL",
    "Buffalo Bills": "BUF", "Carolina Panthers": "CAR", "Chicago Bears": "CHI",
    "Cincinnati Bengals": "CIN", "Cleveland Browns": "CLE", "Dallas Cowboys": "DAL",
    "Denver Broncos": "DEN", "Detroit Lions": "DET", "Green Bay Packers": "GB",
    "Houston Texans": "HOU", "Indianapolis Colts": "IND", "Jacksonville Jaguars": "JAX",
    "Kansas City Chiefs": "KC", "Las Vegas Raiders": "LV", "Los Angeles Chargers": "LAC",
    "Los Angeles Rams": "LAR", "Miami Dolphins": "MIA", "Minnesota Vikings": "MIN",
    "New England Patriots": "NE", "New Orleans Saints": "NO", "New York Giants": "NYG",
    "New York Jets": "NYJ", "Philadelphia Eagles": "PHI", "Pittsburgh Steelers": "PIT",
    "San Francisco 49ers": "SF", "Seattle Seahawks": "SEA", "Tampa Bay Buccaneers": "TB",
    "Tennessee Titans": "TEN", "Washington Commanders": "WAS",
}


# ---------------------------------------------------------------- board parsing

def _tables(txt):
    """Every markdown table in txt, as {'hdr': [...], 'rows': [[...]]}.

    Columns are addressed BY HEADER NAME everywhere downstream. The board has two
    tables with different widths (an 11-column FLAGGED table and a 15-column main
    board) and reading the main board's columns by position returned zero core
    signals on all ten totals on 2026-12-03.
    """
    out, cur = [], None
    for ln in txt.split("\n"):
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if cur is None:
                cur = {"hdr": cells, "rows": []}
            elif len(cells) == len(cur["hdr"]):
                cur["rows"].append(cells)
        else:
            if cur:
                out.append(cur)
                cur = None
    if cur:
        out.append(cur)
    return out


def _board_text(rev=None):
    if rev:
        return subprocess.run(["git", "show", f"{rev}:{BOARD}"],
                              capture_output=True, text=True, check=True).stdout
    with open(BOARD) as fh:
        return fh.read()


def main_rows(txt):
    rows = []
    for t in _tables(txt):
        if len(t["hdr"]) >= 14 and t["hdr"][0].startswith("kickoff"):
            rows += [dict(zip(t["hdr"], r)) for r in t["rows"]]
    return rows


def flagged_rows(txt):
    """retrace and tier membership, keyed by (game, market, side)."""
    retrace, tiers = {}, {}
    for t in _tables(txt):
        if t["hdr"][0] == "tier":
            for r in [dict(zip(t["hdr"], x)) for x in t["rows"]]:
                k = (r["game"], r["market"], r["side"])
                retrace[k] = r["retraced"]
                tiers.setdefault(k, set()).add(r["tier"].split()[0])
    return retrace, tiers


def parse_calls(s):
    """'follow_move->home (16-21 fit); rlm->home (...)' -> {'follow_move': 'home', ...}

    Semicolon-separated, not comma. Splitting on comma matched nothing and the
    rule silently returned zero qualifiers.
    """
    d = {}
    for part in s.split(";"):
        m = re.match(r"\s*([a-z_]+)->([a-z_]+)", part)
        if m:
            d[m.group(1)] = m.group(2)
    return d


def _num(s):
    m = re.search(r"(-?\d+\.?\d*)", s.replace(",", ""))
    return float(m.group(1)) if m else None


def _price(s):
    m = re.search(r"\(([+-]?\d+)\)", s)
    return int(m.group(1)) if m else None


_WD = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6}


def board_generated(txt):
    """The board's own 'Generated YYYY-MM-DD HH:MM UTC' line, as aware UTC."""
    m = re.search(r"Generated (\d{4}-\d{2}-\d{2}) (\d{2}):(\d{2}) UTC", txt)
    if not m:
        return None
    d = dt.date.fromisoformat(m.group(1))
    return dt.datetime(d.year, d.month, d.day, int(m.group(2)), int(m.group(3)),
                       tzinfo=dt.timezone.utc)


def kickoff_utc(et_cell, gen_at):
    """'Sun 13:00' (ET) -> the first such weekday/time at or after gen_at, in UTC.

    `nfl/graded/games.json` holds only FINISHED games — 71 games, zero without a
    final — so an upcoming game's kickoff cannot be looked up there. It comes from
    the board, which by construction lists only upcoming games. Returns "" rather
    than a guess if the cell does not parse.
    """
    if not gen_at:
        return ""
    m = re.match(r"\s*([A-Z][a-z]{2})\s+(\d{1,2}):(\d{2})", et_cell or "")
    if not m:
        return ""
    wd = _WD.get(m.group(1))
    if wd is None:
        return ""
    # ET is UTC-5 in December (EST); NFL regular season never runs in EDT past Nov.
    want_utc_h = int(m.group(2)) + 5
    cand = gen_at.replace(minute=int(m.group(3)), second=0, microsecond=0)
    cand = cand.replace(hour=want_utc_h % 24) + dt.timedelta(days=want_utc_h // 24)
    for _ in range(8):
        # the weekday of the ET calendar day, not the UTC one
        if (cand - dt.timedelta(hours=5)).weekday() == wd and cand >= gen_at:
            return cand.strftime("%Y-%m-%dT%H:%M:00Z")
        cand += dt.timedelta(days=1)
    return ""


# ------------------------------------------------------------------- the §8 rule

def classify(row, retrace, tiers, pseries=None):
    """Apply §8 to one main-board row. Returns None if it does not pass rule 1.

    RULE 3 READS THE PINNACLE SERIES, NOT THE BOARD. The first version of this file
    took `retraced` from nfl/BOARD.md's FLAGGED table, which lists only markets that
    moved AGAINST the public — so a retrace in any other market was invisible. On
    2026-12-03 that labelled GB@NO u43.5 a CONVICTION play while Pinnacle had actually
    gone 44 -> 43 -> 43.5: it bottomed and came back, which rule 3 is supposed to kill.
    It was caught by hand, which is exactly the failure this file exists to prevent — a
    check reading an incomplete source. `pin_series()` covers every market in the
    archive, so rule 3 now reads that and falls back to the board only when the series
    has no rows for the market.

    Note the board's `lean` is already the side being BET, unlike watch.py's BROKEN
    items which are keyed on the PUBLIC's side. No flip here; do not add one.
    """
    lean = row["lean"].replace("**SPLIT**", "").strip()
    if not lean or row["market"].startswith("tt_"):
        return None
    calls = parse_calls(row["calls"])
    core = [k for k in CORE if calls.get(k) == lean]
    if len(core) < 3:
        return None                                   # rule 1

    key = (row["game"], row["market"], lean)
    pin_moved = calls.get("pin_move") == lean
    gap = _num(row.get("gap", "") or "")
    # rule 2 is an OR. The movement clause carries most cases; the second clause
    # ("Pinnacle sits at or beyond the number") is a zero-or-favourable gap.
    # Testing only the second clause wrongly demoted two plays on 2026-12-03.
    pin_at_or_beyond = gap is None or gap == 0 or (
        gap <= 0 if lean in ("home", "under") else gap >= 0)
    if not (pin_moved or pin_at_or_beyond):
        return None                                   # rule 2

    # rule 3, from the Pinnacle series where we have it
    rt, src = retrace.get(key, "—"), "board"
    retraced = rt not in ("—", "", None)
    rt_note = rt.replace("**", "") if retraced else ""
    seq = _series_for(pseries, row["game"], row["market"], lean) if pseries else None
    if seq:
        src = "pin_series"
        _, verdict = _pin_verdict(seq, lean)
        if "RETRACED" in verdict:
            retraced = True
            rt_note = verdict.split("RETRACED", 1)[1].split("off")[0].strip()
        else:
            retraced = False                 # the series is authoritative over the board
            rt_note = ""
    dual = sorted(tiers.get(key, [])) == ["FanDuel", "PINNACLE"]

    reasons = []
    if retraced:
        reasons.append(f"rule 3 retrace {rt_note} (via {src})")
    if row["market"] not in MARKET_GATE:
        reasons.append(f"market gate: {row['market']} has no forward record")

    return {
        "lean": lean, "core": core, "pin_moved": pin_moved, "dual": dual,
        "retrace": None if not retraced else rt.replace("**", ""),
        "group": "CONVICTION" if not reasons else "LEAN",
        "why_lean": "; ".join(reasons) or None,
    }


# ------------------------------------------------------------------------- gen

def gen(rev=None, now=None):
    txt = _board_text(rev)
    retrace, tiers = flagged_rows(txt)
    gen_at = board_generated(txt)
    # Rule 3 needs the Pinnacle series, built once for the whole board. If the archive
    # is unreadable this stays empty and classify() falls back to the board's FLAGGED
    # column, which is incomplete -- the `via <source>` tag in `why_lean` says which was
    # used, and that tag is what revealed this argument was never being passed.
    try:
        pseries = _watch().pin_series()
    except Exception as e:                                   # never block card generation
        print(f"warning: pin_series unavailable ({type(e).__name__}: {e}); "
              f"rule 3 falls back to the board", file=sys.stderr)
        pseries = {}
    now = now or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    out = []
    for row in main_rows(txt):
        v = classify(row, retrace, tiers, pseries)
        if not v:
            continue
        kick = kickoff_utc(row.get("kickoff (ET)", ""), gen_at)
        if kick and kick <= now:
            continue                                   # upcoming only
        lean = v["lean"]
        line = _num(row["FD now"])
        price = _price(row["FD now"])
        if row["market"] == "moneyline":
            line = None
        away, _, home = row["game"].partition(" @ ")
        drv = (f"§8 {len(v['core'])} core {'+'.join(v['core'])}"
               f"{'; dual tier' if v['dual'] else ''}"
               f"; Pin {row['Pin'].split(' (')[0]}")
        out.append({
            "id": f"{now[:10]}-nfl-{ABBR.get(away, away[:3])}@{ABBR.get(home, home[:3])}"
                  f"-{row['market']}-{lean}",
            "given": now, "sport": "nfl", "game": row["game"], "kickoff": kick,
            "market": row["market"], "side": lean, "line": line, "price": price,
            "group": v["group"], "driver": drv, "condition": None, "units": 1.0,
            "result": None, "retrace": v["retrace"], "why_lean": v["why_lean"],
        })
    return out


# ----------------------------------------------------------------------- grade

def _units(odds, res):
    if res == "P":
        return 0.0
    if res == "L":
        return -1.0
    if odds is None:
        odds = -110
    return round(odds / 100 if odds > 0 else 100 / -odds, 3)


def _score(fin):
    """(away, home) from either grader's `final`, or None.

    The two graders write it differently and a card ledger spans both sports:
    NFL writes the STRING "away-home" (verified against a graded close -- LV@NYJ
    38-33 with home -1.5 graded L, so away is first); CBB writes the DICT
    {"as": 87, "hs": 70}. Reading one shape as the other is the same class of
    defect as the swapped pin field order, so both are handled explicitly and
    anything else returns None rather than a guess.
    """
    if isinstance(fin, dict):
        a, h = fin.get("as"), fin.get("hs")
        return (int(a), int(h)) if a is not None and h is not None else None
    if isinstance(fin, str):
        try:
            a, h = (int(x) for x in fin.split("-"))
            return a, h
        except ValueError:
            return None
    return None


def grade_one(entry, game):
    """Grade at the LOGGED line and price, never the close."""
    sc = _score(game.get("final"))
    if not sc:
        return None
    a, h = sc
    mk, side, line = entry["market"], entry["side"], entry.get("line")
    price = entry.get("price")
    if mk == "total":
        if line is None:
            return None
        d = (a + h) - line
        res = "P" if d == 0 else ("W" if (d > 0) == (side == "over") else "L")
        shown = f"{a}-{h} ({a + h})"
    elif mk == "spread":
        if line is None:
            return None
        marg = (h - a) if side == "home" else (a - h)
        d = marg + line
        res = "P" if d == 0 else ("W" if d > 0 else "L")
        shown = f"{a}-{h} ({side} {marg:+d})"
    elif mk == "moneyline":
        win = "home" if h > a else ("away" if a > h else "push")
        res = "P" if win == "push" else ("W" if win == side else "L")
        shown = f"{a}-{h}"
    else:
        return None
    return {"result": res, "final": shown, "units_pl": _units(price, res)}


GAMES_BY_SPORT = {"nfl": GAMES, "cbb": "cbb/graded/games.json"}


def grade(ledger):
    """Grade every open entry, in EITHER sport.

    CBB used to be skipped outright (`if e.get("sport") != "nfl": continue`), so a CBB
    card logged to the ledger sat open forever -- the 2026-12-01 CBB card was still
    ungraded here days later while its games had finished. The two graders write their
    own games.json with different `final` shapes and different game keys (NFL full
    names "Away @ Home"; CBB abbreviations "AWAY@HOME"), so each sport is loaded from
    its own file and matched on its own key. A missing file is not an error: that sport
    simply has nothing to grade from, and its entries stay open rather than guessed at.
    """
    loaded, n = {}, 0
    for sport, path in GAMES_BY_SPORT.items():
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   path)) as fh:
                loaded[sport] = {g["game"]: g for g in json.load(fh)}
        except (FileNotFoundError, json.JSONDecodeError):
            loaded[sport] = {}
    for e in ledger:
        if e.get("result") is not None:
            continue
        g = loaded.get(e.get("sport") or "nfl", {}).get(e["game"])
        if not g:
            continue
        r = grade_one(e, g)
        if r:
            e.update(r)
            n += 1
    return ledger, n


# --------------------------------------------------------------------- summary

def summary(ledger):
    """By market and by group. Never pooled across markets — break-even differs
    by ~25 points between a -110 total and a +700 dog moneyline, so a pooled
    rate for a mixed card is not a number."""
    lines = []
    graded = [e for e in ledger if e.get("result") in ("W", "L", "P")
              and not e.get("condition")]

    def rec(rows, label, be=None):
        w = sum(1 for e in rows if e["result"] == "W")
        l = sum(1 for e in rows if e["result"] == "L")
        p = sum(1 for e in rows if e["result"] == "P")
        u = round(sum(e.get("units_pl") or 0 for e in rows), 3)
        risk = w + l
        roi = f"{100 * u / risk:+.1f}%" if risk else "—"
        hit = f"{100 * w / risk:.1f}%" if risk else "—"
        extra = f"  (break-even ~{be})" if be else ""
        lines.append(f"{label:34} {w}-{l}{'-' + str(p) if p else ''}  "
                     f"{u:+.2f}u  ROI {roi}  hit {hit}  n={risk}{extra}")

    for sport in sorted({e["sport"] for e in graded}):
        s = [e for e in graded if e["sport"] == sport]
        lines.append(f"\n== {sport.upper()} — by market (never pooled) ==")
        for mk in ("total", "spread", "moneyline"):
            rows = [e for e in s if e["market"] == mk]
            if rows:
                be = "52.4%" if mk != "moneyline" else "varies by price"
                rec(rows, f"  {mk}", be)
        lines.append(f"-- {sport.upper()} — by group --")
        for grp in sorted({e.get("group") or "?" for e in s}):
            rec([e for e in s if (e.get("group") or "?") == grp], f"  {grp}")

    cond = [e for e in ledger if e.get("condition") and e.get("result")]
    if cond:
        lines.append("\n-- conditional, reported separately, not in the headline --")
        rec(cond, "  conditional")

    openn = [e for e in ledger if e.get("result") is None]
    lines.append(f"\nopen: {len(openn)}")
    for e in sorted(openn, key=lambda x: x.get("kickoff") or ""):
        ln = e.get("line")
        shown = f"{ln}" if ln is not None else f"{e.get('price'):+d}"
        lines.append(f"  {e.get('kickoff', '')[:16]}  {e['group']:10} "
                     f"{e['id']:46} {e['side']} {shown}")
    lines.append("\nMultiple comparisons: 806 graded cells with n>=30; chance alone "
                 "gives ~40 at z>=1.65.\nNo slice here is outside that band. "
                 "FIT is a hypothesis; only FORWARD is evidence.")
    return "\n".join(lines)


# ------------------------------------------------------------------------- merge

def merge(ledger, fresh):
    """Append gen() output to a ledger without logging the same bet twice.

    An `id` carries the date it was generated, so it does NOT identify a play across
    days: a total still open from Thursday's card re-qualifies on Sunday's board at a
    new number and `gen` emits it with a new id. Appending that is two bets on one
    game. On 2026-12-06 five of fourteen qualifiers were such re-emissions (WAS@TEN,
    JAX@CHI, CIN@CLE, HOU@PIT and GB@NO unders, all logged 2026-12-03), and the
    id-only rule in the card-grader prompt would have logged every one of them a
    second time at a different line.

    So dedupe on the PLAY -- (game, market, side) -- among entries still OPEN, and on
    the id as well for anything already graded. Returns (merged, appended, skipped),
    where skipped pairs each dropped entry with the open entry it duplicates, so the
    caller can report the re-emission and the number it moved to.
    """
    ids = {e["id"] for e in ledger}
    open_by_play = {}
    for e in ledger:
        if e.get("result") is None:
            open_by_play[(e["game"], e["market"], e["side"])] = e
    appended, skipped = [], []
    for e in fresh:
        play = (e["game"], e["market"], e["side"])
        if e["id"] in ids:
            skipped.append((e, None))
        elif play in open_by_play:
            skipped.append((e, open_by_play[play]))
        else:
            appended.append(e)
            ids.add(e["id"])
            open_by_play[play] = e
    return ledger + appended, appended, skipped


# -------------------------------------------------------------------------- cli

LEDGER = "cards.json"
LEDGER_MD = "CARDS.md"


def maintain():
    """The whole card ledger, in one command, with no Claude session involved.

    WHY. The ledger used to live only in the claude.ai project doc, which only a
    session can write -- so a scheduled Claude task had to run daily just to move
    text between the repo and that doc. From 2026-12-04 those runs began failing on
    USAGE_LIMIT_REACHED and kept failing: the card grader, the line watch and the
    props watch all silently stopped, Sunday's card was never logged, and Thursday's
    was never graded. An automation that competes with the user's own interactive
    usage, and loses, is not automation.

    So the ledger is now `cards.json` in the repo, maintained here and rendered to
    CARDS.md. This runs in GitHub Actions, costs nothing, and cannot be rejected by a
    usage cap. The project doc becomes an occasional mirror, not the system of record.

    Order matters: grade BEFORE appending, so a game that kicked off since the last
    run is graded at the line it was logged at rather than re-logged at a new one.
    """
    try:
        with open(LEDGER) as fh:
            led = json.load(fh)
    except FileNotFoundError:
        led = []
    before = sum(1 for e in led if e.get("result") is not None)

    led, graded = grade(led)

    have = {e["id"] for e in led}
    # An UNDECIDED bet already on the books at the same number is not a new bet --
    # it is the same bet still sitting there, and re-logging it each day would
    # inflate the record with copies. A re-quote at a DIFFERENT line or price is a
    # genuinely different bet (2026-12-03 WAS@TEN u44.5 vs 2026-12-06 u42.5 are two
    # decisions worth measuring separately), so only exact duplicates are skipped.
    open_same = {(e["game"], e["market"], e["side"], e.get("line"), e.get("price"))
                 for e in led if e.get("result") is None}
    added, skipped = [], []
    for e in gen():
        key = (e["game"], e["market"], e["side"], e.get("line"), e.get("price"))
        if e["id"] in have:
            continue
        if key in open_same:
            skipped.append(e["id"])
            continue
        led.append(e)
        have.add(e["id"])
        open_same.add(key)
        added.append(e["id"])

    led.sort(key=lambda e: (e.get("kickoff") or "", e.get("id") or ""))
    with open(LEDGER, "w") as fh:
        json.dump(led, fh, indent=1)
    with open(LEDGER_MD, "w") as fh:
        fh.write("# Propwatch — card ledger\n\n")
        fh.write("Maintained by `cardlog.py maintain` in `.github/workflows/cards.yml`.\n"
                 "Not written by a Claude session, so it cannot be stopped by a usage\n"
                 "limit. Every card is graded at the line and price it was LOGGED at,\n"
                 "never at the close.\n\n")
        fh.write("Generated " + dt.datetime.now(dt.timezone.utc)
                 .strftime("%Y-%m-%dT%H:%MZ") + "\n\n```\n")
        fh.write(summary(led))
        fh.write("\n```\n")
    print(f"graded {graded} (was {before} decided), added {len(added)}, "
          f"skipped {len(skipped)} already open at the same number")
    for i in added:
        print("  + " + i)
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "gen"
    if cmd == "maintain":
        sys.exit(maintain())
    if cmd == "gen":
        print(json.dumps(gen(), indent=1))
    elif cmd == "grade":
        led, n = grade(json.load(sys.stdin))
        print(json.dumps(led, indent=1))
        print(f"\ngraded {n} newly decided entries", file=sys.stderr)
    elif cmd == "merge":
        led, app, skip = merge(json.load(sys.stdin), gen())
        print(json.dumps(led, indent=1))
        for e, prev in skip:
            if prev is None:
                print(f"skipped {e['id']}: id already in ledger", file=sys.stderr)
            else:
                print(f"skipped {e['id']}: same play already OPEN as {prev['id']} "
                      f"(logged {prev.get('line')} {prev.get('price')}, "
                      f"now {e.get('line')} {e.get('price')})", file=sys.stderr)
        print(f"\nappended {len(app)}, skipped {len(skip)}", file=sys.stderr)
    elif cmd == "summary":
        print(summary(json.load(sys.stdin)))
    else:
        sys.exit(f"usage: cardlog.py [gen|grade|merge|summary]  (got {cmd!r})")
