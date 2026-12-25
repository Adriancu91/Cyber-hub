#!/usr/bin/env bash
# The resume of `kronos --note-ec1` on the host, from legare.diff alone (no OS clone): ruleaza.sh <empty work folder>
# Two programs are built that differ only in CYBER_USER_SRC_FNV (what user/build.rs gives each program: R20-1).
set -euo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); W=$1; mkdir -p "$W"; W=$(cd "$W" && pwd)
[ -z "$(ls -A "$W")" ] || { echo "$W nu e gol"; exit 2; }
git init -q "$W"
( cd "$W" && git apply --whitespace=nowarn --include='user/src/ec1*.rs' --include='user/note_ec1/*' --include='tests/disk/note-ec1/ec1/*' "$HERE/../../legare.diff" )
cp -r "$HERE" "$W/test_reluare"; cd "$W/test_reluare"
for m in aaaa bbbb; do CYBER_USER_SRC_FNV=$m cargo build -q --release --target-dir "$W/tinta-$m"; done
A="$W/tinta-aaaa/release/test_reluare"; B="$W/tinta-bbbb/release/test_reluare"; D="$W/tests/disk/note-ec1/ec1"
echo "== 1. acelasi program, taiat la fiecare schimbare pe disc"; "$A" taieri "$D" - 1
echo "== 1b. la fel, cu redenumirea taiata in cele patru stari ale FAT-ului (R21-1)"; RENAME_TREPTE=1 "$A" taieri "$D" - 1
echo "== 1c. cele doua redenumiri, in fiecare stare, apoi inca o taiere"; "$A" redenumiri "$D" - 1
echo "== 2. discuri taiate de programul A cu motorul 1"; "$A" lasa "$D" "$W/discuri" 1
echo "== 3. reluate de acelasi program, acelasi motor"; "$A" reia "$D" "$W/discuri" 1
echo "== 4. martorul: alt motor, aceeasi amprenta (cheia de dinainte de R20-1)"; "$A" reia "$D" "$W/discuri" 2
echo "== 5. alt motor, alta amprenta (R20-1)"; "$B" reia "$D" "$W/discuri" 2
