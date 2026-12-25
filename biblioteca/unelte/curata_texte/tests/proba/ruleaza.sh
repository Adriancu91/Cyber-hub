#!/bin/sh
# Proba de la capăt la capăt pe texte inventate de sesiunea `biblioteca` (25 dec 2026; licența uneltei, MIT).
set -e
cd "$(dirname "$0")/../.."
cargo build -q --release
o=$(mktemp -d)
p=tests/proba
./target/release/curata_texte --texte $p/texte.jsonl --doar regula_70=intra --limba-ro --scoate $p/scoate.jsonl --iesire "$o"
diff $p/asteptat_curat.jsonl "$o/curat.jsonl"
diff $p/asteptat_afara.tsv "$o/afara.tsv"
for k in '"texte_sarite_de_filtru": 1' '"texte": 1' '"texte_schimbate": 1' \
         '"diacritice.sedila": {"schimbari": 3, "texte": 1}' '"forma.spatii_capat": {"schimbari": 1, "texte": 1}' \
         '"ALTA_LIMBA": {"texte": 1, "cuvinte": 38}' '"SCOS_DIN_LISTA": {"texte": 1, "cuvinte": 12}'; do
  grep -qF "$k" "$o/numaratori.json" || { echo "lipsește: $k"; cat "$o/numaratori.json"; exit 1; }
done
[ "$(wc -l < "$o/jurnal.jsonl")" -eq 4 ] || { echo "jurnalul trebuie să aibă 4 rânduri"; exit 1; }
echo "proba trece"
