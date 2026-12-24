#!/bin/bash
# proba D2c: brațul (c), semințele 3 și 4, runda a doua (7.200 + 1.200 de pași), bucăți de 1.800. Programul: proba-d/antreneaza_d.py, neschimbat.
#   python3 ../proba-d/genereaza.py --iesire /home/claude/proba-d-date ; bash lant5.sh     (din echipa-25/e25-cercetas/proba-d2c)
# Commit-urile le face sesiunea, de mână (nu scriptul), ca să nu se calce cu alt lucru în același dosar.
cd "$(dirname "$0")"
D=/home/claude/proba-d-date; mkdir -p rezultate
for br in c3 c4; do
  s=${br:1:1}
  while [ ! -f rezultate/$br.json ]; do
    python3 ../proba-d/antreneaza_d.py --brat c --samanta $s --pasi-pre 7200 --pasi-qa 1200 --bucata 1800 --date $D \
      --stare /home/claude/stare-d2c-$br.pt --iesire rezultate/$br.json >> /home/claude/log5-$br.txt 2>&1 || { echo "EROARE $br" >> /home/claude/log5-$br.txt; exit 1; }
  done
done
echo GATA > /home/claude/lant5-gata
