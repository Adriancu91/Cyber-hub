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
# 0.3.0: --lista (doar id-urile din listă; aici „1” și „4”, iar „4” e și în --scoate)
printf '{"id":"1"}\n{"id":"4"}\n' > "$o/ales.jsonl"
o2=$(mktemp -d)
./target/release/curata_texte --texte $p/texte.jsonl --lista "$o/ales.jsonl" --scoate $p/scoate.jsonl --iesire "$o2"
[ "$(wc -l < "$o2/curat.jsonl")" -eq 1 ] && grep -q '^{"id": "1"' "$o2/curat.jsonl" || { echo "--lista: trebuie doar textul 1"; cat "$o2/curat.jsonl"; exit 1; }
for k in '"curata_texte 0.3.0 --lista"' '"texte_sarite_de_filtru": 2' '"SCOS_DIN_LISTA": {"texte": 1, "cuvinte": 12}'; do
  grep -qF "$k" "$o2/numaratori.json" || { echo "lipsește (--lista): $k"; cat "$o2/numaratori.json"; exit 1; }
done
# 0.3.0: --fara-note-goale (un text inventat care se termină cu un rând „Note” gol)
printf '{"id": "n1", "text": "Frunză verde de alună,\\nMândra mea.\\n\\nNote"}\n{"id": "n2", "text": "Note\\nCu note adevărate: un rând."}\n' > "$o/note.jsonl"
o3=$(mktemp -d)
./target/release/curata_texte --texte "$o/note.jsonl" --fara-note-goale --iesire "$o3"
grep -qF '{"id": "n1", "text": "Frunză verde de alună,\nMândra mea."}' "$o3/curat.jsonl" || { echo "--fara-note-goale: n1"; cat "$o3/curat.jsonl"; exit 1; }
grep -qF '{"id": "n2", "text": "Note\nCu note adevărate: un rând."}' "$o3/curat.jsonl" || { echo "--fara-note-goale: n2"; cat "$o3/curat.jsonl"; exit 1; }
for k in '"proprii.note_goale": {"schimbari": 1, "texte": 1}' '"texte_schimbate": 1' '"curata_texte 0.3.0 --fara-note-goale"'; do
  grep -qF "$k" "$o3/numaratori.json" || { echo "lipsește (--fara-note-goale): $k"; cat "$o3/numaratori.json"; exit 1; }
done
grep -qF '"regula": "proprii.note_goale", "la_octetul": 37' "$o3/jurnal.jsonl" || { echo "jurnal note"; cat "$o3/jurnal.jsonl"; exit 1; }
echo "proba trece"
