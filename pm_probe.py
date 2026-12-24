#!/usr/bin/env python3
"""Probe public prediction-market data for NFL games (2026-12-24, Justin's request).

Prediction markets post every trade publicly. Kalshi's trade tape carries taker_side
(which side the aggressor bought) and size; Polymarket's carries side/outcome/size/price
and the wallet. That is real money by side, unlike Action Network's splits, which are an
aggregate of undisclosed composition (CLAUDE.md, 2026-12-18).

This only DISCOVERS what is reachable and what the payloads look like. It writes
data/_pm_probe.json and touches nothing else. Runs in Actions (the Claude container's
proxy blocks both exchanges; runners have open egress). Stdlib only.
"""
import json, os, time, urllib.request, urllib.parse

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "_pm_probe.json")
KAL = "https://api.elections.kalshi.com/trade-api/v2"
GAMMA = "https://gamma-api.polymarket.com"
DATA = "https://data-api.polymarket.com"
UA = {"User-Agent": "Mozilla/5.0 (propwatch-probe)"}


def get(url, params=None):
    time.sleep(0.6)   # Kalshi returned 429 after ~7 quick calls on the first probe
    if params:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    t = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
            body = r.read()
            return {"url": url, "status": r.status, "ms": int(1000 * (time.time() - t)),
                    "bytes": len(body)}, json.loads(body)
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "error": e.read()[:300].decode("utf8", "replace")}, None
    except Exception as e:
        return {"url": url, "status": None, "error": f"{type(e).__name__}: {e}"[:300]}, None


def shape(x, depth=0):
    """Keys and one example value per key -- enough to design a collector from."""
    if isinstance(x, dict):
        return {k: (shape(v, depth + 1) if depth < 2 else type(v).__name__) for k, v in list(x.items())[:40]}
    if isinstance(x, list):
        return [shape(x[0], depth + 1)] if x else []
    return x if not isinstance(x, str) else x[:80]


out = {"probed": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime()), "kalshi": {}, "polymarket": {}, "actionnet": {}}

# ---------------------------------------------------------------- Kalshi
k = out["kalshi"]
meta, ser = get(f"{KAL}/series", {"category": "Sports"})
k["series_call"] = meta
nfl_series = []
if ser:
    for s in ser.get("series") or []:
        if (s.get("ticker") or "").upper().startswith("KXNFL"):
            nfl_series.append({"ticker": s.get("ticker"), "title": s.get("title")})
for t in ("KXNFLGAME", "KXNFLSPREAD", "KXNFLTOTAL"):
    if t not in [s["ticker"] for s in nfl_series]:
        nfl_series.append({"ticker": t, "title": "(guessed)"})
k["nfl_series"] = nfl_series[:40]
k["events"] = {}
sample_ticker = None
k["n_sports_series"] = len((ser or {}).get("series") or [])
pri = [s for s in nfl_series if s["ticker"] in ("KXNFLGAME", "KXNFLSPREAD", "KXNFLTOTAL")]
for s in (pri + [s for s in nfl_series if s not in pri])[:10]:
    meta, ev = get(f"{KAL}/events", {"series_ticker": s["ticker"], "status": "open",
                                     "with_nested_markets": "true", "limit": 50})
    row = {"call": meta}
    if ev:
        evs = ev.get("events") or []
        row["n_events"] = len(evs)
        row["titles"] = [e.get("title") for e in evs[:20]]
        mk = [m for e in evs for m in (e.get("markets") or [])]
        row["n_markets"] = len(mk)
        row["markets"] = [{f: m.get(f) for f in ("ticker", "title", "yes_sub_title", "yes_bid", "yes_ask",
                                                 "last_price", "volume", "volume_24h", "open_interest",
                                                 "liquidity", "close_time")} for m in mk[:12]]
        if mk:
            row["market_shape"] = shape(mk[0])
            if sample_ticker is None:
                sample_ticker = max(mk, key=lambda m: m.get("volume") or 0).get("ticker")
    k["events"][s["ticker"]] = row
if sample_ticker:
    meta, tr = get(f"{KAL}/markets/trades", {"ticker": sample_ticker, "limit": 200})
    k["trades_call"] = meta
    if tr:
        trades = tr.get("trades") or []
        k["trades_sample_ticker"] = sample_ticker
        k["trades_n"] = len(trades)
        k["trades_shape"] = shape(trades[:1])
        k["trades_head"] = trades[:5]
    meta, ob = get(f"{KAL}/markets/{sample_ticker}/orderbook")
    k["orderbook_call"] = meta
    if ob:
        k["orderbook_shape"] = shape(ob)

# ---------------------------------------------------------------- Polymarket
p = out["polymarket"]
p["variants"] = []
evs = None
for url, prm in ((f"{GAMMA}/events", {"tag_slug": "nfl", "closed": "false", "limit": 100}),
                 (f"{GAMMA}/events", {"tag_slug": "nfl", "active": "true", "closed": "false"}),
                 (f"{GAMMA}/events", {"series_slug": "nfl", "closed": "false"}),
                 (f"{GAMMA}/markets", {"tag_slug": "nfl", "closed": "false", "limit": 100}),
                 (f"{GAMMA}/sports", None)):
    meta, body = get(url, prm)
    meta["n"] = len(body) if isinstance(body, list) else None
    p["variants"].append(meta)
    if url.endswith("/sports") and isinstance(body, list):
        p["sports"] = [x for x in body if "nfl" in json.dumps(x).lower()][:5]
    if evs is None and isinstance(body, list) and body and url.endswith("/events"):
        evs = body
p["events_call"] = p["variants"][0]
cond = None
if isinstance(evs, list):
    p["n_events"] = len(evs)
    p["titles"] = [e.get("title") for e in evs[:40]]
    mk = [m for e in evs for m in (e.get("markets") or [])]
    p["n_markets"] = len(mk)
    if mk:
        p["market_shape"] = shape(mk[0])
        top = sorted(mk, key=lambda m: float(m.get("volume") or 0), reverse=True)[:12]
        p["top_markets"] = [{f: m.get(f) for f in ("question", "conditionId", "outcomes", "outcomePrices",
                                                   "volume", "volume24hr", "liquidity", "endDate")} for m in top]
        cond = top[0].get("conditionId")
if cond:
    meta, tr = get(f"{DATA}/trades", {"market": cond, "limit": 200})
    p["trades_call"] = meta
    if isinstance(tr, list):
        p["trades_n"] = len(tr)
        p["trades_shape"] = shape(tr[:1])
        p["trades_head"] = [{k_: t.get(k_) for k_ in ("side", "outcome", "size", "price", "timestamp")} for t in tr[:5]]

# ---------------------------------------------------------------- Action Network: does it carry them?
a = out["actionnet"]
meta, sb = get("https://api.actionnetwork.com/web/v2/scoreboard/nfl",
               {"period": "game", "bookIds": "15,30,49,68,69,71,75,4727,4795"})
a["call"] = meta
if sb:
    ids = {}
    for g in sb.get("games") or []:
        for b, blk in (g.get("markets") or {}).items():
            ids[b] = ids.get(b, 0) + 1
    a["book_ids_seen"] = ids
    for g in sb.get("games") or []:
        for b in ("4727", "4795"):
            blk = (g.get("markets") or {}).get(b)
            if blk:
                a.setdefault("sample", {})[b] = shape(blk)
        if a.get("sample"):
            ev = lambda b: ((g.get("markets") or {}).get(b) or {}).get("event") or {}
            a["game"] = {t["id"]: t.get("full_name") for t in g.get("teams", [])}
            a["compare"] = {b: {m: [{f: o.get(f) for f in ("side", "team_id", "value", "odds", "bet_info")}
                                    for o in ev(b).get(m, [])] for m in ("moneyline", "spread", "total")}
                            for b in ("69", "15", "4727", "4795")}
            break

os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(out, open(OUT, "w"), indent=1, default=str)
print(json.dumps({"kalshi_series": [s["ticker"] for s in nfl_series][:15],
                  "kalshi_events": {t: r.get("n_markets") for t, r in k["events"].items()},
                  "kalshi_trades": k.get("trades_n"), "poly_events": p.get("n_events"),
                  "poly_trades": p.get("trades_n"), "an_books": a.get("book_ids_seen")}, indent=1))
