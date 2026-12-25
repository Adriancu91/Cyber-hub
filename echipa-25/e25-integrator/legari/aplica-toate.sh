#!/usr/bin/env bash
# Applies the e25-integrator bindings (legari/) to a clean clone of cyber-universe, in the tested order, and checks them:
# git apply --check before each one, cargo check of the kernel (3 feature sets, warnings compared with the base),
# the tests of the bound crates (on a copy, for the host), then the QEMU scenarios with tools/test.sh.
# Written by e25-integrator (team 25) for the OS session; it changes only the working tree of the OS clone it is given
# (no commit, no push). Stops at the first failure and says where.
#
#   bash aplica-toate.sh <hub clone> <OS clone> [--cu-memoria] [--fara-qemu] [--fara-avertismente] [--doar-aplica] [--fara-r16-1]
#     --cu-memoria         also the last binding (memoria/): ONLY after Adrian's decision (centre's note 13:32 (4))
#     --fara-qemu          skip tools/test.sh (apply + cargo check + crate tests only)
#     --fara-avertismente  skip the base cargo check (no warning comparison; faster)
#     --doar-aplica        only apply (no checks at all)
#     --fara-r16-1         go on although R16-1 (kernel, e25-revizie-os) is not in the clone; without it a power cut can hurt a file
# Exit code: 0 = all passed; 1 = something failed (the message names it); 2 = wrong arguments / not a clean clone.
set -uo pipefail
export LC_ALL=C.UTF-8

[ $# -ge 2 ] || { sed -n '6,13p' "$0"; exit 2; }
HUB=$(cd "$1" && pwd) || exit 2
OS=$(cd "$2" && pwd) || exit 2
shift 2
CU_MEMORIA=0; QEMU=1; BAZA=1; DOAR=0; FARA_R16=0
for a in "$@"; do
    case "$a" in
        --cu-memoria) CU_MEMORIA=1 ;;
        --fara-qemu) QEMU=0 ;;
        --fara-avertismente) BAZA=0 ;;
        --doar-aplica) DOAR=1 ;;
        --fara-r16-1) FARA_R16=1 ;;
        *) echo "argument necunoscut: $a"; exit 2 ;;
    esac
done
L="$HUB/echipa-25/e25-integrator/legari"
[ -f "$L/pachet/aduce.sh" ] || { echo "nu gasesc $L (clona hub-ului?)"; exit 2; }
[ -f "$OS/tools/test.sh" ] || { echo "$OS nu e o clona cyber-universe"; exit 2; }
if [ -n "$(git -C "$OS" status --porcelain)" ]; then
    echo "$OS nu e curat (git status): aplic doar pe o copie curata"; exit 2
fi

ORDINE=(pachet telecomanda/cec3 telecomanda/intrari telecomanda/schimb note-ec1 desfacere verifica-pachet note-r4 desface-parquet aduna-pachet note-examene construieste-r4)
[ $CU_MEMORIA = 1 ] && ORDINE+=(memoria)

JURNAL="$OS/build/aplica-toate"; mkdir -p "$JURNAL"
t0=$(date +%s)
pas() { echo; echo "== $* ($(( $(date +%s) - t0 )) s)"; }
pica() { echo; echo "PICA: $*"; echo "(jurnalele: $JURNAL)"; exit 1; }

echo "aplica-toate: baza OS $(git -C "$OS" rev-parse --short=8 HEAD), hub $(git -C "$HUB" rev-parse --short=9 HEAD), ${#ORDINE[@]} legari"

# --- cargo check: counts warnings for 3 feature sets (the counts the bindings must keep) ---
avertismente() {   # $1 = label; prints "a b c"
    local out=() f n i=0
    for f in "" "--features qemu-test" "--features qemu-test,test-gpu-sim"; do
        i=$((i+1))
        ( cd "$OS/kernel" && cargo check --release $f --target-dir "$OS/build/target-verifica" ) >"$JURNAL/check-$1-$i.txt" 2>&1 \
            || { echo "EROARE"; return 1; }
        n=$(grep -c '^warning: ' "$JURNAL/check-$1-$i.txt"); n=$((n - $(grep -c '^warning: .* generated [0-9]* warning' "$JURNAL/check-$1-$i.txt")))
        out+=("$n")
    done
    echo "${out[*]}"
}
# The programs remove a leftover `.part`, and since R21-1 an empty file under the good name: after a rename cut on the way both are one file
# under two names, and without R16-1 (a kernel repair of e25-revizie-os, applied separately) `remove` frees the data of the other name.
if ! grep -q 'R16-1' "$OS/kernel/src/fs/fat32.rs" 2>/dev/null; then
    LIPSA="R16-1 nu e in kernel/src/fs/fat32.rs; se pune INAINTEA legarilor: echipa-25/e25-revizie-os/reparatii-5/R16-1/reparatie.diff"
    [ $FARA_R16 = 1 ] || pica "$LIPSA (sau --fara-r16-1, daca hotarati altfel)"
    echo "ATENTIE: $LIPSA"
fi

if [ $DOAR = 0 ] && [ $BAZA = 1 ]; then
    pas "cargo check pe baza (fara legari)"
    AV_BAZA=$(avertismente baza) || pica "cargo check pe baza (vezi check-baza-*.txt)"
    echo "avertismente pe baza (fara trasaturi / qemu-test / qemu-test,test-gpu-sim): $AV_BAZA"
fi

# --- apply, in order ---
pas "aplicarea"
sh "$L/pachet/aduce.sh" "$HUB" "$OS" || pica "pachet/aduce.sh (crate-ul pachet_kronos din commit-ul din pachet/SUMA.txt)"
for l in "${ORDINE[@]}"; do
    git -C "$OS" apply --check --whitespace=nowarn "$L/$l/legare.diff" 2>"$JURNAL/apply-${l//\//-}.txt" \
        || pica "git apply --check $l/legare.diff (se bate cu main: $(head -1 "$JURNAL/apply-${l//\//-}.txt"))"
    git -C "$OS" apply --whitespace=nowarn "$L/$l/legare.diff" || pica "git apply $l/legare.diff"
    echo "aplicata: $l"
done
[ $DOAR = 1 ] && { echo; echo "APLICATE: ${#ORDINE[@]} legari (fara verificari)"; exit 0; }

# --- cargo check with the bindings ---
pas "cargo check cu legarile"
AV_NOU=$(avertismente legat) || pica "cargo check cu legarile (vezi check-legat-*.txt)"
echo "avertismente cu legarile: $AV_NOU"
if [ $BAZA = 1 ] && [ "$AV_NOU" != "$AV_BAZA" ]; then
    pica "avertismentele s-au schimbat: baza $AV_BAZA, cu legarile $AV_NOU"
fi
( cd "$OS/user" && cargo check --release --target-dir "$OS/build/target-verifica-user" ) >"$JURNAL/check-user.txt" 2>&1 \
    || pica "cargo check al programelor (user/, vezi check-user.txt)"
echo "user/: 0 erori, $(grep -c '^warning: ' "$JURNAL/check-user.txt") randuri warning"

# --- tests of the bound crates, each on a copy (the user/ crates would otherwise take user/.cargo's target) ---
pas "testele crate-urilor legate"
CRATES=(telecomanda/codec telecomanda/intrari telecomanda/schimb user/note_ec1 user/desface_examene user/note_r4 user/note_examene user/pdf_text_r4 user/construieste_r4)
[ $CU_MEMORIA = 1 ] && CRATES+=(user/numarari)
for c in "${CRATES[@]}"; do
    # the copy keeps the crate's folder name under its parent; telecomanda's tests read ../PROTOCOL.md, which lives in the hub
    tmp=$(mktemp -d); mkdir -p "$tmp/$(dirname "$c")"; cp -r "$OS/$c" "$tmp/$c"
    case "$c" in telecomanda/*) cp "$HUB/telecomanda/PROTOCOL.md" "$tmp/telecomanda/" ;; esac
    # construieste_r4 needs its two sibling crates (path = "../note_r4", "../pdf_text_r4")
    case "$c" in user/construieste_r4) cp -r "$OS/user/note_r4" "$OS/user/pdf_text_r4" "$tmp/user/" ;; esac
    ( cd "$tmp/$c" && cargo test --release --target-dir "$OS/build/target-crates" ) >"$JURNAL/test-${c//\//-}.txt" 2>&1 \
        || { rm -rf "$tmp"; pica "cargo test --release in $c (vezi test-${c//\//-}.txt)"; }
    rm -rf "$tmp"
    echo "$c: $(grep -E '^test result:' "$JURNAL/test-${c//\//-}.txt" | awk '{p+=$4; f+=$6} END{print p" trec, "f" pica"}')"
done

# --- QEMU scenarios ---
if [ $QEMU = 1 ]; then
    SC=(antrenare-pachet-refa antrenare-pachet verifica-pachet aduna-pachet
        telecomanda-cec3 telecomanda-intrari telecomanda-schimb telecomanda telecomanda-fereastra telecomanda-releu telecomanda-reporneste
        kronos-note-ec1 kronos-kgr desface note-r4 desface-parquet note-examene construieste-r4 lansator)
    [ $CU_MEMORIA = 1 ] && SC+=(kronos-memoria)
    pas "QEMU: tools/test.sh ${SC[*]}"
    ( cd "$OS" && tools/test.sh "${SC[@]}" ) 2>&1 | tee "$JURNAL/qemu.txt"
    rc=${PIPESTATUS[0]}
    # test.sh rewrites the screenshots of some scenarios; they are not part of the bindings
    git -C "$OS" checkout -q -- tests/screens 2>/dev/null || true
    [ "$rc" = 0 ] || pica "tools/test.sh (vezi qemu.txt)"
fi

echo
echo "TOATE TREC: ${#ORDINE[@]} legari pe $(git -C "$OS" rev-parse --short=8 HEAD), $(( $(date +%s) - t0 )) s"
echo "(nimic nu e in commit: git -C $OS status arata ce s-a schimbat)"
