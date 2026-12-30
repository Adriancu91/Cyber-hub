#!/bin/sh
# Proba de la capat la capat, pe fisiere inventate (fara text din surse). Trebuie: „proba trece”.
set -e
D=$(cd "$(dirname "$0")" && pwd)
cd "$D/../.." && cargo build --release --offline -q
./target/release/numara_domenii --rafturi "$D/rafturi.tsv" --domenii "$D/domenii.tsv" --articole "$D/articole.jsonl" --w2 "$D/w2_id_titlu.tsv" --categorii "$D/categorii.jsonl" --calitate "$D/calitate.txt" > "$D/iesire.json"
if cmp -s "$D/iesire.json" "$D/asteptat.json"; then echo "proba trece"; else echo "PROBA PICA"; diff "$D/asteptat.json" "$D/iesire.json" | head -20; exit 1; fi
