"""Walk-forward machine learning over the graded games, NFL and CBB.

    python3 ml.py            -> ML.md at the repo root, data/ml.json

What it is: one L2-regularised logistic regression per sport x market, predicting
whether side A (over / home) wins, from what was known at the closing snapshot:
ticket and money splits, line movement, the Pinnacle gap and limit, book breadth,
volume and every signal's call.

Why walk-forward and nothing else: the model for day D is trained ONLY on games that
finished before day D, then predicts day D, then the window moves. Every prediction is
out-of-sample in time. A model fit to all games and scored on the same games would
"find" an edge in pure noise -- the failure this repo was built to prevent.

What it is not, yet: evidence. The feature list and thresholds were chosen on
2026-12-13 after looking at this data, so rows before FROZEN are a walk-forward
BACKTEST (honest in time, but the design saw the data). Only rows on or after FROZEN
are FORWARD. NFL has ~86 games: expect noise there; CBB (~1,600) is the real test.
Changing a feature, threshold or regulariser means a new FROZEN date.
"""
import json, math, sys, datetime as dt, collections
import numpy as np

FROZEN = "2026-12-13"
EDGE = 0.03          # bet only when model probability beats the no-vig price by 3 pts
L2 = 3.0             # strong: few games per feature
SPORTS = {
    "nfl": {"games": "nfl/graded/games.json", "min_train": 40},
    "cbb": {"games": "cbb/graded/games.json", "min_train": 300},
}
MARKETS = ("total", "spread", "moneyline")


def sides(mk):
    return ("over", "under") if mk == "total" else ("home", "away")


def kickoff(g):
    return (g.get("kickoff") or g.get("tip") or "")[:10]


def score(g):
    f = g.get("final")
    if isinstance(f, dict):
        return f.get("as"), f.get("hs")
    try:
        return tuple(int(x) for x in str(f).split("-"))
    except Exception:
        return None, None


def implied(o):
    return (-o / (-o + 100)) if o < 0 else (100 / (o + 100))


def outcome(g, mk, snap):
    """1 if side A won, 0 if side B won, None on push or missing data."""
    a, h = score(g)
    if a is None or h is None:
        return None
    A = sides(mk)[0]
    line = (snap.get("line") or {}).get(A)
    if mk == "total":
        if line is None:
            return None
        d = a + h - line
        return None if d == 0 else int(d > 0)
    if mk == "spread":
        if line is None:
            return None
        d = (h - a) + line
        return None if d == 0 else int(d > 0)
    return None if a == h else int(h > a)


def features(snap, mk, sigs):
    A, B = sides(mk)
    t, m = snap.get("tix") or {}, snap.get("mny") or {}
    line, opn = snap.get("line") or {}, snap.get("open_side") or {}
    odds = snap.get("odds") or {}
    pin = snap.get("pin_side") or {}
    books = snap.get("books") or {}
    c = snap.get("calls") or {}
    f = [
        (t.get(A) or 50) / 100,
        (m.get(A) or 50) / 100,
        ((m.get(A) or 50) - (t.get(A) or 50)) / 100,
        (line.get(A) - opn.get(A)) if line.get(A) is not None and opn.get(A) is not None else 0.0,
        (pin.get(A) - line.get(A)) if pin.get(A) is not None and line.get(A) is not None else 0.0,
        1.0 if pin.get(A) is not None else 0.0,
        math.log10(snap["pin_lim"]) if snap.get("pin_lim") else 0.0,
        (books.get("books_up") or 0) - (books.get("books_dn") or 0),
        math.log10((snap.get("nb") or 0) + 1),
        implied(odds[A]) if odds.get(A) is not None else 0.5,
    ]
    f += [1.0 if c.get(s) == A else (-1.0 if c.get(s) == B else 0.0) for s in sigs]
    return f


def fit(X, y):
    mu, sd = X.mean(0), X.std(0)
    sd[sd == 0] = 1
    Z = (X - mu) / sd
    Z = np.hstack([np.ones((len(Z), 1)), Z])
    w = np.zeros(Z.shape[1])
    for _ in range(400):                       # Newton steps converge in a handful
        p = 1 / (1 + np.exp(-Z @ w))
        reg = L2 * np.r_[0, w[1:]]
        g = Z.T @ (p - y) + reg
        H = (Z.T * (p * (1 - p))) @ Z + L2 * np.diag(np.r_[0, np.ones(len(w) - 1)])
        step = np.linalg.solve(H, g)
        w -= step
        if np.abs(step).max() < 1e-8:
            break
    return mu, sd, w


def predict(model, X):
    mu, sd, w = model
    Z = np.hstack([np.ones((len(X), 1)), (X - mu) / sd])
    return 1 / (1 + np.exp(-Z @ w))


def units(o, won):
    return (o / 100 if o > 0 else 100 / abs(o)) if won else -1.0


def run(sport):
    cfg = SPORTS[sport]
    games = [g for g in json.load(open(cfg["games"])) if g.get("final") is not None]
    sigs = sorted({s for g in games for mk in MARKETS
                   for s in (((g["markets"].get(mk) or {}).get("close") or {}).get("calls") or {})})
    res = {}
    for mk in MARKETS:
        rows = []
        for g in games:
            snap = (g["markets"].get(mk) or {}).get("close")
            if not snap:
                continue
            y = outcome(g, mk, snap)
            odds = snap.get("odds") or {}
            A, B = sides(mk)
            if y is None or odds.get(A) is None or odds.get(B) is None:
                continue
            rows.append((kickoff(g), features(snap, mk, sigs), y, odds[A], odds[B]))
        rows.sort(key=lambda r: r[0])
        days = sorted({r[0] for r in rows})
        bets = []
        for d in days:
            train = [r for r in rows if r[0] < d]
            test = [r for r in rows if r[0] == d]
            if len(train) < cfg["min_train"]:
                continue
            model = fit(np.array([r[1] for r in train], float), np.array([r[2] for r in train], float))
            p = predict(model, np.array([r[1] for r in test], float))
            for r, pa in zip(test, p):
                ia, ib = implied(r[3]), implied(r[4])
                fa = ia / (ia + ib)                 # no-vig probability of side A
                if pa - fa >= EDGE:
                    bets.append((d, "A", r[2] == 1, r[3]))
                elif fa - pa >= EDGE:
                    bets.append((d, "B", r[2] == 0, r[4]))
        res[mk] = {"rows": len(rows), "bets": bets}
    return games, sigs, res


def summarise(bets):
    n = len(bets)
    w = sum(1 for b in bets if b[2])
    u = sum(units(b[3], b[2]) for b in bets)
    be = 100 * sum(implied(b[3]) for b in bets) / n if n else 0
    return n, w, u, be


def main():
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    out = ["# Walk-forward ML", "", f"Generated {now} by `ml.py`. Frozen {FROZEN}.", "",
           "One regularised logistic regression per sport x market, retrained before every",
           "game day on finished games only, then used to predict that day. Bets when the",
           f"model beats the no-vig price by {int(EDGE*100)} points. Graded at the closing price.", "",
           f"**BACKTEST rows (before {FROZEN}) are walk-forward but the design saw the data.**",
           "Only FORWARD rows are evidence. NFL has too few games for this to mean much yet.", "",
           "**Sanity check:** a model with no edge should land near break-even minus the vig",
           "(about -4.5% at -110). A big positive or negative BACKTEST number is first a",
           "question about leakage, not a discovery.", ""]
    js = {"generated": now, "frozen": FROZEN}
    for sport in SPORTS:
        games, sigs, res = run(sport)
        out += [f"## {sport.upper()} -- {len(games)} graded games, {len(sigs)} signal features", "",
                "| market | half | bets | W-L | hit % | break-even % | units | ROI % |",
                "|---|---|---|---|---|---|---|---|"]
        js[sport] = {}
        for mk in MARKETS:
            for half, sel in (("BACKTEST", lambda b: b[0] < FROZEN), ("FORWARD", lambda b: b[0] >= FROZEN)):
                bs = [b for b in res[mk]["bets"] if sel(b)]
                n, w, u, be = summarise(bs)
                js[sport][f"{mk}_{half}"] = {"bets": n, "W": w, "units": round(u, 2)}
                if not n:
                    out.append(f"| {mk} | {half} | 0 | - | - | - | - | - |")
                    continue
                out.append(f"| {mk} | {half} | {n} | {w}-{n-w} | {100*w/n:.1f} | {be:.1f} | "
                           f"{u:+.2f} | {100*u/n:+.1f} |")
        out.append("")
    open("ML.md", "w").write("\n".join(out) + "\n")
    json.dump(js, open("data/ml.json", "w"), indent=1)
    print("wrote ML.md", file=sys.stderr)


if __name__ == "__main__":
    main()
