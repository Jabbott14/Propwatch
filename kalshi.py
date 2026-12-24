#!/usr/bin/env python3
"""Kalshi NFL collector (2026-12-24, Justin's prediction-market request).

Kalshi publishes every trade with `taker_side` (yes/no the aggressor bought), size
(`count_fp`) and price. That is money BY SIDE, which our Action Network splits are not
(they are an undisclosed aggregate copied onto every book row -- CLAUDE.md 2026-12-18).

Each run, for the open NFL game / spread / total events:
  raw/kalshi/<day>/<ts>.json.gz  every market object (prices, volume, OI) + every trade
                                 since the previous run, keyed by ticker
  data/kalshi_state.json         last run time, so the next run asks only for new trades
  KALSHI.md                      per game: volume and taker YES-share by market, last 24h

Collection only. Nothing here is a signal yet; a signal built on this needs its own
frozen name and date in hypotheses.py and is forward-only from its first snapshot.
Stdlib only; runs in Actions (the Claude container's proxy blocks Kalshi).
"""
import gzip, json, os, time, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
API = "https://api.elections.kalshi.com/trade-api/v2"
SERIES = ("KXNFLGAME", "KXNFLSPREAD", "KXNFLTOTAL")
STATE = os.path.join(ROOT, "data", "kalshi_state.json")
UA = {"User-Agent": "Mozilla/5.0 (propwatch-kalshi)"}
PAUSE = 0.15


def get(path, params):
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(5):
        time.sleep(PAUSE)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(2 + 3 * attempt)
                continue
            raise
    raise RuntimeError(f"429 x5 on {url}")


def paged(path, params, key):
    out, cur = [], None
    while True:
        p = dict(params, limit=1000 if key == "trades" else 200)
        if cur:
            p["cursor"] = cur
        j = get(path, p)
        out += j.get(key) or []
        cur = j.get("cursor")
        if not cur:
            return out


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def main():
    now = datetime.now(timezone.utc)
    ts, day = now.strftime("%Y-%m-%dT%H%MZ"), now.strftime("%Y-%m-%d")
    try:
        last = json.load(open(STATE)).get("last_unix")
    except Exception:
        last = None
    min_ts = int(last) if last else int((now - timedelta(days=7)).timestamp())

    events, markets = {}, []
    for s in SERIES:
        for e in paged("/events", {"series_ticker": s, "status": "open",
                                   "with_nested_markets": "true"}, "events"):
            events[e["event_ticker"]] = {k: e.get(k) for k in ("event_ticker", "series_ticker", "title",
                                                               "sub_title", "strike_date")}
            for m in e.get("markets") or []:
                m["_series"] = s
                markets.append(m)

    trades, errors = {}, []
    for m in markets:
        t = m.get("ticker")
        try:
            tr = paged("/markets/trades", {"ticker": t, "min_ts": min_ts}, "trades")
        except Exception as ex:
            errors.append(f"{t}: {ex}"[:200])
            continue
        if tr:
            trades[t] = tr

    snap = {"ts": ts, "min_ts": min_ts, "events": events, "markets": markets,
            "trades": trades, "errors": errors}
    d = os.path.join(ROOT, "raw", "kalshi", day)
    os.makedirs(d, exist_ok=True)
    with gzip.open(os.path.join(d, f"{ts}.json.gz"), "wt", encoding="utf-8", compresslevel=9) as f:
        json.dump(snap, f, separators=(",", ":"))
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump({"last_unix": int(now.timestamp()), "last_ts": ts, "markets": len(markets),
               "trades_this_run": sum(len(v) for v in trades.values()), "errors": len(errors)},
              open(STATE, "w"), indent=1)
    write_md(now)
    print(f"kalshi {ts}: {len(events)} events, {len(markets)} markets, "
          f"{sum(len(v) for v in trades.values())} new trades on {len(trades)} markets, {len(errors)} errors")
    if len(errors) > len(markets) // 2:
        raise SystemExit("more than half the trade pulls failed")


def write_md(now):
    """Last 24h, per event: contracts traded and the share bought by YES-takers, per market."""
    cut = (now - timedelta(hours=24)).isoformat()
    agg, titles, subt = {}, {}, {}
    base = os.path.join(ROOT, "raw", "kalshi")
    days = sorted(os.listdir(base))[-2:] if os.path.isdir(base) else []
    seen = set()
    for dd in days:
        for fn in sorted(os.listdir(os.path.join(base, dd))):
            try:
                s = json.load(gzip.open(os.path.join(base, dd, fn), "rt"))
            except Exception:
                continue
            for m in s.get("markets") or []:
                titles[m["ticker"]] = (m.get("event_ticker"), m.get("_series"))
                subt[m["ticker"]] = m.get("yes_sub_title") or m.get("subtitle") or m.get("title")
            for ev, e in (s.get("events") or {}).items():
                titles.setdefault(ev, e.get("title"))
            for t, tr in (s.get("trades") or {}).items():
                for x in tr:
                    if x.get("trade_id") in seen or (x.get("created_time") or "") < cut:
                        continue
                    seen.add(x.get("trade_id"))
                    n = fnum(x.get("count_fp")) or fnum(x.get("count")) or 0.0
                    a = agg.setdefault(t, [0.0, 0.0, 0])
                    a[0] += n
                    a[1] += n if x.get("taker_side") == "yes" else 0.0
                    a[2] += 1
    rows = {}
    for t, (n, y, k) in agg.items():
        ev, ser = titles.get(t, (None, None)) if isinstance(titles.get(t), tuple) else (None, None)
        rows.setdefault(ev, []).append((ser or "", t, subt.get(t) or t, n, y, k))
    L = ["# Kalshi NFL tape", "",
         f"Generated {now.strftime('%Y-%m-%d %H:%M UTC')} by `kalshi.py` in Actions. Last 24h of public trades.",
         "`YES-taker %` = share of contracts bought by takers on the YES side (money BY SIDE, not",
         "Action Network's undisclosed aggregate). **Collection only -- not a signal, untested.**", ""]
    for ev in sorted(rows, key=lambda e: -sum(r[3] for r in rows[e])):
        if not ev:
            continue
        L += [f"## {titles.get(ev) if isinstance(titles.get(ev), str) else ev}", "",
              "| market | contract | contracts 24h | YES-taker % | trades |", "|---|---|---|---|---|"]
        for ser, t, sub, n, y, k in sorted(rows[ev], key=lambda r: -r[3])[:12]:
            L.append(f"| {ser.replace('KXNFL', '')} | {sub} | {n:,.0f} | {100 * y / n:.0f}% | {k} |" if n else "")
        L.append("")
    if len(L) <= 6:
        L.append("No trades in the last 24h.")
    open(os.path.join(ROOT, "KALSHI.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
