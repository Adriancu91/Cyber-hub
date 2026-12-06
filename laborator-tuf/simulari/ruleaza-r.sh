#!/bin/bash
# #91, part two: the ideas from the 2026 records (R1-R6) and the byte-pair table from #93 (N1), 2 seeds each.
cd "$(dirname "$0")"
P="venv/bin/python -I banc.py"
for seed in 1 2; do
  $P --nume R1-aliniere-documente --seed $seed --doc-align
  $P --nume R2-fereastra-creste --seed $seed --window-grow
  $P --nume R3-lot-creste --seed $seed --batch-sched
  $P --nume R4-smear --seed $seed --smear
  $P --nume R5-poarta-atentie --seed $seed --attn-gate
  $P --nume R6-fara-primul-mlp --seed $seed --no-first-mlp
  $P --nume N1-perechi-octeti --seed $seed --bigram 8192
done
