#!/bin/sh
# e25-memoria, SIM-M1: cele patru B0, pe rând, în bucăți de 1.000 de pași (sub 20 de minute fiecare).
# Modelele și stările stau în afara hub-ului (/home/claude/m1); istoricul mic intră în hub după fiecare bucată.
cd "$(dirname "$0")"
for v in 16384 4096; do for s in 1 2; do
  d=/home/claude/sim-v4k; [ $v = 16384 ] && d=/home/claude/sim-v16k
  while [ ! -f ../rezultate/simM1/B0-v$v-s$s.json ]; do
    python3 simM1_antr.py --date $d --vocab $v --samanta $s --bucata 1000 \
      --model /home/claude/m1/v$v-s$s.pt --iesire ../rezultate/simM1/B0-v$v-s$s.json >> /home/claude/m1-v$v-s$s.log 2>&1 || exit 1
    echo "bucata gata v$v s$s $(date +%H:%M)"
  done
  rm -f ../rezultate/simM1/B0-v$v-s$s.partial.json
done; done
