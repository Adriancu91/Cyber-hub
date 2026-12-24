#!/bin/sh
# Proba de la capăt la capăt pe 4 fire inventate (+ un rând stricat). Rezultatul așteptat e scris în asteptat.tsv.
set -e
cd "$(dirname "$0")/../.."
cargo build -q --release
o=$(mktemp -d)
./target/release/sita_intern --fire tests/proba/fire.jsonl --verdicte tests/proba/verdicte --iesire "$o"
diff tests/proba/asteptat.tsv "$o/sita.tsv"
grep -q '"randuri_fire_stricate": 1' "$o/numaratori.json"
grep -q '"intern": {"TRECE": {"fire": 1, "cuvinte": 32}, "JARGON": {"fire": 1, "cuvinte": 32}' "$o/numaratori.json"
echo "proba trece"
