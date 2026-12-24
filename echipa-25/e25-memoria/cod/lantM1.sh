#!/bin/sh
# e25-memoria, SIM-M1: cele patru B0, pe rând, în bucăți de 1.000 de pași (sub 20 de minute fiecare).
# Rulează dintr-o copie a codului din afara hub-ului (un `git pull --rebase` în hub recreează dosarele
# și strică dosarul curent al unui proces pornit din ele — pățit pe 24 dec, prima bucată pierdută).
# Modelele și stările stau în /home/claude/m1; istoricul mic intră în hub după fiecare bucată.
H=/home/claude/cyber-hub/echipa-25/e25-memoria
R=/home/claude/run
mkdir -p $R/e25-memoria/cod $R/e25-sim-a/cod
cp $H/../e25-sim-a/cod/model.py $H/../e25-sim-a/cod/bpe.py $R/e25-sim-a/cod/
cp $H/cod/*.py $R/e25-memoria/cod/
cd $R/e25-memoria/cod
for v in 16384 4096; do for s in 1 2; do
  d=/home/claude/sim-v4k; [ $v = 16384 ] && d=/home/claude/sim-v16k
  while [ ! -f $H/rezultate/simM1/B0-v$v-s$s.json ]; do
    python3 simM1_antr.py --date $d --vocab $v --samanta $s --bucata 1000 \
      --model /home/claude/m1/v$v-s$s.pt --iesire $H/rezultate/simM1/B0-v$v-s$s.json >> /home/claude/m1-v$v-s$s.log 2>&1 || exit 1
    echo "bucata gata v$v s$s $(date +%H:%M)"
  done
  rm -f $H/rezultate/simM1/B0-v$v-s$s.partial.json
done; done
