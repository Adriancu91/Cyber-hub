#!/bin/bash
# proba D, runda a doua (bugetul lung): (a) și (b), semințele 1 și 2, 7.200 + 1.200 de pași, pe rând,
# în bucăți de 1.800 de pași de pregătire (~10–17 minute); starea între bucăți stă local, nu în hub.
#   bash lant2.sh   (din echipa-25/e25-cercetas/proba-d)
cd "$(dirname "$0")"
D=/home/claude/proba-d-date; mkdir -p rezultate/runda2
urca() { cd ../../.. && git add echipa-25/e25-cercetas/proba-d/rezultate/runda2 && git commit -qm "e25-cercetas: proba-d runda2, $1" \
  && (git push -q || (git pull -q --rebase && git push -q) || (sleep 5; git pull -q --rebase && git push -q)); cd - >/dev/null; }
for br in a1 b1 a2 b2; do
  b=${br:0:1}; s=${br:1:1}
  while [ ! -f rezultate/runda2/$br.json ]; do
    python3 antreneaza_d.py --brat $b --samanta $s --pasi-pre 7200 --pasi-qa 1200 --bucata 1800 --stare $D/stare-$br.pt \
      --iesire rezultate/runda2/$br.json >> $D/log2-$br.txt 2>&1 || { echo "EROARE $br" >> $D/log2-$br.txt; exit 1; }
    urca "$br"
  done
done
echo GATA > $D/lant2-gata
