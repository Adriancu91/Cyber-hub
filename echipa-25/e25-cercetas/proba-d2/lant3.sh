#!/bin/bash
# proba D2: proba D, runda a doua (7.200 + 1.200 de pași), semințele 3–6 la (a) și (b), apoi (c) cu semințele 1 și 2 (informativ).
# Programul e cel din proba-d (neschimbat); bucăți de 1.800 de pași, starea între bucăți local (nu în hub).
#   python3 ../proba-d/genereaza.py ; bash lant3.sh     (din echipa-25/e25-cercetas/proba-d2)
cd "$(dirname "$0")"
D=/home/claude/proba-d-date; mkdir -p rezultate
HUB=../../..
urca() { ( cd $HUB && echo "ocupat · început $(TZ=Europe/Bucharest date '+%Y-%m-%d %H:%M') (rescris după fiecare bucată; sesiunea a pornit 06:16) · sarcina: proba D2 · ultimul: $1 · estimat gata: 14:00" > in-lucru/e25-cercetas.md \
  && git add in-lucru/e25-cercetas.md echipa-25/e25-cercetas/proba-d2/rezultate && git commit -qm "e25-cercetas: proba-d2, $1" \
  && (git push -q || (git pull -q --rebase && git push -q) || (sleep 5; git pull -q --rebase && git push -q)) ); }
for br in a3 b3 a4 b4 a5 b5 a6 b6 c1 c2; do
  b=${br:0:1}; s=${br:1:1}
  while [ ! -f rezultate/$br.json ]; do
    python3 ../proba-d/antreneaza_d.py --brat $b --samanta $s --pasi-pre 7200 --pasi-qa 1200 --bucata 1800 --stare $D/stare-d2-$br.pt \
      --iesire rezultate/$br.json >> $D/log3-$br.txt 2>&1 || { echo "EROARE $br" >> $D/log3-$br.txt; exit 1; }
    urca "$br bucată"
  done
done
echo GATA > $D/lant3-gata
