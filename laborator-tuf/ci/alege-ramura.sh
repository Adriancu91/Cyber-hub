#!/usr/bin/env bash
# Called by ci-tuf.sh (#97) once per pass: prints "<sha> <branch>" of the next commit to test, nothing when all are done.
#   alege-ramura.sh CI_DIR      (CI_DIR = ~/laborator-ci: unelte/ = the clone, testate.txt = what was tested)
# Order: the branches in ci/prioritate.txt (a branch waiting for a handover, set by the command centre, REGULI.md §4,
# 9 dec 2026), then main, then wip/* newest first.
# A wip/* tip already in main is covered by main's run; a wip/* branch with no commit in the last 2 days is left behind
# (old, abandoned or replaced: on 20 Dec 2026 the loop spent 2 h 20 min each on e-mail branches merged long before).
# Both are noted in testate.txt ("unit-in-main" / "vechi") and never run; a branch in prioritate.txt always runs.
set -uo pipefail
CI="${1:?CI_DIR}"
HUB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
G=(git -C "$CI/unelte")
old=$(( $(date +%s) - 2 * 86400 ))
while read -r kind ref sha when; do
    [[ -z ${sha:-} ]] && continue
    grep -q "^$sha" "$CI/testate.txt" && continue
    if [[ $kind == wip ]]; then
        if "${G[@]}" merge-base --is-ancestor "$sha" origin/main 2> /dev/null; then
            echo "$sha unit-in-main ${ref#refs/remotes/origin/}" >> "$CI/testate.txt"; continue
        fi
        if (( when < old )); then
            echo "$sha vechi ${ref#refs/remotes/origin/}" >> "$CI/testate.txt"; continue
        fi
    fi
    echo "$sha ${ref#refs/remotes/origin/}"
    exit 0
done < <(
    grep -v '^[[:space:]]*#' "$HUB/laborator-tuf/ci/prioritate.txt" 2> /dev/null | sed 's/[[:space:]]//g' | grep . | while read -r b; do
        "${G[@]}" for-each-ref --format='prio %(refname) %(objectname) %(committerdate:unix)' "refs/remotes/origin/$b"
    done
    "${G[@]}" for-each-ref --format='main %(refname) %(objectname) %(committerdate:unix)' refs/remotes/origin/main
    "${G[@]}" for-each-ref --sort=-committerdate --format='wip %(refname) %(objectname) %(committerdate:unix)' 'refs/remotes/origin/wip/'
)
