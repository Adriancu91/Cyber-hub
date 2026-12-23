#!/bin/bash
# e25-sim-b, SIM-6b: antrenarea 4 × 256 la 12.000 de pași, în 4 bucăți de 3.000 (~18 min fiecare), reluate din
# starea completă (greutăți, optimizator, generatoare). Pe rând: sămânța 1, apoi 2.   bash lant6b-antr.sh
set -e
cd "$(dirname "$0")"; D=/home/claude/sim6b; R=../rezultate/sim6b; mkdir -p $D $R
for S in 1 2; do
  P=""
  for N in 3000 6000 9000 12000; do
    if [ ! -f $D/m$S-$N.pt ]; then
      python3 sim5.py --brat B0 --samanta $S --pasi 3000 $P --salveaza-la $N --salveaza $D/m$S-$N.pt \
        --evaluari 500 --iesire $R/B0-s$S-$N.json > $D/B0-s$S-$N.log 2>&1
    fi
    P="--porneste $D/m$S-$N.pt"
  done
done
echo GATA > $D/antr.gata
