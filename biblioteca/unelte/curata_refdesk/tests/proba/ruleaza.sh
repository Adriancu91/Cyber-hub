#!/bin/sh
# Proba de la capăt la capăt pe 2 pagini inventate (tests/proba/pagini.jsonl, scrise de sesiunea biblioteca pentru test;
# nu sunt texte de antrenare). Rezultatul așteptat a fost scos de martorul Python și e păstrat în asteptat-*.
set -e
cd "$(dirname "$0")/../.."
cargo build -q --release
o=$(mktemp -d)
./target/release/curata_refdesk --pagini tests/proba/pagini.jsonl --iesire "$o"
diff tests/proba/asteptat-fire.jsonl "$o/fire.jsonl"
diff tests/proba/asteptat-oprite.tsv "$o/oprite.tsv"
diff tests/proba/asteptat-numaratori.json "$o/numaratori.json"
rm -rf "$o"
echo "proba trece"
