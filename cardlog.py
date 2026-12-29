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
import importlib.util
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
    cand = cand.replace(hour=want_utc_h % 24) + dt.timedelta(days=want_utc_h // 24 - 1)
    # Starts a day early: from 00:00 UTC, tonight's 19:00+ ET game is on the CURRENT UTC date, and
    # starting a day later rolled it to next week (8 entries, found 2026-12-28).
    for _ in range(10):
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

CBB_BOARD = "cbb/BOARD.md"
# The CBB board already groups every market into bands by WEIGHTED ROI, where each
# agreeing signal contributes its own return per unit risked, shrunk by n/(n+25), and
# earns positive weight only if it beats its own base rate AND makes money. Band A is
# >= +20%, B is +10-20%, C is 0-10%, D is no weighted edge.
#
# CBB conviction is band A, and that is deliberately the grader's OWN threshold rather
# than one derived here. Picking a signal list off the forward table would be fitting a
# new gate to the numbers used to choose it -- and `CLAUDE.md` is explicit that changing
# a threshold moves HOLDOUT_FROM and restarts the forward test. Consuming an existing
# threshold costs nothing.
CBB_CONVICTION_BANDS = ("A",)
CBB_LEAN_BANDS = ("B", "C")
CBB_SCORECARD = "cbb/SCORECARD.md"


def cbb_fwd_roi():
    """Forward CLOSE ROI per (signal, market) from cbb/SCORECARD.md. Primary source."""
    roi, sec = {}, False
    try:
        fh = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               CBB_SCORECARD))
    except FileNotFoundError:
        return roi
    with fh:
        for ln in fh:
            if ln.startswith("## CLOSE  (fwd)"):
                sec = True
                continue
            if sec and ln.startswith("# FIT"):
                break
            if sec and ln.startswith("|"):
                c = [x.strip() for x in ln.strip("|\n").split("|")]
                if len(c) > 7 and c[0] not in ("signal", "---"):
                    try:
                        roi[(c[0], c[1])] = float(c[7])
                    except ValueError:
                        pass
    return roi


def cbb_rows(txt):
    """Band letter + row dicts from cbb/BOARD.md, addressed by header NAME.

    The CBB board is 12 columns (tip, game, market, lean, wt ROI, raw, FD now, open,
    Pin, tix/money, bets, calls) against the NFL board's 15, and its rows are split
    across one table per band. Reading either by position is how zero qualifiers were
    returned on a board with fifteen.
    """
    out, band = [], None
    cur = None
    for ln in txt.split("\n"):
        s = ln.strip()
        m = re.match(r"^##\s+([ABCD])\s", s)
        if m:
            band, cur = m.group(1), None
            continue
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if cur is None:
                cur = cells
                continue
            if len(cells) == len(cur) and cur[0].startswith("tip"):
                out.append((band, dict(zip(cur, cells))))
        else:
            cur = None
    return out



def pick_label(game, market, side, line, price, sep=" @ "):
    """The bet in plain words, with the TEAM NAME resolved from home/away.

    Exists because `side` is "home"/"away" for spreads and moneylines, and a reader
    translating that label by hand wrote "CHI +1040" for an entry that was MIAMI +1040
    (2026-12-10). Chicago was the favourite; the price alone should have caught it. No
    one should ever map home/away to a team in their head again -- read `pick`.
    """
    away, _, home = game.partition(sep)
    if not away or not home:
        raise ValueError(f"pick_label: cannot split game {game!r} on {sep!r}")
    pr = f"{price:+d}" if isinstance(price, int) else str(price)
    if market == "total":
        if side not in ("over", "under"):
            raise ValueError(f"pick_label: total side {side!r}")
        return None, f"{side.capitalize()} {line:g} ({pr})"
    if side not in ("home", "away"):
        raise ValueError(f"pick_label: {market} side {side!r} is not home/away")
    team = home if side == "home" else away
    if market == "moneyline":
        return team, f"{team} ML {pr}"
    return team, f"{team} {line:+g} ({pr})"


def gen_cbb(now=None):
    """CBB card entries from cbb/BOARD.md. Separate from gen() on purpose.

    CBB IS NOT NFL AND THE SIGNALS DO NOT TRANSFER. From cbb/SCORECARD.md
    FORWARD/CLOSE (1,452 graded games, holdout 2026-11-21), per market, ROI:

      spread  pin_rlm +14.3% (27-18) · rlm_ratio +1.5% · pin_value +0.7% · others <= 0
      total   money_delta +6.8% (152-121) · pin_rlm +5.9% · consensus_gap +4.9% ·
              rlm_ratio +4.0% · pin_value +0.9% · pin_move -5.2% · money_level -7.5%
      ml      pin_move +8.2% (160-162) and nothing else positive on both tests

    `pin_move` is the best NFL totals signal in the project at +67.7% forward, and in
    CBB it is NEGATIVE on totals (-5.2%) and spreads (-1.1%). `follow_move` is negative
    in every CBB market. So running the NFL §8 rule here -- it is built on pin_move,
    follow_move, rlm, rlm_quiet and pin_rlm -- would promote plays off signals that lose
    money in this sport. Market before signal, and SPORT before signal too.

    That is why this reads the board's bands instead of counting core signals: the
    weighting already uses each signal's own CBB record.
    """
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           CBB_BOARD)) as fh:
        txt = fh.read()
    gen_at = board_generated(txt)
    now = now or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    ROI = cbb_fwd_roi()
    out = []
    for band, row in cbb_rows(txt):
        if band not in CBB_CONVICTION_BANDS + CBB_LEAN_BANDS:
            continue
        lean = row["lean"].replace("**SPLIT**", "").strip()
        if not lean:
            continue
        tip = kickoff_utc(row.get("tip (ET)", ""), gen_at)
        if tip and tip <= now:
            continue
        reasons = []
        if band not in CBB_CONVICTION_BANDS:
            reasons.append(f"band {band}: weighted ROI below +20%")

        # THE BOARD'S BAND CAN BE POSITIVE WHILE EVERY AGREEING SIGNAL LOSES MONEY.
        # `score()` in grade_cbb.yml returns `pos - neg`, both sums of signal weights.
        # When all the weights are negative, subtracting a MORE negative opposing side
        # yields a positive score: "everything on this side loses money, but the other
        # side loses more" prints as an edge and lands in a band labelled "weighted ROI
        # 0 to +10%". Measured on the 2026-12-07 09:00Z board: 3 of 5 band-C markets had
        # EVERY agreeing signal negative forward, scoring +9.1, +1.8 and +0.7.
        #
        # It is the money_level trap in a new shape, and fixing `score()` is a scoring
        # change that would move HOLDOUT_FROM, so that is Justin's call. This gate
        # refuses the play instead: at least one agreeing signal must have a POSITIVE
        # forward ROI in that market, read from cbb/SCORECARD.md. A signal with no
        # forward row yet is neither support nor an objection.
        agree = [s for s, sd in parse_calls(row.get("calls", "")).items() if sd == lean]
        known = [(s, ROI[(s, row["market"])]) for s in agree
                 if (s, row["market"]) in ROI]
        if known and not any(v > 0 for _, v in known):
            reasons.append("every agreeing signal is money-losing forward ("
                           + ", ".join(f"{s} {v:+.1f}%" for s, v in known)
                           + ") -- the band is a sign artifact")
        elif not known:
            reasons.append("no agreeing signal has a forward record yet")
        # rule 3, as the CBB board reports it: the grader appends "retraced +N" to the
        # Pin cell when Pinnacle's move has already come back >= 1.0 against itself.
        pin = row.get("Pin", "") or ""
        if "retrac" in pin.lower():
            reasons.append("rule 3 retrace (via cbb board pin_bounce)")
        if "**SPLIT**" in row["lean"]:
            reasons.append("SPLIT: signals point both ways")
        line = _num(row["FD now"])
        price = _price(row["FD now"])
        if row["market"] == "moneyline":
            line = None
        out.append({
            "id": f"{now[:10]}-cbb-{row['game']}-{row['market']}-{lean}",
            "given": now, "sport": "cbb", "game": row["game"], "kickoff": tip,
            "market": row["market"], "side": lean,
            "team": pick_label(row["game"], row["market"], lean, line, price, sep="@")[0],
            "pick": pick_label(row["game"], row["market"], lean, line, price, sep="@")[1],
            "line": line, "price": price,
            "group": "CONVICTION" if not reasons else "LEAN",
            "driver": (f"cbb band {band}, weighted ROI {row.get('wt ROI', '?')}, "
                       f"raw {row.get('raw', '?')}; Pin {pin.split(' **')[0] or 'none'}"),
            "condition": None, "units": 1.0, "result": None,
            "why_lean": "; ".join(reasons) or None,
        })
    return out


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
            "market": row["market"], "side": lean,
            "team": pick_label(row["game"], row["market"], lean, line, price)[0],
            "pick": pick_label(row["game"], row["market"], lean, line, price)[1],
            "line": line, "price": price,
            "group": v["group"], "driver": drv, "condition": None, "units": 1.0,
            "result": None, "retrace": v["retrace"], "why_lean": v["why_lean"],
        })
    # PIN-GAP: every live market where Pinnacle moved and FanDuel is behind, read from
    # the raw archive by pinscan.py -- NOT from the board's signal vote. Added 2026-12-13
    # after KC@CIN Over (Pinnacle 46.5 -> 50, FanDuel 47.5) and the KC@CIN spread move
    # never reached the card because the board's signals on that game were split.
    # Own group, so it is logged and graded apart from the §8 groups.
    if rev is None:
        try:
            spec = importlib.util.spec_from_file_location(
                "pinscan", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pinscan.py"))
            ps = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ps)
            have = {(e["game"], e["market"], e["side"]) for e in out}
            for h in ps.card_entries():
                if (h["game"], h["market"], h["side"]) in have:
                    continue          # already on the card via §8; the §8 entry stands
                away, _, home = h["game"].partition(" @ ")
                line = None if h["market"] == "moneyline" else h["line"]
                team, pick = pick_label(h["game"], h["market"], h["side"], line, h["price"])
                out.append({
                    "id": f"{now[:10]}-nfl-{ABBR.get(away, away[:3])}@{ABBR.get(home, home[:3])}"
                          f"-{h['market']}-{h['side']}",
                    "given": now, "sport": "nfl", "game": h["game"], "kickoff": h["kickoff"],
                    "market": h["market"], "side": h["side"], "team": team, "pick": pick,
                    "line": line, "price": h["price"], "group": "PIN-GAP",
                    "driver": h["driver"], "condition": None, "units": 0.5,
                    "result": None, "retrace": None, "why_lean": h["why_lean"],
                })
        except Exception as e:                       # never block the §8 card
            print(f"WARNING: pinscan failed ({type(e).__name__}: {e}) -- PIN-GAP plays missing",
                  file=sys.stderr)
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


# ------------------------------------------------------------ periods, props, TDs
# Added 2026-12-15: Justin -- "Every play should be logged". Friend-text cards carry
# halves, quarters, team totals, player props and TD scorers; none could be graded, so
# none were logged. Periods settle from the Action Network boxscore linescore (same
# source and slices as grade_periods.yml); props and TDs settle from
# nfl/graded/props.json `actual` (written by grade_props.yml). Market names:
#   "<1h|2h|q4>|total", "<1h|2h|q4>|spread", "<1h|2h|q4>|ml", "<1h|2h|q4>|tt|<home|away>"
#   "prop|<pass_yds|recv_yds|rush_yds|receptions|pass_tds>"  side over/under, `player`
#   "prop|anytime_td"  side "yes", `player`
PERIOD_Q = {"1h": (0, 2), "2h": (2, 4), "q4": (3, 4)}
PROP_STATS = ("pass_yds", "recv_yds", "rush_yds", "receptions", "pass_tds", "anytime_td",
              "td_parlay")   # same-game anytime-TD parlay; `player` = "A+B+C" (2026-12-27)


def valid_market(m):
    """True if grade() knows how to settle market string `m`.

    Added 2026-12-22: the 12-20 SNF card was logged as "1h_total" and "player_prop",
    which no settler recognises, so both sat open after the game with no warning."""
    if m in ("spread", "total", "moneyline"):
        return True
    p = (m or "").split("|")
    if p[0] in PERIOD_Q:
        return ((len(p) == 2 and p[1] in ("total", "spread", "ml")) or
                (len(p) == 3 and p[1] == "tt" and p[2] in ("home", "away")))
    return len(p) == 2 and p[0] == "prop" and p[1] in PROP_STATS
_QCACHE = {}


def _quarters(game, kickoff):
    """[(away_pts, home_pts) per quarter] from the AN snapshots on and after kickoff day."""
    if game in _QCACHE:
        return _QCACHE[game]
    root = os.path.dirname(os.path.abspath(__file__))
    day = (kickoff or "")[:10]
    import glob, gzip
    files = []
    # kickoff day through +2 days only. It used to take the newest 400 snapshots from
    # kickoff day ON, so once ~400 newer snapshots existed (1-3 days) a late-graded period
    # play could never find its final linescore -- the same rolling-window class as the
    # nfl_fdref bug of 2026-12-23.
    try:
        last = (dt.date.fromisoformat(day) + dt.timedelta(days=2)).isoformat()
    except ValueError:
        last = "9999"
    for d in sorted(glob.glob(os.path.join(root, "raw", "actionnet", "*"))):
        if day <= os.path.basename(d) <= last:
            files += sorted(glob.glob(os.path.join(d, "*.json*")))
    q = None
    for f in reversed(files):
        try:
            with (gzip.open(f, "rt") if f.endswith(".gz") else open(f)) as fh:
                d = json.load(fh)
        except Exception:
            continue
        for x in d.get("games") or []:
            tm = {t.get("id"): t.get("full_name") for t in (x.get("teams") or [])}
            if f"{tm.get(x.get('away_team_id'))} @ {tm.get(x.get('home_team_id'))}" != game:
                continue
            if x.get("status") in ("complete", "final"):
                ls = ((x.get("boxscore") or {}).get("linescore")) or []
                if len(ls) >= 4:
                    q = [(z.get("away_points") or 0, z.get("home_points") or 0) for z in ls]
            break
        if q:
            break
    _QCACHE[game] = q
    return q


def grade_period(e):
    parts = e["market"].split("|")
    per, kind = parts[0], parts[1]
    if per not in PERIOD_Q:
        return None
    q = _quarters(e["game"], e.get("kickoff"))
    if not q:
        return None
    lo, hi = PERIOD_Q[per]
    a = sum(x[0] for x in q[lo:hi]); h = sum(x[1] for x in q[lo:hi])
    side, line = e["side"], e.get("line")
    if kind == "ml":
        d = (h - a) if side == "home" else (a - h)
    elif kind == "spread":
        d = ((h - a) if side == "home" else (a - h)) + line
    elif kind == "tt":
        pts = h if parts[2] == "home" else a
        d = (pts - line) if side == "over" else (line - pts)
    elif kind == "total":
        d = (a + h - line) if side == "over" else (line - a - h)
    else:
        return None
    res = "W" if d > 0 else ("L" if d < 0 else "P")
    return {"result": res, "final": f"{per} {a}-{h}", "units_pl": _units(e.get("price"), res)}


_PROPS = None


def grade_prop(e):
    global _PROPS
    if _PROPS is None:
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "nfl", "graded", "props.json")) as fh:
                _PROPS = {}
                for x in json.load(fh):
                    if x.get("actual") is not None:     # never let a None overwrite a result
                        _PROPS[(x["game"], x["player"].lower(), x["stat"])] = x["actual"]
        except Exception:
            _PROPS = {}
    stat = e["market"].split("|", 1)[1]
    if stat == "td_parlay":
        legs = [grade_prop(dict(e, market="prop|anytime_td", player=p.strip()))
                for p in (e.get("player") or "").split("+")]
        if any(x is None for x in legs):        # an unsettled leg leaves the parlay open
            return None
        res = "W" if all(x["result"] == "W" for x in legs) else "L"
        return {"result": res, "final": "; ".join(x["final"] for x in legs),
                "units_pl": _units(e.get("price"), res)}
    act = _PROPS.get((e["game"], (e.get("player") or "").lower(), stat))
    if act is None:
        # props.json keeps only props a signal called; prop_actuals.json has every settled one
        # (2026-12-28: two hand-given SNF props sat open with their results known).
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "nfl", "graded", "prop_actuals.json")) as fh:
                k = lambda s: re.sub(r"[^a-z ]", "", (s or "").lower()).strip()
                act = next((x["actual"] for x in json.load(fh) if x["game"] == e["game"]
                            and x["stat"] == stat and k(x["player"]) == k(e.get("player"))), None)
        except (FileNotFoundError, json.JSONDecodeError):
            pass
    if act is None and stat == "anytime_td":
        # props.json only holds TD results for markets that carried a signal call; the
        # ESPN scorer feed (tdscorers.py) covers every finished game.
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "data", "td_scorers.json")) as fh:
                g = json.load(fh).get(e["game"])
            if g and g.get("final"):
                sc = {k.lower(): v for k, v in g["scorers"].items()}
                pl = (e.get("player") or "").lower()
                act = float(sc.get(pl, 0) or next((v for k, v in sc.items()
                                                   if k.startswith(pl + " ")), 0))
        except (FileNotFoundError, json.JSONDecodeError):
            pass
    if act is None:
        return None
    if stat == "anytime_td":
        res = "W" if act >= 1 else "L"
    else:
        d = (act - e["line"]) if e["side"] == "over" else (e["line"] - act)
        res = "W" if d > 0 else ("L" if d < 0 else "P")
    return {"result": res, "final": f"{e.get('player')} {stat} {act:g}",
            "units_pl": _units(e.get("price"), res)}


def market_family(mk):
    if mk.startswith("prop|anytime_td"):
        return "td scorer"
    if mk == "prop|td_parlay":
        return "td parlay"
    if mk.startswith("prop|"):
        return "player prop"
    if "|" in mk:
        return "half/quarter/team total"
    return mk


def add(ledger, plays, given=None):
    """Log hand-given plays (friend texts). Each needs game, kickoff, market, side,
    pick, and line/price as applicable. Duplicate ids are skipped, never overwritten."""
    have = {e["id"] for e in ledger}
    given = given or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    added = []
    for p in plays:
        for k in ("game", "kickoff", "market", "side", "pick"):
            if not p.get(k):
                raise ValueError(f"play missing {k}: {p}")
        if not valid_market(p["market"]):
            raise ValueError(f"unknown market {p['market']!r} -- grade() could never settle it; "
                             "use spread|total|moneyline, <1h|2h|q4>|<total|spread|ml>, "
                             "<1h|2h|q4>|tt|<home|away>, or prop|<" + "|".join(PROP_STATS) + ">")
        away, _, home = p["game"].partition(" @ ")
        tag = (p.get("player") or "").lower().replace(" ", "-")
        pid = (f"{(p.get('given') or given)[:10]}-{p.get('sport', 'nfl')}-"
               f"{ABBR.get(away, away[:3])}@{ABBR.get(home, home[:3])}-"
               f"{p['market'].replace('|', '_')}-{p['side']}" + (f"-{tag}" if tag else ""))
        if pid in have:
            # A re-quote (new number, or another group) is a different bet and is measured
            # separately -- it must never be dropped silently (defect found 2026-12-17:
            # 4 of 5 hand plays vanished with only "added 1"). Suffix group and number.
            num = p.get("price") if p.get("line") is None else f"{p.get('line')}_{p.get('price')}"
            pid = f"{pid}-{p.get('group', 'LEAN').lower()}-{num}"
            if pid in have:
                print(f"  = skipped (identical play already logged): {pid}", file=sys.stderr)
                continue
        e = {"id": pid, "given": p.get("given") or given, "sport": p.get("sport", "nfl"),
             "game": p["game"], "kickoff": p["kickoff"], "market": p["market"],
             "side": p["side"], "team": p.get("team"), "player": p.get("player"),
             "pick": p["pick"], "line": p.get("line"), "price": p.get("price"),
             "group": p.get("group", "LEAN"), "driver": p.get("driver", "friend-text card"),
             "condition": None, "units": p.get("units", 0.25), "result": None,
             "retrace": None, "why_lean": p.get("why_lean")}
        ledger.append(e); have.add(pid); added.append(pid)
    return ledger, added


GAMES_BY_SPORT = {"nfl": GAMES, "cbb": "cbb/graded/games.json",
                  "ncaaf": "ncaaf/graded/games.json"}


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
        mk = e.get("market") or ""
        if mk.startswith("prop|"):
            r = grade_prop(e)
        elif "|" in mk:
            r = grade_period(e)
        else:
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
              and not e.get("condition") and not e.get("void")]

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
        start = len(lines)
        lines.append(f"\n== {sport.upper()} — every logged entry, re-quotes counted each time (never pooled) ==")
        for mk in ("total", "spread", "moneyline", "half/quarter/team total",
                   "player prop", "td scorer"):
            rows = [e for e in s if market_family(e["market"]) == mk]
            if rows:
                be = "52.4%" if mk in ("total", "spread", "half/quarter/team total",
                                        "player prop") else "varies by price"
                rec(rows, f"  {mk}", be)
        lines.append(f"-- {sport.upper()} — by group --")
        for grp in sorted({e.get("group") or "?" for e in s}):
            rec([e for e in s if (e.get("group") or "?") == grp], f"  {grp}")
        # Distinct plays (weekly reviews 2026-12-08 and 12-15). maintain() logs a
        # re-quote at a new number as a new entry -- a second decision -- but both share
        # ONE game outcome. On 2026-12-15 the entry lines read NFL CONVICTION 9-6 +1.91u;
        # first-entry-per-play it is 4-5 -1.44u (PIT@JAX under logged 3x, CIN@CLE,
        # HOU@PIT, JAX@CHI, WAS@TEN 2x each). Reported BESIDE the entry lines, never
        # instead. Markets fold across groups; groups fold only within the group.
        def _k(e):
            return (e["game"], (e.get("kickoff") or "")[:10], e["market"], e["side"],
                    e.get("player") or "")
        def _first(rows):
            out = {}
            for e in sorted(rows, key=lambda x: (x.get("given") or x.get("id") or "")):
                out.setdefault(_k(e), e)
            return list(out.values())
        d = _first(s)
        if len(d) != len(s):
            cut = len(lines)
            lines.append(f"-- {sport.upper()} — distinct plays (first entry per "
                         f"game/market/side; {len(s) - len(d)} re-quotes folded) --")
            for mk in ("total", "spread", "moneyline", "half/quarter/team total",
                       "player prop", "td scorer"):
                rows = [e for e in d if market_family(e["market"]) == mk]
                if rows:
                    rec(rows, f"  {mk}")
            for grp in sorted({e.get("group") or "?" for e in s}):
                rec(_first([e for e in s if (e.get("group") or "?") == grp]), f"  {grp}")
            # one bet, one result: the distinct record leads (Justin, 2026-12-27)
            lines[start:] = [f"\n#### {sport.upper()}"] + lines[cut:] + lines[start:cut]

    void = [e for e in ledger if e.get("void")]
    if void:
        # VOID: not a bettable pre-game play (e.g. logged after kickoff). Kept, never counted.
        lines.append(f"\n-- void, excluded from every line above: {len(void)} --")
        for e in void:
            lines.append(f"  {e['id']}  {e.get('pick')}  {e.get('result')}  ({e['void'][:60]})")

    cond = [e for e in ledger if e.get("condition") and e.get("result") and not e.get("void")]
    if cond:
        lines.append("\n-- conditional, reported separately, not in the headline --")
        rec(cond, "  conditional")

    # Weekly review 2026-12-29: three NFL entries were logged AT or AFTER kickoff with a
    # kickoff stamped a week late (SF@LAC spread/ML 12-18 02:44Z, 89 min into the game;
    # HOU@PHI spread 12-25 01:15Z). The late stamp hid them from the `kick <= now` filter
    # and split them from the real play in the distinct count. kickoff_utc was fixed
    # 2026-12-28; this check makes any recurrence visible against the graded kickoff.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), GAMES)) as fh:
            _ko = {}
            for g in json.load(fh):
                _ko.setdefault(g["game"], []).append(g["kickoff"][:16])
    except (OSError, json.JSONDecodeError, KeyError):
        _ko = {}
    for e in ledger:
        if e.get("void") or e.get("sport") != "nfl" or "|" in (e.get("market") or "") or not _ko.get(e.get("game")):
            continue
        try:
            mine = dt.datetime.fromisoformat((e.get("kickoff") or "")[:16] + "+00:00")
            real = min((dt.datetime.fromisoformat(k + "+00:00") for k in _ko[e["game"]]),
                       key=lambda k: abs((k - mine).total_seconds()))
            given = dt.datetime.fromisoformat((e.get("given") or "")[:16].replace("Z", "") + "+00:00")
        except ValueError:
            continue
        if abs((real - mine).total_seconds()) > 3 * 3600 and abs((real - mine).days) < 9:
            lines.append(f"  !! KICKOFF MISMATCH: {e['id']} logged {e['kickoff'][:16]}, graded game {real:%Y-%m-%dT%H:%M}")
        if given >= real and abs((real - mine).days) < 9:
            lines.append(f"  !! LOGGED AFTER KICKOFF: {e['id']} given {e['given']}, kickoff {real:%Y-%m-%dT%H:%M}")

    openn = [e for e in ledger if e.get("result") is None]
    lines.append(f"\nopen: {len(openn)}")
    # an open entry 12h+ past kickoff is a grading failure, not a pending bet
    _now = dt.datetime.now(dt.timezone.utc)
    for e in openn:
        try:
            ko = dt.datetime.fromisoformat((e.get("kickoff") or "").replace("Z", "+00:00"))
        except ValueError:
            continue
        if (_now - ko).total_seconds() > 12 * 3600:
            why = "" if valid_market(e.get("market")) else f" (unknown market {e.get('market')!r})"
            lines.append(f"  !! STUCK: {e['id']} kicked off {e['kickoff'][:16]} and is still open{why}")
    for e in sorted(openn, key=lambda x: x.get("kickoff") or ""):
        ln = e.get("line")
        shown = f"{ln}" if ln is not None else f"{e.get('price'):+d}"
        lines.append(f"  {e.get('kickoff', '')[:16]}  {e['group']:10} "
                     f"{e['id']:46} {e.get('pick') or (e['side'] + ' ' + shown)}")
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
    open_by_play, open_by_mkt = {}, {}
    for e in ledger:
        if e.get("result") is None:
            open_by_play[(e["game"], e["market"], e["side"])] = e
            open_by_mkt[(e["game"], e["market"])] = e
    appended, skipped = [], []
    for e in fresh:
        play = (e["game"], e["market"], e["side"])
        if e["id"] in ids:
            skipped.append((e, None))
        elif play in open_by_play:
            skipped.append((e, open_by_play[play]))
        elif (e["game"], e["market"]) in open_by_mkt:     # side flip on an open market
            skipped.append((e, open_by_mkt[(e["game"], e["market"])]))
        else:
            appended.append(e)
            ids.add(e["id"])
            open_by_play[play] = e
            open_by_mkt[(e["game"], e["market"])] = e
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

    # Backfill `pick` on entries logged before it existed, so CARDS.md never shows a
    # bare home/away for a team bet. A label that cannot be resolved stays absent and
    # is reported rather than guessed.
    for e in led:
        if e.get("pick") or e.get("line") is None and e.get("market") != "moneyline":
            continue
        try:
            sep = "@" if e.get("sport") == "cbb" else " @ "
            e["team"], e["pick"] = pick_label(e["game"], e["market"], e["side"],
                                              e.get("line"), e.get("price"), sep=sep)
        except (ValueError, TypeError) as x:
            print(f"warning: no pick label for {e.get('id')}: {x}", file=sys.stderr)

    have = {e["id"] for e in led}
    # CBB joins the same ledger, so both sports accumulate a record side by side
    # ("track every method in parallel"). One exclusion: a market demoted ONLY because
    # the board's band is a sign artifact -- every agreeing signal money-losing forward
    # -- is not a method anyone would bet, it is a known grader defect, and logging it
    # would pad the ledger with entries whose outcome is already in the scorecard. Any
    # other lean is logged and graded, so the gate stays measurable.
    def _sign_artifact_only(e):
        w = e.get("why_lean") or ""
        return "sign artifact" in w
    # An UNDECIDED bet already on the books at the same number is not a new bet --
    # it is the same bet still sitting there, and re-logging it each day would
    # inflate the record with copies. A re-quote at a DIFFERENT line or price is a
    # genuinely different bet (2026-12-03 WAS@TEN u44.5 vs 2026-12-06 u42.5 are two
    # decisions worth measuring separately), so only exact duplicates are skipped.
    open_same = {(e["game"], e["market"], e["side"], e.get("line"), e.get("price"))
                 for e in led if e.get("result") is None}
    # A board that FLIPS sides on a market already open in the ledger is not a new
    # bet -- it is the same market with two contradictory entries, which nets to the
    # vig and makes the record meaningless. On 2026-12-08 four CBB totals (DEN@UMKC,
    # EVAN@BALL, ILL@MINN, SDAK@MONT) were logged on BOTH sides as the board rebuilt
    # between runs. The first entry stands; a later flip is reported, never logged.
    open_side = {(e["game"], e["market"]): e["side"]
                 for e in led if e.get("result") is None}
    flipped = []
    added, skipped = [], []
    cands = list(gen())
    try:
        cands += [e for e in gen_cbb() if not _sign_artifact_only(e)]
    except FileNotFoundError:
        pass                      # no CBB board in this checkout; NFL still maintained
    for e in cands:
        key = (e["game"], e["market"], e["side"], e.get("line"), e.get("price"))
        if e["id"] in have:
            continue
        if key in open_same:
            skipped.append(e["id"])
            continue
        prior = open_side.get((e["game"], e["market"]))
        if prior is not None and prior != e["side"]:
            flipped.append(f'{e["id"]} (open on {prior})')
            continue
        led.append(e)
        have.add(e["id"])
        open_same.add(key)
        open_side[(e["game"], e["market"])] = e["side"]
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
          f"skipped {len(skipped)} already open at the same number, "
          f"{len(flipped)} side flips on an open market")
    for i in flipped:
        print("  ~ flip not logged: " + i)
    for i in added:
        print("  + " + i)
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "gen"
    if cmd == "gen-cbb":
        print(json.dumps(gen_cbb(), indent=1))
        sys.exit(0)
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
    elif cmd == "add":
        # python3 cardlog.py add plays.json   -> appends to cards.json, rewrites CARDS.md
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.json")
        led = json.load(open(path))
        led, added = add(led, json.load(open(sys.argv[2])))
        led, n = grade(led)
        json.dump(led, open(path, "w"), indent=1)
        print(f"added {len(added)}, graded {n}", file=sys.stderr)
        for i in added:
            print("  + " + i, file=sys.stderr)
    elif cmd == "summary":
        print(summary(json.load(sys.stdin)))
    else:
        sys.exit(f"usage: cardlog.py [gen|grade|merge|summary]  (got {cmd!r})")
