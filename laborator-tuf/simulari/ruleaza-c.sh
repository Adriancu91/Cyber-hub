#!/bin/bash
# #94: combinations of the winners (L1 WSD, L3 curriculum, L5d QK-norm, R4 smear) and leave-one-out, 2 seeds.
cd "$(dirname "$0")"
P="venv/bin/python -I banc.py"
for seed in 1 2; do
  $P --nume C-martor --seed $seed
  $P --nume C-L1L3L5d --seed $seed --sched wsd --curriculum --qknorm
  $P --nume C-toate --seed $seed --sched wsd --curriculum --qknorm --smear
  $P --nume C-fara-L1 --seed $seed --curriculum --qknorm --smear
  $P --nume C-fara-L3 --seed $seed --sched wsd --qknorm --smear
  $P --nume C-fara-L5d --seed $seed --sched wsd --curriculum --smear
done
