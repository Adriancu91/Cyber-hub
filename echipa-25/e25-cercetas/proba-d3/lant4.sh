#!/bin/bash
# proba D3: „câte formulări ajung”. Brațul (b) cu k = 2, 3, apoi 1 formulări (5 = brațul (b) din D și D2, nerulat din nou),
# semințele 1–3, runda a doua (7.200 + 1.200 de pași), bucăți de 1.800. Programul: proba-d/antreneaza_d.py, neschimbat.
# Lumile: python3 ../proba-d/genereaza.py --iesire /home/claude/proba-d-date ; apoi pentru k în 1 2 3:
#   python3 ../proba-d/genereaza.py --formulari k --iesire /home/claude/proba-d3-fk ; cp /home/claude/proba-d-date/contopiri-4096.json /home/claude/proba-d3-fk/
#   bash lant4.sh     (din echipa-25/e25-cercetas/proba-d3)
cd "$(dirname "$0")"
mkdir -p rezultate
HUB=../../..
urca() { ( cd $HUB && echo "ocupat · început 2026-12-24 14:15 · reînnoit $(TZ=Europe/Bucharest date '+%Y-%m-%d %H:%M') · sarcina: fișa M + proba D3 · ultimul: $1 · estimat gata: 22:00" > in-lucru/e25-cercetas.md \
  && git add in-lucru/e25-cercetas.md echipa-25/e25-cercetas/proba-d3/rezultate && git commit -qm "e25-cercetas: proba-d3, $1" \
  && (git push -q || (git pull -q --rebase && git push -q) || (sleep 5; git pull -q --rebase && git push -q)) ); }
for br in f2s1 f3s1 f2s2 f3s2 f2s3 f3s3 f1s1 f1s2 f1s3; do
  k=${br:1:1}; s=${br:3:1}; D=/home/claude/proba-d3-f$k
  while [ ! -f rezultate/$br.json ]; do
    python3 ../proba-d/antreneaza_d.py --brat b --samanta $s --pasi-pre 7200 --pasi-qa 1200 --bucata 1800 --date $D \
      --stare /home/claude/stare-d3-$br.pt --iesire rezultate/$br.json >> /home/claude/log4-$br.txt 2>&1 || { echo "EROARE $br" >> /home/claude/log4-$br.txt; exit 1; }
    urca "$br bucată"
  done
done
echo GATA > /home/claude/lant4-gata
