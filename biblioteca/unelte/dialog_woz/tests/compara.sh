#!/bin/sh
# Comparația cu martorul Python: aceeași ieșire, la octet.
#   tests/compara.sh data.json valListFile.json testListFile.json
# (fără argumente: pe dialogurile de test din tests/proba)
set -e
cd "$(dirname "$0")/.."
D=${1:-tests/proba/data.json}; V=${2:-tests/proba/val.txt}; T=${3:-tests/proba/test.txt}
O=$(mktemp -d)
cargo build --release -q
B=${CARGO_TARGET_DIR:-target}/release/dialog_woz
python3 -I ../../retete/dialog-en/martor/woz_martor.py "$D" "$V" "$T" "$O/martor.jsonl" > "$O/martor.num"
"$B" --martor "$D" "$V" "$T" "$O/rust.jsonl" > "$O/rust.num"
cmp "$O/martor.jsonl" "$O/rust.jsonl" && cmp "$O/martor.num" "$O/rust.num" && echo "la fel, la octet: $(wc -l < "$O/rust.jsonl") dialoguri" 
rm -r "$O"
