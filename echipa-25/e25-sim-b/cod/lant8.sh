#!/bin/bash
# e25-sim-b, SIM-8: refacerea modelelor lui SIM-7 (aceleași programe, aceleași semințe), fiindcă modelele nu stau în hub.
# Întâi (c) 1–4 (pentru mărimea rezervei), apoi (a) 1–4. Starea și modelele LOCAL (/home/claude/sim8-date).
#   bash lant8.sh   (din echipa-25/e25-sim-b/cod)
cd "$(dirname "$0")"
D=/home/claude/sim8-date; R=../rezultate/sim8; mkdir -p $R
urca() { ( cd ../../.. && for i in 1 2 3; do git add echipa-25/e25-sim-b/rezultate/sim8 && git commit -qm "e25-sim-b: SIM-8 $1" ; \
  (git push -q || (git pull -q --rebase && git push -q)) && break; sleep 5; done ) >> $D/log-git.txt 2>&1; }
for br in ${BRATE:-c1 c2 c3 c4 a1 a2 a3 a4}; do
  b=${br:0:1}; s=${br:1:1}
  while [ ! -f $R/$br.json ]; do
    python3 sim7_antr.py --brat $b --samanta $s --pasi-pre 7200 --pasi-qa 1200 --bucata 1800 --date $D --stare $D/stare-$br.pt \
      --model $D/model-$br.pt --iesire $R/$br.json >> $D/log-$br.txt 2>&1 || { echo "EROARE $br" >> $D/log-$br.txt; exit 1; }
    urca "antrenare $br"
  done
done
echo GATA > $D/lant8-gata
