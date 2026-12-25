#!/bin/sh
# Proba de la capăt la capăt pe texte inventate (tests/proba). Ieșirea așteptată e scrisă de mână în asteptat_*.
set -e
cd "$(dirname "$0")/../.."
cargo build -q --release
o=$(mktemp -d)
p=tests/proba
./target/release/aduna_set --citit $p/citit.jsonl --verdicte $p/verdicte_1 --verdicte $p/verdicte_recitire \
  --jurnal $p/jurnal_1 --sita $p/sita.tsv --examene $p/examene.txt --iesire "$o"
diff $p/asteptat_set.jsonl "$o/set.jsonl"
diff $p/asteptat_afara.tsv "$o/afara.tsv"
for k in '"texte_citite": 12' '"randuri_citit_stricate": 1' '"dubluri_de_id": 2' '"randuri_verdict": 13' \
         '"randuri_verdict_stricate": 1' '"verdicte_fara_text": 1' '"cuvinte_altfel_decat_la_cititor": 1' \
         '"A": {"texte": 2, "cuvinte": 210}' '"B": {"texte": 1, "cuvinte": 15}' \
         '"texte_atinse": 1, "randuri": 2, "cuvinte_atinse": 2' '"peste_1_la_suta_la_raft": false' \
         '"randuri_rezumat": 1' '"randuri_jurnal": 4' '"randuri_jurnal_stricate": 0' \
         '"randuri_jurnal_fara_indreptari": 2' '"lasate_neindreptate_i44b": {"texte": 1, "cuvinte": 10}'; do
  grep -qF "$k" "$o/numaratori.json" || { echo "lipsește: $k"; cat "$o/numaratori.json"; exit 1; }
done
echo "proba trece"
