#!/bin/bash
# SIM-D: cele 12 rulări pe rând (a b c × semințele 1–4), fiecare în bucăți de 2.400 de pași (~15 min).
# Starea între bucăți stă local (nu în hub); după fiecare bucată, fișierul mic din rezultate/ + commit + push.
#   bash lant.sh   (din echipa-25/e25-sim-d/simD; lumea: python3 genereaza.py --iesire /home/claude/simD-date)
cd "$(dirname "$0")"
D=/home/claude/simD-date; mkdir -p rezultate
urca() { (cd ../../.. && git add echipa-25/e25-sim-d/simD/rezultate && \
  git -c user.name=Adriancu91 -c user.email=adriancu91@users.noreply.github.com commit -qm "e25-sim-d: simD $1" && \
  for i in 1 2 3; do git push -q origin HEAD:main && break; git pull -q --rebase origin main; done) >> $D/lant-git.txt 2>&1; }
for s in 1 2 3 4; do for b in a b c; do
  br=$b$s
  while [ ! -f rezultate/$br.json ]; do
    python3 antreneaza_simd.py --brat $b --samanta $s --pasi 4800 --bucata 2400 --stare $D/stare-$br.pt \
      --iesire rezultate/$br.json >> $D/log-$br.txt 2>&1 || { echo "EROARE $br" >> $D/log-$br.txt; exit 1; }
    urca "$br"
  done
  rm -f $D/stare-$br.pt
done; done
echo GATA > $D/lant-gata
