#!/bin/bash
# #91: R1 done right for this small data set: windows tile every document from its start.
cd "$(dirname "$0")"
while pgrep -f "[.]/ruleaza-r[.]sh" >/dev/null; do sleep 30; done
P="venv/bin/python -I banc.py"
for seed in 1 2; do $P --nume R1b-documente-pe-bucati --seed $seed --doc-tile; done
