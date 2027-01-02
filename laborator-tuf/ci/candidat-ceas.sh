#!/usr/bin/env bash
# C-193 nr. 3 (SG-3, SG-13 a): the board-candidate bench on TUF. Run every 5 minutes by cyber-candidat.timer.
# The newest commit of `main` from the last 2 days with `[candidat]` in its message, not tried yet, gets the board's
# safety set through the repo's tools/candidat.sh (a clean copy of main in ~/laborator-ci/candidat-unelte); when it
# passes, a prerelease `cand-NNNx` on GitHub. The row goes to laborator-tuf/teste-os.md, like the CI loop's.
# Priority on TUF (RESURSE.md, "Bancul de teste"): the candidate is (1), the CI loop runs at nice 19, the candidate at
# nice 5, 4 QEMU (64 GB RAM shared with the loop's 6); both hold the same `ports` lock (~/cyber-candidat/locks/ports.lock -> the loop's), so fixed ports never clash.
# A commit is tried once (~/laborator-ci/candidati.txt: "<sha> <code>" once it ends); a red one waits for a new
# `[candidat]` commit. A try cut by a reboot or a power cut has no code there, so the next pass runs it again.
set -uo pipefail
export LC_ALL=C.UTF-8
HUB="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
CI="$HOME/laborator-ci"
URL="https://github.com/Adriancu91/cyber-universe.git"
T="$CI/candidat-unelte"
exec 6>"$CI/candidat-ceas.lock"
flock -n 6 || exit 0
# C-221 (Adrian, DECIZII 1 Jan 15:38, until 5 Jan): one heavy task at a time. While the lab holds
# ~/laborator-sim/SARCINA-GREA (a simulation, a model test), the candidate waits for a later pass (the timer, 5 min).
[[ -e "$HOME/laborator-sim/SARCINA-GREA" ]] && exit 0
[[ -f "$HOME/.cargo/env" ]] && source "$HOME/.cargo/env"
# M-17 (23 Dec): every upload with a speed limit, so the relay always has room (gh-lent/gh: `release create` and
# `release upload` go through curl --limit-rate, CYBER_UPLOAD_LIMIT, default 250k; every other gh command is the real one).
export PATH="$HUB/laborator-tuf/ci/gh-lent:$PATH"
touch "$CI/candidati.txt"
mkdir -p "$HOME/cyber-candidat/locks" "$CI/lucru/locks"
[[ -e "$HOME/cyber-candidat/locks/ports.lock" ]] || ln -s "$CI/lucru/locks/ports.lock" "$HOME/cyber-candidat/locks/ports.lock"

[[ -d "$T/.git" ]] || git clone -q "$URL" "$T" || exit 1
git -C "$T" fetch -q origin || exit 1
git -C "$T" checkout -q --force origin/main || exit 1
sha=""
while read -r c; do
    grep -q "^$c [0-9]" "$CI/candidati.txt" || { sha=$c; }
    break
done < <(git -C "$T" log origin/main --since="2 days ago" --grep='[candidat]' --fixed-strings --format=%H)
[[ -n $sha ]] || exit 0
# Adrian's decision of 23 Dec 22:05: the candidate is built alone; the CI loop's pass waits (SIGSTOP) while it runs,
# and goes on after it, whatever the way out (the trap).
# The centre's safety measure of 24 Dec 04:07 (M-29), as on 23 Dec 22:05 (Adrian): the candidate is built alone. The
# bench's launchers wait (banc-asteapta.py stop: no new test starts, the running ones end in their time) and go on
# after it, whatever the way out (the trap); gh-lent lets them go on already during the upload.
python3 "$HUB/laborator-tuf/ci/banc-asteapta.py" stop
# The bench goes on after the candidate, unless the lab holds it paused (~/laborator-sim/BANC-PAUZA, C-221).
trap '[[ -e "$HOME/laborator-sim/BANC-PAUZA" ]] || python3 "$HUB/laborator-tuf/ci/banc-asteapta.py" cont' EXIT
short=${sha:0:7}; when=$(date '+%d.%m %H:%M'); t0=$(date +%s)
echo "[candidat-ceas $(date '+%m-%d %H:%M')] main $short: setul placii"
CYBER_NET=1 CYBER_CANDIDAT_DIR="$HOME/cyber-candidat" CYBER_CANDIDAT_URL="$URL" nice -n 5 \
    "$T/tools/candidat.sh" --commit "$sha" --publica --locuri 4 > "$CI/candidat-ultima.txt" 2>&1
rc=$?
# The safety set passed but the upload failed (GitHub HTTP 408 on the big images, 13 Dec and 19 Dec): `gh release create`
# leaves a draft with the files it managed to send. Each missing file goes into that draft (3 tries each, `--clobber`),
# then the draft becomes the prerelease; with no draft left, the whole release is created again (up to 3 times).
# The files and their SHA256SUMS stay where candidat.sh left them.
lg="$HOME/cyber-candidat/candidat.log"
REPO=Adriancu91/cyber-universe
bad=$(sed -n 's/.*publicarea \(cand-[0-9a-z]*\) a picat.*/\1/p' "$lg" | tail -1)
rel=$(grep "CANDIDAT BUN: $short" "$lg" | tail -1 | sed -n 's/.*fisierele in \(.*\)$/\1/p')
notes="Candidat de placa, NU Release: setul de siguranta al placii a trecut pe TUF ($(grep -c '\] TRECE ' "$lg") scenarii). CI-ul complet urmeaza; os-NNN il inlocuieste. (Publicare reluata dupa o incarcare picata.)"
if (( rc != 0 )) && [[ -n $bad && -d $rel ]] && grep -q "$sha" "$rel/CANDIDAT" && (cd "$rel" && sha256sum -c --quiet SHA256SUMS); then
    draft=$(gh api "repos/$REPO/releases" --jq ".[] | select(.draft and .tag_name == \"$bad\") | .id" 2> /dev/null | head -1)
    if [[ -n $draft ]]; then
        have=$(gh api "repos/$REPO/releases/$draft" --jq '.assets[] | select(.state == "uploaded") | "\(.name) \(.size)"' 2> /dev/null)
        ok=1
        for f in "$rel"/*; do
            grep -qxF "$(basename "$f") $(stat -c %s "$f")" <<< "$have" && continue
            sent=0
            for i in 1 2 3; do
                sleep 20
                gh release upload "$bad" "$f" --repo "$REPO" --clobber >> "$lg" 2>&1 && { sent=1; break; }
            done
            (( sent )) || { ok=0; break; }
        done
        (( ok )) && gh release edit "$bad" --repo "$REPO" --draft=false --prerelease --title "$bad (candidat de placa)" --notes "$notes" >> "$lg" 2>&1 \
            && { echo "[candidat $(date +%T)] publicat $bad (reluat in ciorna ramasa)" >> "$lg"; rc=0; }
    else
        for i in 1 2 3; do
            sleep 60
            gh release create "$bad" --repo "$REPO" --target "$sha" --prerelease --title "$bad (candidat de placa)" --notes "$notes" \
                "$rel"/* >> "$lg" 2>&1 && { echo "[candidat $(date +%T)] publicat $bad (reluat, incercarea $i)" >> "$lg"; rc=0; break; }
        done
    fi
fi
echo "$sha $rc" >> "$CI/candidati.txt"
dur=$(( $(date +%s) - t0 )); d="$((dur / 60)) min"
log="$HOME/cyber-candidat/candidat.log"
tag=$(sed -n 's/.*publicat \(cand-[0-9a-z]*\).*/\1/p' "$log" | tail -1)
n=$(grep -c '\] TRECE ' "$log")
if (( rc == 0 )); then
    row="| $when | \`main\` [candidat] | \`$short\` | **candidat bun** \`${tag:-nepublicat}\` ($n scenarii) | — | $d |"
else
    why=$(grep '\] PICA ' "$log" | sed 's/.*PICA  *\([^ ]*\).*/\1/' | tr '\n' ' ')
    why=${why:-$(tail -1 "$log" | sed 's/^\[candidat [0-9:]*\] //' | cut -c1-120)}
    row="| $when | \`main\` [candidat] | \`$short\` | **candidat picat** ($n trecute) | $why | $d |"
fi
echo "[candidat-ceas $(date '+%m-%d %H:%M')] main $short: cod $rc, $d ${tag:-}"
cd "$HUB" || exit 1
git pull -q --rebase 2>/dev/null
python3 - laborator-tuf/teste-os.md "$row" <<'P'
import sys
p, row = sys.argv[1], sys.argv[2]
lines = open(p).read().split("\n")
i = next(k for k, l in enumerate(lines) if l.startswith("|---"))
lines.insert(i + 1, row)
open(p, "w").write("\n".join(lines))
P
gpush() { git -c credential.helper= -c credential.helper='!gh auth git-credential' push -q; }
git add laborator-tuf/teste-os.md && git -c user.name="Laborator TUF" -c user.email="adriancu91@users.noreply.github.com" \
    commit -q -m "lab: candidatul de placa main $short ${tag:-}" && { gpush 2>/dev/null || { git pull -q --rebase && gpush; }; }
exit 0
