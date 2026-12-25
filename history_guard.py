#!/usr/bin/env python3
"""Fail loudly when a grader changes a result it had ALREADY graded.

Why (2026-12-24): nfl_fdref loaded a rolling 10 days of FanDuel lobby files, so on 12-23
the 12-13 files aged out and 11 finished games were silently re-graded off a frozen line.
follow_move totals went 36-17 -> 31-18 with zero new games and no code change, and
nothing flagged it -- Justin saw it in a chat. A finished game's graded result should
only change when someone changes the grading code on purpose.

Usage (in a grader, after it writes, before commit):
    python3 history_guard.py <graded.json> [<graded.json> ...]
Compares each file against `git show HEAD:<file>`. Prints every finished entry whose
graded calls changed or that disappeared, writes data/_history_guard_<HG_NAME>.json, and exits 1 if
any did, so the run shows RED. The new file is still committed by the next step (it is
the grader's real output); the RED run and the report are the alarm. Set
HISTORY_GUARD_OK="<reason>" in the commit/run when a change is intended (a grading fix).
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def key(e):
    if e.get("gid") is not None:
        return str(e["gid"])
    return "|".join(str(e.get(k)) for k in ("game", "kickoff", "tip", "period", "kind",
                                            "market", "player", "stat"))


def graded(e):
    """Every *_graded block: top-level (periods/props) or under markets (games)."""
    out = {k: v for k, v in e.items() if k.endswith("_graded")}
    for mk, m in (e.get("markets") or {}).items():
        if isinstance(m, dict):
            for k, v in m.items():
                if k.endswith("_graded"):
                    out[f"{mk}.{k}"] = v
    return out


def diff(path):
    try:
        old = json.loads(subprocess.run(["git", "show", f"HEAD:{path}"], cwd=ROOT,
                                        capture_output=True, text=True, check=True).stdout)
    except Exception:
        return None      # new file / no history: nothing to compare
    new = json.load(open(os.path.join(ROOT, path)))
    O = {key(e): e for e in old}
    N = {key(e): e for e in new}
    changed, dropped = [], []
    for k, e in O.items():
        if k not in N:
            dropped.append({"key": k, "game": e.get("game")})
            continue
        go, gn = graded(e), graded(N[k])
        if go != gn:
            sigs = sorted({f"{blk}:{s}" for blk in set(go) | set(gn)
                           for s in set((go.get(blk) or {})) | set((gn.get(blk) or {}))
                           if (go.get(blk) or {}).get(s) != (gn.get(blk) or {}).get(s)})
            changed.append({"key": k, "game": e.get("game"),
                            "when": e.get("kickoff") or e.get("tip"), "calls": sigs[:12]})
    return {"file": path, "old": len(O), "new": len(N), "changed": changed, "dropped": dropped}


def main(paths):
    rep = [r for r in (diff(p) for p in paths) if r]
    bad = sum(len(r["changed"]) + len(r["dropped"]) for r in rep)
    ok = os.environ.get("HISTORY_GUARD_OK")
    for r in rep:
        print(f"history_guard {r['file']}: {r['old']} -> {r['new']} entries, "
              f"{len(r['changed'])} re-graded, {len(r['dropped'])} dropped")
        for c in r["changed"][:25]:
            print(f"::error::RE-GRADED finished entry {c['when']} {c['game']}: {', '.join(c['calls'])}")
        for d in r["dropped"][:25]:
            print(f"::error::DROPPED graded entry {d['game']} ({d['key']})")
    out = os.path.join(ROOT, "data", f"_history_guard_{os.environ.get('HG_NAME', 'all')}.json")
    prev = []
    try:
        prev = json.load(open(out)).get("runs", [])[-49:]
    except Exception:
        pass
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"runs": prev + [{"files": rep, "bad": bad, "intended": ok}]}, open(out, "w"), indent=1)
    if bad and not ok:
        print(f"::error::history_guard: {bad} already-graded entries changed with no declared "
              "grading change. A finished game's result must not move on its own.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
