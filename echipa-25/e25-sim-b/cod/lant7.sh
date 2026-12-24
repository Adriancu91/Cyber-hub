#!/bin/bash
# e25-sim-b, SIM-7: antrenarea brațelor (a) și (c), 4 semințe, pe rând, în bucăți de 1.800 de pași (~10–12 min).
# Starea între bucăți și modelele de la capăt stau LOCAL (/home/claude/sim7-date), nu în hub.
#   bash lant7.sh   (din echipa-25/e25-sim-b/cod)
cd "$(dirname "$0")"
D=/home/claude/sim7-date; R=../rezultate/sim7; mkdir -p $R
urca() { ( cd ../../.. && for i in 1 2 3; do git add echipa-25/e25-sim-b/rezultate/sim7 && git commit -qm "e25-sim-b: SIM-7 $1" ; \
  (git push -q || (git pull -q --rebase && git push -q)) && break; sleep 5; done ) >> $D/log-git.txt 2>&1; }
for br in ${BRATE:-a1 c1 a2 c2 a3 c3 a4 c4}; do
  b=${br:0:1}; s=${br:1:1}
  while [ ! -f $R/$br.json ]; do
    python3 sim7_antr.py --brat $b --samanta $s --pasi-pre 7200 --pasi-qa 1200 --bucata 1800 --stare $D/stare-$br.pt \
      --model $D/model-$br.pt --iesire $R/$br.json >> $D/log-$br.txt 2>&1 || { echo "EROARE $br" >> $D/log-$br.txt; exit 1; }
    urca "antrenare $br"
  done
done
echo GATA > $D/lant7-gata
