#!/usr/bin/env bash
# The phone page against the REAL OS (C-198 2.6, lab side): Cyber Universe OS (the normal build, not a test build)
# in QEMU with `telecomanda` started by the automatic list, its port 2324 forwarded to 127.0.0.1:12324; then
# proba-pagina.py --os-real: the relay, a small bridge that dials the relay as the OS, and the page in Firefox
# (headless) logging in with the key, getting the real screen and checking it with `verifica`.
#   laborator-tuf/releu/proba-pagina-os.sh [~/proiecte/cyber-universe]   (run tools/build.sh there first)
# A fresh random key on a copy of the test disk, given to QEMU as a USB stick (never in the hub or the repo); everything on 127.0.0.1.
# QEMU runs under the lab's port lock (the CI loop uses the same forwarded port).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="${1:-$HOME/proiecte/cyber-universe}"
LOCK="$HOME/laborator-ci/lucru/locks/ports.lock"
WORK="$(mktemp -d -t proba-pagina-os-XXXX)"
trap 'kill "${QPID:-0}" 2>/dev/null || true; rm -rf "$WORK"' EXIT
source "$REPO/tools/qemu-common.sh"
find_ovmf

python3 -c "import secrets; print(secrets.token_urlsafe(32))" > "$WORK/cheie"
cp "$BUILD/disk.img" "$WORK/disk.img"
# `ping` waits for DHCP (up to 3 s): the list would otherwise start the remote screen before the network has an address.
printf 'telecomanda 10\nping 10.0.2.2\nuptime\n' > "$WORK/teste.txt"
MTOOLS_SKIP_CHECK=1 mcopy -o -i "$WORK/disk.img@@1M" "$BUILD/cyber.rw" ::/cyber.rw
MTOOLS_SKIP_CHECK=1 mcopy -o -i "$WORK/disk.img@@1M" "$WORK/cheie" ::/telecomanda.cheie
MTOOLS_SKIP_CHECK=1 mmd -i "$WORK/disk.img@@1M" ::/auto 2>/dev/null || true
MTOOLS_SKIP_CHECK=1 mcopy -o -i "$WORK/disk.img@@1M" "$WORK/teste.txt" ::/auto/teste.txt

mkdir -p "$(dirname "$LOCK")"
exec 9>"$LOCK"
flock 9
# The copy goes in as a USB stick (/usb: the normal build reads its list and its key there); no SATA disk.
export DISK_IMG="$WORK/fara-disc.img"
mapfile -t ARGS < <(qemu_args "$BUILD/cyber-universe.iso")
qemu-system-x86_64 "${ARGS[@]}" -display none -serial "file:$WORK/serial.log" \
    -device qemu-xhci -drive "if=none,id=stk,format=raw,snapshot=off,file=$WORK/disk.img" -device usb-storage,drive=stk \
    -nic user,model=e1000e,hostfwd=tcp:127.0.0.1:12324-:2324 &
QPID=$!
for _ in $(seq 1 180); do
    grep -aq "telecomanda: pornit" "$WORK/serial.log" 2>/dev/null && break
    sleep 1
done
if ! grep -aq "telecomanda: pornit" "$WORK/serial.log"; then
    echo "proba-pagina-os: telecomanda nu a pornit in OS"
    tail -20 "$WORK/serial.log"
    exit 1
fi
echo "proba-pagina-os: OS-ul a pornit telecomanda"
rc=0
python3 "$HERE/proba-pagina.py" --unelte "$REPO/tools" --os-real 12324 --cheie-fisier "$WORK/cheie" || rc=$?
echo "proba-pagina-os: din jurnalul OS-ului:"
grep -a "telecomanda:" "$WORK/serial.log" | sed 's/^/  /' | tail -12
exit $rc
