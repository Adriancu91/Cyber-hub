#!/bin/sh
# Proba de la capat la capat, pe fisiere inventate (fara text din surse). Trebuie: „proba trece”.
set -e
D=$(cd "$(dirname "$0")" && pwd)
cd "$D/../.." && cargo build --release --offline -q
./target/release/numara_domenii --rafturi "$D/rafturi.tsv" --domenii "$D/domenii.tsv" --articole "$D/articole.jsonl" --w2 "$D/w2_id_titlu.tsv" --categorii "$D/categorii.jsonl" --calitate "$D/calitate.txt" > "$D/iesire.json"
cmp -s "$D/iesire.json" "$D/asteptat.json" || { echo "PROBA PICA"; diff "$D/asteptat.json" "$D/iesire.json" | head -20; exit 1; }
# 0.3.0: regula 7 (proba la intamplare) pe aceleasi fisiere; numerele trebuie sa ramana aceleasi
G="--proba-grup D04-fizica-chimie-stiinta-de-baza:ciot --proba-grup D04-fizica-chimie-stiinta-de-baza --proba-grup D08-biografii --proba-grup TOTAL"
rm -rf "$D/iesire_proba"
./target/release/numara_domenii --rafturi "$D/rafturi.tsv" --domenii "$D/domenii.tsv" --articole "$D/articole.jsonl" --w2 "$D/w2_id_titlu.tsv" --categorii "$D/categorii.jsonl" --calitate "$D/calitate.txt" --proba-saminta 20270102 --proba-n 1 $G --proba-iesire "$D/iesire_proba" > "$D/iesire2.json"
cmp -s "$D/iesire2.json" "$D/asteptat.json" || { echo "PROBA PICA (numerele s-au schimbat cu proba)"; exit 1; }
cmp -s "$D/iesire_proba/proba_ids.tsv" "$D/asteptat_proba_ids.tsv" || { echo "PROBA PICA (proba_ids)"; diff "$D/asteptat_proba_ids.tsv" "$D/iesire_proba/proba_ids.tsv"; exit 1; }
[ "$(wc -l < "$D/iesire_proba/proba.jsonl")" -eq 4 ] || { echo "PROBA PICA (proba.jsonl)"; exit 1; }
echo "proba trece"
