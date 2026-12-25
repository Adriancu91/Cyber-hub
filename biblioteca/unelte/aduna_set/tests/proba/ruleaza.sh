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
# 0.3.0: gauri_fire pe două desfaceri inventate (0.3.1: plus 9#1, doar cu alt titlu: numărat, nu pe listă), apoi setul cu --gauri (3#3 iese din A cu GAURA_DESFACERE)
g=$(mktemp -d)
./target/release/gauri_fire --vechi $p/fire_vechi.jsonl --plin $p/fire_plin.jsonl --iesire "$g"
diff $p/asteptat_gauri.txt "$g/gauri.txt"
for k in '"fire": 5' '"fire_cu_gaura": 3' '"fire_cu_alt_titlu": 1' '"fire_doar_cu_alt_titlu": 1' '"texte_schimbate": 3' '"fire_cu_alt_numar_de_replici": 1' \
         '"fire_cu_goluri_ramase_in_plin": 1' '"goluri_ramase_in_plin": 1' '"id_doar_vechi": 0'; do
  grep -qF "$k" "$g/numaratori.json" || { echo "lipsește: $k"; cat "$g/numaratori.json"; exit 1; }
done
o2=$(mktemp -d)
./target/release/aduna_set --citit $p/citit.jsonl --verdicte $p/verdicte_1 --verdicte $p/verdicte_recitire \
  --jurnal $p/jurnal_1 --sita $p/sita.tsv --examene $p/examene.txt --gauri "$g/gauri.txt" --iesire "$o2"
diff $p/asteptat_set_gauri.jsonl "$o2/set.jsonl"
diff $p/asteptat_afara_gauri.tsv "$o2/afara.tsv"
for k in '"gauri_pe_lista": 3' '"A": {"texte": 1, ' '"program": "aduna_set 0.3.1"'; do
  grep -qF "$k" "$o2/numaratori.json" || { echo "lipsește: $k"; cat "$o2/numaratori.json"; exit 1; }
done
echo "proba trece"
