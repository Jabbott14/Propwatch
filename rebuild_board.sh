#!/usr/bin/env bash
# Rebuild today's board and method ranking from the newest snapshots, locally (~3 min for NFL).
#   bash rebuild_board.sh nfl        (or cbb, props, periods)
# Use when BOARD.md is stale before a card. The graders live inside their workflow files, so
# this extracts and runs the same code. It writes files; do not commit them from a session.
set -euo pipefail
s=${1:-nfl}; tmp=$(mktemp)
python3 - "$s" > "$tmp" <<'PY2'
import sys, textwrap
L = open(f".github/workflows/grade_{sys.argv[1]}.yml").read().split("\n")
i = next(k for k, l in enumerate(L) if "<<'PY'" in l)
j = next(k for k in range(i + 1, len(L)) if L[k].strip() == "PY")
print(textwrap.dedent("\n".join(L[i + 1:j])))
PY2
python3 "$tmp" .
case $s in nfl|cbb) python3 methods.py "$s";; esac
