#!/bin/sh
# Proba potrivirii (pasul B2): 12 articole INVENTATE de noi (doar titluri „T01”…, nume de categorii reale), fără text din surse.
# Folosire: sh ruleaza.sh <calea către programul raft din pachet_kronos>
# Așteptatul (asteptat.tsv) a fost scris înainte de prima rulare.
set -e
RAFT=${1:?calea către programul raft}
D=$(dirname "$0")
T=$(mktemp -d)
"$RAFT" --categorii "$D/categorii.jsonl" --arbore "$D/arbore.tsv" --potrivire "$D/../wikipedia_ro.tsv" --iesire "$T/iesire" >/dev/null
if diff -u "$D/asteptat.tsv" "$T/iesire/rafturi.tsv"; then echo "PROBA TRECE (12/12)"; else echo "PROBA PICĂ"; exit 1; fi
