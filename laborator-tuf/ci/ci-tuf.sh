#!/usr/bin/env bash
# Coada #97 (C-181): the cyber-universe CI on the TUF laptop. Every 10 minutes: the tips of `main` and `wip/*` on GitHub;
# the newest commit not tested yet (main first) gets the build + every QEMU scenario, through the repo's own
# tools/candidat.sh (parallel copies, build locks, the `ports` lock), at low priority (nice 19, idle I/O).
# Only the tip of a branch is tested (older commits in between are skipped, like CI's cancel-in-progress); a commit
# that only changes documents (docs/, *.md, tests/screens/) is noted and skipped, like CI's paths-ignore.
# Result: laborator-tuf/teste-os.md (a red main also: rosu-main.md).
#
#   ci-tuf.sh              forever (service ci/cyber-ci-tuf.service)
#   ci-tuf.sh --o-data     one pass, then exit
# Work folder: ~/laborator-ci. No secrets; pushes use gh's login.
#--
set -uo pipefail
export LC_ALL=C.UTF-8
HUB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
CI="$HOME/laborator-ci"
URL="https://github.com/Adriancu91/cyber-universe.git"
SLOTS=$(cat "$CI/locuri" 2>/dev/null || echo 6)
mkdir -p "$CI"
touch "$CI/testate.txt"
log() { echo "[ci-tuf $(date '+%m-%d %H:%M')] $*" | tee -a "$CI/ci-tuf.log"; }
exec 6>"$CI/ci-tuf.lock"
flock -n 6 || { echo "ci-tuf: ruleaza deja"; exit 0; }
[[ -f "$HOME/.cargo/env" ]] && source "$HOME/.cargo/env"

gpush() { git -c credential.helper= -c credential.helper='!gh auth git-credential' push -q; }

report() {   # $1 = row for the table, $2 = branch and commit (for the commit message)
    cd "$HUB" || return
    git pull -q --rebase 2>/dev/null
    local f=laborator-tuf/teste-os.md
    if [[ ! -f $f ]]; then
        printf '# Testele OS-ului pe TUF (coada #97)\n\nScrise de `laborator-tuf/ci/ci-tuf.sh`: build + toate scenariile QEMU, pe vârful lui `main` și al ramurilor `wip/*`, cu prioritate mică. Cel mai nou rând e primul.\n\n| Când | Ramura | Commit | Rezultat | Ce a picat | Durata |\n|---|---|---|---|---|---|\n' > $f
    fi
    python3 - "$f" "$1" <<'EOF'
import sys
p, row = sys.argv[1], sys.argv[2]
lines = open(p).read().split("\n")
i = next(k for k, l in enumerate(lines) if l.startswith("|---"))
lines.insert(i + 1, row)
open(p, "w").write("\n".join(lines))
EOF
    "$HUB/laborator-tuf/ci/nota-rosu.sh" "$1" "$2"
    git add $f && git -c user.name="Laborator TUF" -c user.email="adriancu91@users.noreply.github.com" commit -q -m "lab #97: testele OS pe TUF — $2" \
        && { gpush 2>/dev/null || { git pull -q --rebase && gpush; }; }
}

# The build folders of the copies grow with every new test feature (~110 GB each by 17 dec 2026, the disk filled up).
# Under CI_MIN_GB free, every copy but the first loses its cargo folders (build/target-*): only what the next build
# makes again, never sources, results or logs. Adrian's "Da, goleste", 18 dec 2026.
free_space() {
    local min="${CI_MIN_GB:-80}" free
    free=$(df -BG --output=avail "$CI" | tail -1 | tr -dc '0-9')
    (( free >= min )) && return
    log "doar ${free} GB liberi (sub ${min}): golesc build/target-* in copiile 2..$SLOTS"
    local s
    for s in $(seq 2 "$SLOTS"); do
        nice -n 19 ionice -c3 rm -rf "$CI/lucru/s$s/build/"target-*
    done
    log "dupa golire: $(df -BG --output=avail "$CI" | tail -1 | tr -dc '0-9') GB liberi"
}

one_pass() {
    free_space
    [[ -d "$CI/unelte/.git" ]] || git clone -q "$URL" "$CI/unelte" || { log "clone a picat"; return; }
    git -C "$CI/unelte" fetch -q origin '+refs/heads/main:refs/remotes/origin/main' '+refs/heads/wip/*:refs/remotes/origin/wip/*' || { log "fetch a picat"; return; }
    git -C "$CI/unelte" checkout -q --force origin/main
    # The branch: ci/alege-ramura.sh (prioritate.txt, main, then wip/* newest first; merged / old wip/* skipped).
    local pick="" branch=""
    read -r pick branch < <("$HUB/laborator-tuf/ci/alege-ramura.sh" "$CI")
    [[ -z $pick ]] && return 1
    local short=${pick:0:7} when; when=$(date '+%d.%m %H:%M')
    # Documents only since the last commit tested on this branch: noted, not run (the first one of a branch always runs).
    local base; base=$(awk -v b="$branch" '$3 == b && $2 ~ /^[0-9]+$/ {s = $1} END {print s}' "$CI/testate.txt")
    if [[ -n $base ]] && git -C "$CI/unelte" cat-file -e "$base^{commit}" 2>/dev/null \
        && ! git -C "$CI/unelte" diff --name-only "$base" "$pick" | grep -vqE '^(docs/|tests/screens/)|\.md$'; then
        echo "$pick doar-documente $branch" >> "$CI/testate.txt"
        log "$branch $short: doar documente, sarit"
        return 0
    fi
    # Every scenario of that commit.
    git -C "$CI/unelte" show "$pick:tests/scenarios.txt" | grep -v '^[[:space:]]*#' | sed -n 's/^\([a-z0-9][a-z0-9._-]*\)[[:space:]]*|.*/\1/p' > "$CI/toate.txt"
    log "$branch $short: $(wc -l < "$CI/toate.txt") scenarii, $SLOTS locuri"
    local t0; t0=$(date +%s)
    CYBER_NET=1 CYBER_CANDIDAT_DIR="$CI/lucru" CYBER_CANDIDAT_URL="$URL" nice -n 19 ionice -c3 \
        "$CI/unelte/tools/candidat.sh" --commit "$pick" --set "$CI/toate.txt" --locuri "$SLOTS" --constructii 2 > "$CI/ultima.txt" 2>&1
    local rc=$? dur=$(( $(date +%s) - t0 ))
    local d="$((dur / 3600)) h $((dur % 3600 / 60)) min"
    local passed failed
    passed=$(grep -c '\] TRECE ' "$CI/lucru/candidat.log" 2>/dev/null)
    failed=$(grep '\] PICA ' "$CI/lucru/candidat.log" 2>/dev/null | sed 's/.*PICA  *\([^ ]*\).*/\1/' | tr '\n' ' ')
    if (( rc == 0 )); then
        report "| $when | \`$branch\` | \`$short\` | **verde** ($passed scenarii) | — | $d |" "$branch $short"
    else
        local why=${failed:-$(tail -1 "$CI/lucru/candidat.log" 2>/dev/null | sed 's/^\[candidat [0-9:]*\] //' | cut -c1-120)}
        report "| $when | \`$branch\` | \`$short\` | **roșu** ($passed trecute) | $why | $d |" "$branch $short"
    fi
    echo "$pick $rc $branch" >> "$CI/testate.txt"
    log "$branch $short: cod $rc, $d"
    return 0
}

# Note (20 Dec 2026): the branch choice moved to ci/alege-ramura.sh. A running copy of this loop reads the lines below
# from the file at a fixed byte offset (bash), so this block keeps the tail where it was; trim it only with the loop stopped.
#......................................................................................................................
#......................................................................................................................
#......................................................................................................................
#.......................................................................................................
if [[ "${1:-}" == "--o-data" ]]; then one_pass; exit 0; fi
# One pass, then the script starts again from its file (a newer ci-tuf.sh from the hub takes effect at once).
one_pass || sleep 600
(cd "$HUB" && git pull -q --rebase 2>/dev/null)
exec 6>&-
exec "$0"
