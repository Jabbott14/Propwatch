#!/usr/bin/env bash
# Commit generated files and push, surviving a lost push race.
#
#   ci_push.sh "<commit msg>" "<regen cmd>" "<regen paths>" <path>...
#
# <path>...      everything this job writes (passed to `git add`).
# <regen paths>  the subset that OTHER workflows also write (e.g. cards.json CARDS.md,
#                written by cards.yml, hypotheses.yml and by hand-logging sessions).
# <regen cmd>    rebuilds <regen paths> from whatever is on main (e.g. cardlog.py maintain).
#
# Why (2026-12-21): the old loop was `git pull --rebase && git push`, retried 4x. When the
# rebase hit a CONTENT conflict the repo was left mid-rebase, every retry failed with
# "unmerged files", and the job exited 1 -- discarding the WHOLE run's work. hypotheses.yml
# lost 5 runs that way 12-14..12-21 (4 on cards.json/CARDS.md, which cards.yml writes too),
# taking cbb/HYPOTHESES.md, ML.md and the NFL tables with them.
#
# On conflict this aborts the rebase, keeps this run's own outputs, takes main's copy of
# the shared files, and REGENERATES them on top of main -- never a hunk-level merge of
# cards.json, which could silently drop a hand-logged play.
set -u
msg=$1; regen=$2; read -r -a shared <<< "$3"; shift 3

git add -- "$@"
git diff --staged --quiet && { echo "nothing to commit"; exit 0; }
git commit -q -m "$msg"

for i in 1 2 3 4 5; do
  if git pull -q --rebase --autostash; then
    git push -q && exit 0
    sleep 7; continue
  fi
  echo "::warning::push race attempt $i: rebase conflict in $(git diff --name-only --diff-filter=U | tr '\n' ' ')"
  git rebase --abort 2>/dev/null || true
  keep=$(mktemp -d)
  # this run's own outputs = files our commit changed, minus the shared ones
  git diff-tree --no-commit-id --name-only -r HEAD | while read -r f; do
    for s in "${shared[@]}"; do [ "$f" = "$s" ] && continue 2; done
    [ -e "$f" ] && mkdir -p "$keep/$(dirname "$f")" && cp -p "$f" "$keep/$f"
  done
  git fetch -q origin "$(git rev-parse --abbrev-ref HEAD)" || { sleep 7; continue; }
  git reset -q --hard FETCH_HEAD
  cp -rp "$keep/." . && rm -rf "$keep"
  if [ -n "$regen" ]; then bash -c "$regen" || exit 1; fi
  git add -- "$@"
  git diff --staged --quiet && { echo "nothing left to commit after rebuild"; exit 0; }
  git commit -q -m "$msg (rebuilt on main after push race)"
  sleep $((RANDOM % 5 + 2))
done
exit 1
