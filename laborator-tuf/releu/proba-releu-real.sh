#!/usr/bin/env bash
# The real path of the remote screen (C-198 2.3 + 2.6), on TUF: the relay service (releu-telecomanda) behind
# Tailscale (Funnel for the OS port, `tailscale serve` in the tailnet for the phone page). Cyber Universe OS (the
# normal build) in QEMU with `telecomanda.releu` = this machine's Tailscale name on its stick: it calls the relay by
# itself at boot (P6-492), through TLS with the certificate checked. Then the page in Firefox (headless) joins from the
# tailnet with the key and checks the screen (`verifica` = an identical copy).
#   laborator-tuf/releu/proba-releu-real.sh [~/proiecte/cyber-universe]   (run tools/build.sh there first)
# The name and the key are made here, live only in a temporary folder, and are never printed (README: no addresses).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="${1:-$HOME/proiecte/cyber-universe}"
LOCK="$HOME/laborator-ci/lucru/locks/ports.lock"
WORK="$(mktemp -d -t proba-releu-real-XXXX)"
trap 'kill "${QPID:-0}" 2>/dev/null || true; rm -rf "$WORK"' EXIT
source "$REPO/tools/qemu-common.sh"
find_ovmf

systemctl --user is-active -q releu-telecomanda || { echo "proba-releu-real: serviciul releu-telecomanda nu merge"; exit 1; }
NAME="$(tailscale status --json | python3 -c 'import json,sys; print(json.load(sys.stdin)["Self"]["DNSName"].rstrip("."))')"
python3 -c "import secrets; print(secrets.token_urlsafe(32))" > "$WORK/cheie"
printf '%s\n' "$NAME" > "$WORK/telecomanda.releu"
cp "$BUILD/disk.img" "$WORK/disk.img"
for f in "$BUILD/cyber.rw" "$WORK/cheie:telecomanda.cheie" "$WORK/telecomanda.releu"; do
    src="${f%%:*}"; dst="${f#*:}"; [[ "$dst" == "$f" ]] && dst="$(basename "$src")"
    MTOOLS_SKIP_CHECK=1 mcopy -o -i "$WORK/disk.img@@1M" "$src" "::/$dst"
done

mkdir -p "$(dirname "$LOCK")"
exec 9>"$LOCK"
flock 9
export DISK_IMG="$WORK/fara-disc.img"
mapfile -t ARGS < <(qemu_args "$BUILD/cyber-universe.iso")
qemu-system-x86_64 "${ARGS[@]}" -display none -serial "file:$WORK/serial.log" \
    -device qemu-xhci -drive "if=none,id=stk,format=raw,snapshot=off,file=$WORK/disk.img" -device usb-storage,drive=stk \
    -nic user,model=e1000e &
QPID=$!
for _ in $(seq 1 240); do
    grep -aq "telecomanda: releu: legat" "$WORK/serial.log" 2>/dev/null && break
    sleep 1
done
show() { grep -a "telecomanda" "$WORK/serial.log" | sed "s/$NAME/<nume>/g; s/^/  /" | tail -${1:-12}; }
if ! grep -aq "telecomanda: releu: legat" "$WORK/serial.log"; then
    echo "proba-releu-real: OS-ul nu s-a legat la releu"
    show 20
    exit 1
fi
echo "proba-releu-real: OS-ul a sunat singur releul (TLS, certificat verificat)"
rc=0
python3 "$HERE/proba-pagina.py" --doar-pagina "https://$NAME:8443" --cheie-fisier "$WORK/cheie" | sed "s/$NAME/<nume>/g" || rc=$?
[[ ${PIPESTATUS[0]} -ne 0 ]] && rc=1
sleep 2
echo "proba-releu-real: din jurnalul OS-ului:"
show 12
exit $rc
