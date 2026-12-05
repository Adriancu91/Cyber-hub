#!/bin/bash
# #91: the control and L1-L5, each with 2 seeds, one after another (the heat guard is inside banc.py).
cd "$(dirname "$0")"
P="venv/bin/python -I banc.py"
for seed in 1 2; do
  $P --nume martor --seed $seed
  $P --nume L1-wsd --seed $seed --sched wsd
  $P --nume L2-mtp2 --seed $seed --mtp 2
  $P --nume L3-curriculum --seed $seed --curriculum
  $P --nume L4-curatenie --seed $seed --dedupe
  $P --nume L5a-value-embed --seed $seed --value-embed
  $P --nume L5b-unet --seed $seed --unet
  $P --nume L5c-softcap --seed $seed --softcap 15
  $P --nume L5d-qknorm --seed $seed --qknorm
done
